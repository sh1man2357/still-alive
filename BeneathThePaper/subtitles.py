"""Author the two external Chinese tracks from the same two-column score.
Run in the original soundtrack's time, without the graphic score's 170 ms shift.
"""

import argparse
import csv
import re
from decimal import Decimal
from pathlib import Path

BASE = Path(__file__).resolve().parent
STEM = "Still Alive - Beneath the Paper"
HEADER = """[Script Info]
Title: Still Alive / The Type Specimen / Chinese
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Voice,Microsoft YaHei,58,&H00E3F6FF,&H00E3F6FF,&H001F140C,&H550E0B08,-1,0,0,0,100,100,2.0,0,1,3.6,1.8,2,72,72,50,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
GOLD = r"{\1c&H76DEFF&}"
CYAN = r"{\1c&HCFEA89&}"
CLEAR = r"{\1c&HE3F6FF&}"


def timecode(cs, ass=False):
    h, rem = divmod(cs, 360000)
    m, rem = divmod(rem, 6000)
    s, t = divmod(rem, 100)
    if ass:
        return f"{h}:{m:02d}:{s:02d}.{t:02d}"
    return f"{h:02d}:{m:02d}:{s:02d},{t * 10:03d}"


def rows():
    last = 0
    packed = []
    with open(BASE / "lyrics.tsv", encoding="utf-8-sig", newline="") as f:
        for entry in csv.DictReader(f, delimiter="\t"):
            a, b = (int(Decimal(entry[k]) * 100) for k in ("in", "out"))
            voice = entry["sung"]
            trans = entry["zh-Hans"]
            assert last <= a < b <= 17645 and b - a >= 85 and voice and trans, entry
            assert (
                len(trans) <= 17
                and len(re.sub(r"[。？！…，、——]", "", trans)) * 100 / (b - a) < 8
            ), entry
            packed.append((a, b, voice, trans))
            last = b
    script = (BASE / "Still Alive lyrics.txt").read_text(encoding="utf-8-sig")
    script = " ".join(re.sub(r"</?lyrics>", "", script).split())
    assert " ".join(e for a, b, e, z in packed) == script, (
        "Vocal score differs from the supplied text"
    )
    return packed


def styled(english, chinese):
    tag = r"{\fad(38,65)}"
    if english.startswith("For the people"):
        chinese = chinese.replace("为了", CYAN + "为了" + CLEAR)
    if english.startswith("On the people"):
        chinese = chinese.replace("拿", GOLD + "拿" + CLEAR).replace(
            "来做", GOLD + "来做" + CLEAR
        )
    if "GLaD" in english:
        chinese = chinese.replace("真庆幸", GOLD + "真庆幸" + CLEAR)
    if english == "Haha.":
        # Reserve the second syllable's measure before it prints. No recentering.
        return r"{\fad(18,46)}哈。{\alpha&HFF&\t(252,292,\alpha&H00&)}哈。"
    if "FANTASTIC" in english:
        chinese = chinese.replace("好极了", GOLD + "好极了" + CLEAR)
    return tag + chinese


def author(folder):
    folder.mkdir(parents=True, exist_ok=True)
    data = rows()
    stem = folder / (STEM + ".zh-Hans")

    def save(suffix, body):
        p = Path(str(stem) + suffix)
        p.write_text(body, encoding="utf-8-sig", newline="\r\n")
        print(p.name, len(data), "cues")

    save(
        ".srt",
        "".join(
            f"{i}\n{timecode(a)} --> {timecode(b)}\n{z}\n\n"
            for i, (a, b, e, z) in enumerate(data, 1)
        ),
    )
    save(
        ".ass",
        HEADER
        + "".join(
            f"Dialogue: 0,{timecode(a, True)},{timecode(b, True)},Voice,,0,0,0,,{styled(e, z)}\n"
            for a, b, e, z in data
        ),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=BASE / "output")
    author(p.parse_args().out)
