"""Rasterise Three.js actors with the same GL context as the letterpress."""

import json
import subprocess
import tempfile
from pathlib import Path

import moderngl as gl
import numpy as np

from film.score import LEAD, ROOT, at

HERE = Path(__file__).parent


class Stage:
    def __init__(self, press, times):
        ctx = self.ctx = press.ctx
        self.plate = press.buf
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "work")
        d = Path(self.folder.name)
        instants = [[t - LEAD, *at(t - LEAD)] for t in times]
        from .matrices import types

        types(d / "types.json")
        if any(153 <= time[0] < 158.4 for time in instants):
            from .traces import tessellate

            tessellate(d / "grid.json")
            from memory import load_bank

            self.archive = load_bank()
            self.current = -1
        if any(75.5 <= time[0] < 97 for time in instants):
            from .traces import scatter

            scatter(d / "traces.bin")
        subprocess.run(
            ["node", str(HERE / "rig.cjs"), str(d)],
            input=json.dumps(instants).encode("ascii"),
            check=True,
        )
        data = json.loads((d / "pack.json").read_text())
        self.frames = iter(data["frames"])
        self.models = data["models"]
        self.program = ctx.program(
            vertex_shader=(HERE / "metal.vert").read_text(),
            fragment_shader=(HERE / "metal.frag").read_text(),
        )
        wh = self.plate.size
        self.stream = (d / "pack.bin").open("rb")
        self.program["size"].value = wh
        self.program["woodcut"].value = 2
        self.vaos = {}
        self.tex = {}
        samples = min(4, ctx.max_samples)
        self.stage = ctx.framebuffer(
            ctx.renderbuffer(wh, 4, samples=samples),
            ctx.depth_renderbuffer(wh, samples=samples),
        )
        self.flat = ctx.texture(wh, 4)
        self.flat.repeat_x = self.flat.repeat_y = False
        self.depth = ctx.depth_texture(wh)
        self.depth.compare_func = ""
        self.plane = ctx.framebuffer(self.flat, self.depth)
        press.prog["zmap"].value = 4

    def read(self, addr, size):
        self.stream.seek(addr)
        return self.stream.read(size)

    def mesh(self, idx):
        if idx not in self.vaos:
            a, n, i, l = self.models[str(idx)]
            ctx = self.ctx
            v = ctx.buffer(self.read(a, n))
            e = ctx.buffer(self.read(i, l))
            stream = ctx.buffer(reserve=80 * 2048, dynamic=True)
            va = ctx.vertex_array(
                self.program,
                [
                    (v, "3f 3f 2f", "point", "normal", "coord"),
                    (stream, "16f 4f /i", "model", "tint"),
                ],
                e,
            )
            self.vaos[idx] = va, stream
        return self.vaos[idx]

    def texture(self, name):
        if name == "memories":
            if name not in self.tex:
                self.tex[name] = self.ctx.texture(
                    (self.archive.shape[2], self.archive.shape[1]), 4
                )
            v = self.tex[name]
            key = round(self.timer * 24) % (len(self.archive) * 2 - 2)
            key = min(key, len(self.archive) * 2 - 2 - key)
            if key != self.current:
                v.write(self.archive[key])
                v.build_mipmaps()
                v.anisotropy = min(4, self.ctx.max_anisotropy)
                self.current = key
            return v
        if name == "page":
            return self.plate
        if name not in self.tex:
            from .atlas import image

            texels = image(name)
            v = self.ctx.texture((texels.shape[1], texels.shape[0]), 4, texels)
            v.build_mipmaps()
            v.anisotropy = min(8, self.ctx.max_anisotropy)
            v.repeat_x = v.repeat_y = False
            self.tex[name] = v
        return self.tex[name]

    def process(self, press):
        frame = next(self.frames)
        press.prog["spatial"].value = 0
        press.prog["optics"].value = (0, 0, 0, 1)
        if not frame:
            return
        vp, fog, air, mode, fade, batches, eye, optics, t = frame
        ctx = self.ctx
        self.stage.use()
        ctx.enable_only(gl.DEPTH_TEST)
        ctx.enable_direct(
            0x809E
        )  # Ink cut-outs use alpha-to-coverage on the multisample target.
        ctx.depth_func = "<="
        self.stage.clear(*fog, 0.0)
        p = self.program
        p["camera"].write(np.asarray(vp, "f4"))
        p["chalk"].value = fog
        p["mist"].value = air
        p["pupil"].value = eye
        p["lighting"].value = optics
        p["song"].value = t
        self.timer = t - 153
        press.prog["optics"].value = optics
        for idx, tex, addr, count in batches:
            va, stream = self.mesh(idx)
            if stream.size < count * 80:
                stream.orphan(80 * count)
            stream.write(self.read(addr, count * 80))
            p["printed"].value = bool(tex)
            p["surface"].value = {
                "fore": 1,
                "hind": 2,
                "face": 3,
                "feel": 3,
                "filigree": 4,
                "kiln": 5,
                "memories": 6,
                "lumen": 7,
                "ash": 8,
            }.get(tex, 0)
            if tex and tex not in ("kiln", "lumen", "ash"):
                self.texture(tex).use(2)
            va.render(instances=count)
        ctx.disable_direct(0x809E)
        ctx.disable(gl.DEPTH_TEST)
        ctx.copy_framebuffer(self.plane, self.stage)
        if optics[0] > 0.01:
            self.flat.build_mipmaps(0, 5)
        self.flat.use(3)
        self.depth.use(4)
        press.prog["spatial"].value = 1 + mode
        press.prog["fade"].value = fade

    def close(self):
        self.stream.close()
        self.folder.cleanup()
