"""STILL ALIVE · The Type Specimen | command-line print room."""

import argparse
import math
import multiprocessing as mp
import os
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor
from multiprocessing.shared_memory import SharedMemory
from pathlib import Path

from PIL import Image

from film.press import Press, draw
from film.score import TRACK, analysis, ffmpeg, load


def sheet(opts, ts):
    w, h = opts.width, opts.height
    rows = math.ceil(len(ts) / opts.cols)
    gap = 6 if len(ts) > 1 else 0
    grid = Image.new(
        "RGB", (opts.cols * (w + gap) - gap, rows * (h + gap) - gap), (29, 30, 30)
    )
    arr = bytearray(w * h * 4)
    press = Press(w, h) if not opts.raw else None
    if press:
        press.prepare(ts)
    for i, t in enumerate(ts):
        st = time.perf_counter()
        draw(arr, w, h, t, opts.fps if not opts.instant else 0)
        image = press.process(arr, t) if press else arr
        frame = Image.frombytes("RGBA", (w, h), bytes(image)).convert("RGB")
        grid.paste(frame, (i % opts.cols * (w + gap), i // opts.cols * (h + gap)))
        print("%7.3f     %5.1f ms" % (t, (time.perf_counter() - st) * 1000), flush=True)
    grid.save(opts.out, quality=96, subsampling=0)
    if press:
        press.close()


def init(name, width, height, shutter):
    global pool, w, h, nbytes, rate
    rate = shutter
    pool = SharedMemory(name)
    w, h = width, height
    nbytes = w * h * 4
    load()


def ink(slot, t):
    view = pool.buf[nbytes * slot : nbytes * (slot + 1)]
    draw(view, w, h, t, rate)
    del view


def movie(opts):
    w, h, fps = opts.width, opts.height, opts.fps
    seconds = load()[1] - opts.start
    if opts.length is not None:
        seconds = min(seconds, opts.length)
    if seconds <= 0:
        raise SystemExit("Empty range")
    n = math.ceil(seconds * fps)
    k = opts.jobs
    depth = k * 2 + 3
    size = w * h * 4
    press = Press(w, h) if not opts.raw else None
    print(
        w, h, fps, n, "frames", k, "processes", press.dev if press else "", flush=True
    )
    if press:
        press.prepare(((opts.start * fps + i) / fps for i in range(n)))
    target = Path(opts.out)
    vflags = [
        "-c:v",
        "libx264",
        "-preset",
        opts.preset,
        "-crf",
        str(opts.crf),
        "-threads",
        str(opts.threads),
    ]
    if opts.nv:
        vflags = [
            "-c:v",
            "h264_nvenc",
            "-preset",
            "p6",
            "-tune",
            "hq",
            "-rc",
            "vbr",
            "-cq",
            str(opts.crf),
            "-b:v",
            "0",
            "-bf",
            "3",
            "-spatial-aq",
            "1",
            "-aq-strength",
            "6",
        ]
    aud = (
        ["-c:a", "copy"]
        if opts.copy and opts.start == 0 and not opts.length
        else ["-af", "volume=-2.5dB", "-c:a", "aac", "-b:a", "320k"]
    )
    cmd = [
        ffmpeg(),
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        f"{w}x{h}",
        "-r",
        str(fps),
        "-i",
        "-",
        "-ss",
        str(opts.start),
        "-t",
        str(seconds),
        "-i",
        str(TRACK),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-map_metadata",
        "-1",
        "-vf",
        "scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_range",
        "tv",
        *vflags,
        "-bsf:v",
        "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1",
        *aud,
        "-movflags",
        "+faststart",
        "-metadata",
        "title=Still Alive | The Type Specimen - Beneath the Paper",
        "-metadata",
        "artist=Jonathan Coulton / Ellen McLain",
        str(target),
    ]
    shm = SharedMemory(create=True, size=size * depth)
    st = time.monotonic()
    try:
        with ProcessPoolExecutor(
            k,
            mp_context=mp.get_context("spawn"),
            initializer=init,
            initargs=(shm.name, w, h, 0 if opts.instant else fps),
        ) as workers:
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

            def schedule(i):
                t = (opts.start * fps + i) / fps
                return workers.submit(ink, i % depth, t)

            todo = [schedule(i) for i in range(min(depth, n))]
            try:
                for i in range(n):
                    j = i % depth
                    todo[j].result()
                    t = (opts.start * fps + i) / fps
                    view = shm.buf[j * size : (j + 1) * size]
                    try:
                        proc.stdin.write(press.process(view, t) if press else view)
                    finally:
                        del view
                    if i + depth < n:
                        todo[j] = schedule(i + depth)
                    if i % max(1, int(fps * 2)) == 0 or i + 1 == n:
                        e = time.monotonic() - st
                        print(
                            "%5d/%d    %6.2fs    %.1f fps    %.1f elapsed    %.1f remaining"
                            % (i + 1, n, t, (i + 1) / e, e, (n - i - 1) * e / (i + 1)),
                            flush=True,
                        )
            finally:
                proc.stdin.close()
                rc = proc.wait()
            if rc:
                raise RuntimeError("FFmpeg failed " + str(rc))
    finally:
        shm.close()
        shm.unlink()
        if press:
            press.close()


if __name__ == "__main__":
    mp.freeze_support()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--width", "-W", type=int, default=1920)
    p.add_argument("--height", "-H", type=int)
    p.add_argument("--fps", type=float, default=30)
    p.add_argument(
        "--jobs", type=int, default=min(6, max(1, (os.cpu_count() or 4) // 2))
    )
    p.add_argument("--threads", type=int, default=8)
    p.add_argument("--crf", type=int, default=15)
    p.add_argument("--preset", default="fast")
    p.add_argument("--start", type=float, default=0)
    p.add_argument("--length", type=float)
    p.add_argument("--nv", action="store_true", help="use NVIDIA H.264 encoder")
    p.add_argument(
        "--copy",
        action="store_true",
        help="mux original MP3 frames directly (full film)",
    )
    p.add_argument(
        "--instant", action="store_true", help="skip three-sample shutter on fast shots"
    )
    p.add_argument(
        "--raw",
        action="store_true",
        help="diagnostic overlay only, excludes Three.js geometry and ink finishing",
    )
    p.add_argument("--stills", nargs="+", type=float, help="seconds, one or more")
    p.add_argument("--cols", type=int)
    p.add_argument("--out", "-o")
    opts = p.parse_args()
    if not opts.height:
        opts.height = 2 * round(opts.width * 9 / 32)
    if min(opts.width, opts.height, opts.fps, opts.jobs) <= 0 or (
        not opts.stills and (opts.width % 2 or opts.height % 2)
    ):
        p.error("Supply positive dimensions (even for video), frame rate and jobs.")
    if opts.cols is not None and opts.cols < 1:
        p.error("--cols must be positive")
    if opts.start < 0:
        p.error("--start must be non-negative")
    if not opts.out:
        opts.out = "work/proof.png" if opts.stills else "work/preview.mp4"
    if Path(opts.out).resolve() == TRACK.resolve():
        p.error("Use a different output path from the recording")
    Path(opts.out).parent.mkdir(parents=True, exist_ok=True)
    analysis()
    if opts.stills:
        if not opts.cols:
            opts.cols = min(3, len(opts.stills))
        sheet(opts, opts.stills)
    else:
        movie(opts)
