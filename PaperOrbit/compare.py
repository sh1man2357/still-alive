"""Same-frame 48 fps screening of both editions. All labels live in the margins."""

import argparse
import subprocess as sp
from pathlib import Path

from film.score import ffmpeg

BASE = Path(__file__).resolve().parent
PREV = BASE.parent / "DirectorsCut" / "output" / "Still Alive - Directors Cut.mp4"
NOW = BASE / "output" / "Still Alive - Paper Orbit.mp4"
OUT = BASE / "comparison" / "Still Alive - Paper Orbit Comparison.mp4"
LENGTH = 8470 / 48
CUES = [
    (0, "序幕", "左边是导演剪辑版，右边是《纸上轨道》。两部片子共用新版的声音。"),
    (8.17, "眼斑", "留意活蛾翅膀上的眼睛，和那枚红色的针头。"),
    (16.17, "标本室", "镜头第一次离开纸面。前后的夹钳从不同距离合拢。"),
    (23.97, "十九号", "抽屉往外滑，柜阵一直延伸到画外。记住左上角那张缺角的红签。"),
    (31.17, "两道门", "翅膀同时出现在两扇门里。第二次靠近时，活蛾犹豫了一下。"),
    (39.17, "打孔卡", "齿轮咬住纸面，纸带上打出一行承诺。先记住那个 For。"),
    (45.17, "追逐", "镜头跟着活蛾，穿过一层层带齿的圆环。"),
    (52.17, "测谎", "回到纸面。红线还在跳，纸带就盖上了 CALM。"),
    (60.17, "压力表", "留意这颗心上的表盘，它会独自留到最后。"),
    (64.53, "破裂", "同一幅版画裂成七十六块，每一块沿自己的轴翻转。"),
    (68.17, "余压", "背后的齿圈退进暗处。表盘悬在火上，指针先归零。"),
    (75.67, "灰烬", "炉子里留下一个蛾形的空洞。"),
    (83.17, "描线", "远近不同的数据点排成翅膀。"),
    (87.17, "复刻", "同一对翅膀，换了一副骨架。"),
    (91.17, "装配", "齿轮侧着进场，转到正面，成了翅膀上的眼睛。"),
    (97.17, "交会", "两只蛾从不同深度交错飞过。红青两道尾迹在正面合成 ∞。"),
    (100.17, "迟半拍", "活蛾先收翅，机械蛾慢了约 0.63 秒。刚想追，连杆就绷紧了。"),
    (104.17, "告别", "镜头跟着活蛾往外冲，和机械蛾一起被拦在窗内。"),
    (108.17, "隔窗", "窗外的蛾回过头。窗内那一只又做了一遍刚学会的动作。"),
    (112.17, "重量", "远山几乎不动。活蛾落下，花茎弯了。等它飞走，花才弹回去。"),
    (120.17, "转送申请", "保留两拍笑声和那张概率表。"),
    (128.17, "烛火", "齿轮托着蛋糕转动。机械蛾两次靠近，火苗也跟着躲了一下。"),
    (135.17, "向外看", "再看一眼镜片里留下的影子。"),
    (142.67, "换签", "红签从活蛾头顶移到机械蛾那一栏。原来的 20 被盖住了。"),
    (145.36, "翻面", "For 和 On 印在同一块转鼓相邻的两面。"),
    (148.17, "同一格", "十九号又被钉住了。这一次，收翅的动作只做了一半。"),
    (153.17, "柜阵", "抽屉沿着弧面翻转，里面全是睁开的眼睛。"),
    (157.17, "肯定", "三圈翅膀围着瞳孔张开。横幅落下来之前，眼睛还在看。"),
    (161.17, "日蚀", "回到最初那一张纸。"),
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
            ("D6CC8B", "导演剪辑版", "DIRECTOR’S CUT"),
            ("759AFF", "纸上轨道", "PAPER ORBIT"),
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
        "title=Still Alive | Director’s Cut + Paper Orbit",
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
