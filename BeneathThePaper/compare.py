"""Same-frame 48 fps screening of both editions. All labels live in the margins."""

import argparse
import subprocess as sp
from pathlib import Path

from film.score import ffmpeg

BASE = Path(__file__).resolve().parent
PREV = BASE.parent / "PaperOrbit" / "output" / "Still Alive - Paper Orbit.mp4"
NOW = BASE / "output" / "Still Alive - Beneath the Paper.mp4"
OUT = BASE / "comparison" / "Still Alive - Beneath the Paper Comparison.mp4"
LENGTH = 8470 / 48
CUES = [
    (0, "针孔", "左边是《纸上轨道》，右边是《纸下之城》。看针尖下那一点红。"),
    (2.13, "纸下之城", "穿过纸面，传动轴把镜头带到城市中央的印刷机。"),
    (4.24, "活字", "十二枚活字分两路落进模具，连句号也单独铸造。"),
    (7.14, "句号", "靠近落款的圆点，再退出来时，它已经在活蛾翅膀上。"),
    (12.17, "眼斑", "记住两对眼斑，一直看到炉火熄灭。"),
    (16.17, "夹钳", "回到纸上。机械臂开始丈量这对翅膀。"),
    (23.97, "十九号", "抽屉探出来。左上角的红签会在第二次实验中被挪走。"),
    (31.17, "门沿", "留意门环上的反光，还有第二次靠近时的犹豫。"),
    (39.17, "打孔卡", "记住纸面上的 For。下一次实验里，另一个词会出现在这个位置。"),
    (45.17, "齿间", "前面带着镜头转动的铜轮向一侧滑开，活蛾脱离了转盘。"),
    (48.17, "翻滚", "追过两排咬合的齿轮，远处的圆孔睁开了。"),
    (52.17, "测谎", "纸带盖上 CALM，红线还在跳。"),
    (60.17, "压力", "针落下去，心脏裂开。留意左边的压力表。"),
    (67.82, "七十六块", "刻纹分开，碎片各自翻转。最后只留下那只表。"),
    (73.62, "归零", "指针归零后，活蛾从表盘背后张开了翅膀。"),
    (75.67, "炉膛", "火光沿着翅尖向内推进。看那四个圆点。"),
    (79.11, "余烬", "翅膜烧散，眼斑留在原处。八千六百四十粒余烬开始转向。"),
    (82.65, "数据点", "从旧翅纹取出的点，正一颗颗落回新翅脉。"),
    (85.77, "入榫", "前后两对齿轮分批靠近，嵌进眼斑的位置。"),
    (89.17, "试飞", "金属翅膀第一次试着找回活蛾的节奏。"),
    (95.43, "分身", "纸页合拢前，原来那只活蛾从机械翅膀背后飞出来了。"),
    (97.86, "交会", "等摄影机转正，两条相隔很远的轨迹会在眼前合成 ∞。"),
    (100.15, "回应", "机械蛾迟了约 0.63 秒才收翅。留意青线的末端。"),
    (102.21, "止动", "青线缠上线轴，变成了拽住机械蛾的牵引索。"),
    (104.33, "隔窗", "镜头也想跟出去，结果被关在了同一扇窗里。"),
    (112.17, "重量", "活蛾落下，花茎弯曲。它飞走之后，花才回弹。"),
    (120.17, "转送", "申请书、两拍笑声和概率表留在纸面上。"),
    (128.17, "烛芯", "齿轮托起蛋糕。两次试探烛火，火星也会跟着避让。"),
    (135.17, "观测", "看看金属传动杆和镜面掠过的光。"),
    (142.67, "换签", "红签盖住二十号。刚才的 For 翻成了 On。"),
    (148.17, "复验", "同一个抽屉里，机械蛾试着再收一次翅膀。"),
    (153.17, "放映室", "右边的抽屉里，各自回放着刚刚经历过的实验。"),
    (155.59, "复眼", "三千零十五个抽屉，一起张开了翅膀。"),
    (158.18, "落印", "开头铸出 HUGE SUCCESS 的那副字模，又来了一次。"),
    (161.17, "日蚀", "最后再看一眼针头。"),
    (169.17, "", ""),
]


def stamp(t):
    v = round(t * 100)
    return f"0:{v // 6000:02}:{v // 100 % 60:02}.{v % 100:02}"


def typeset():
    lines = [
        """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 720
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Item,Microsoft YaHei,32,&H00E0EDFA,&H00E0EDFA,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,4,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""
    ]

    def add(
        x,
        y,
        sz,
        color,
        msg,
        font="Microsoft YaHei",
        start=0,
        end=LENGTH,
        align=4,
        b=False,
        extra="",
    ):
        cfg = (
            rf"\an{align}\pos({x},{y})\fn{font}\fs{sz}\1c&H{color}&\b{1 if b else 0}"
            + extra
        )
        lines.append(
            f"Dialogue: 1,{stamp(start)},{stamp(end)},Item,,0,0,0,,{{{cfg}}}{msg}"
        )

    for side, (accent, name, english) in enumerate(
        [
            ("D6CC8B", "纸上轨道", "PAPER ORBIT"),
            ("759AFF", "纸下之城", "BENEATH THE PAPER"),
        ]
    ):
        x = side * 960
        add(
            x + 36,
            23,
            1,
            accent,
            "m 0 0 l 34 0 40 6 40 40 25 40 20 34 15 40 0 40",
            align=7,
            extra=r"\p1",
        )
        add(x + 56, 42, 30, "211609", "AB"[side], "Georgia", align=5, b=True)
        add(x + 96, 42, 35, "DAEBF5", name, b=True)
        add(x + 924, 42, 24, accent, english, "Consolas", align=6, extra=r"\fsp3")
    for i, (start, label, sentence) in enumerate(CUES[:-1]):
        end = CUES[i + 1][0]
        m, s = divmod(int(start), 60)
        add(36, 669, 30, "759AFF", f"{m:02}:{s:02}", "Consolas", start, end, b=True)
        add(162, 668, 32, "AFD5FC", label, "Microsoft YaHei", start, end, b=True)
        add(462, 668, 32, "E1ECF4", sentence, "Microsoft YaHei", start, end)
        add(
            1884,
            669,
            24,
            "B4AD86",
            f"{i + 1:02} / {len(CUES) - 1:02}",
            "Consolas",
            start,
            end,
            align=6,
        )
    lines.append(
        "Dialogue: 1,0:00:00.00,"
        + stamp(LENGTH)
        + r",Item,,0,0,0,,{\an7\move(-1920,715,0,715)\p1\c&H5265F7&}m 0 0 l 1920 0 1920 5 0 5"
    )
    return "\n".join(lines) + "\n"


def render(old, new, nv=False, proof=None):
    if not old.is_file() or not new.is_file():
        raise FileNotFoundError("Provide both 48 fps prints with --old and --new.")
    (BASE / "work").mkdir(exist_ok=True)
    (BASE / "work/compare.ass").write_text(typeset(), encoding="utf-8-sig")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    scale = "setpts=PTS-STARTPTS,scale=960:540:flags=lanczos+accurate_rnd:in_color_matrix=bt709:out_color_matrix=bt709,setsar=1"
    join = f"[0:v:0]{scale}[a];[1:v:0]{scale}[b];[a][b]hstack=inputs=2:shortest=1,pad=1920:720:0:84:color=0x0C1D24,ass=work/compare.ass[v]"
    codec = (
        [
            "-c:v",
            "h264_nvenc",
            "-preset",
            "p6",
            "-tune",
            "hq",
            "-rc",
            "vbr",
            "-cq",
            "18",
            "-b:v",
            "13M",
            "-maxrate",
            "24M",
            "-bufsize",
            "48M",
        ]
        if nv
        else ["-c:v", "libx264", "-crf", "17", "-preset", "fast"]
    )
    target = [
        "-map",
        "1:a:0",
        *codec,
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-colorspace",
        "bt709",
        "-color_range",
        "tv",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        "-map_metadata",
        "-1",
        "-metadata",
        "title=Still Alive | Paper Orbit + Beneath the Paper",
        str(OUT),
    ]
    if proof is not None:
        join = join.replace(",ass=", f",setpts=PTS+{proof}/TB,ass=")
        target = [
            "-frames:v",
            "1",
            "-an",
            "-q:v",
            "2",
            "-fps_mode",
            "passthrough",
            "work/compare-example.jpg",
        ]
    seek = [] if proof is None else ["-ss", str(proof)]
    sp.run(
        [
            ffmpeg(),
            "-hide_banner",
            "-nostdin",
            "-y",
            "-loglevel",
            "error",
            *seek,
            "-threads",
            "6",
            "-i",
            str(old.resolve()),
            *seek,
            "-threads",
            "6",
            "-i",
            str(new.resolve()),
            "-filter_complex",
            join,
            "-map",
            "[v]",
            *target,
        ],
        cwd=BASE,
        check=True,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--old", type=Path, default=PREV)
    p.add_argument("--new", type=Path, default=NOW)
    p.add_argument("--nv", action="store_true")
    p.add_argument("--proof", type=float)
    args = p.parse_args()
    render(args.old, args.new, args.nv, args.proof)
