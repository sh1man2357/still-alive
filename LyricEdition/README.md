# Still Alive · 模式标本
### The Type Specimen — Lyric Edition

为《Portal》片尾曲创作的程序动画。词曲 Jonathan Coulton，演唱 Ellen McLain。

这是一套可单独使用的英文歌词版工程。画面中的英文由代码绘出。中文以外挂文件交付，默认画面保留英文。先看影片，再读 [创作与翻译手记](NOTES.md)。

## 本地渲染产物

| 文件 | 用途 |
| --- | --- |
| `Still Alive - Lyric Edition.mp4` | 2560 × 1440，48 fps，H.264，直接封装原录音的 MP3 音频包 |
| `Still Alive - Lyrics 1080p.mp4` | 1920 × 1080，48 fps，H.264 和 AAC，便于播放 |
| `Still Alive - Lyric Edition.zh-Hans.ass` | 推荐在支持 ASS 的播放器中加载。单行简体中文，按唱句换行，含两次笑声的分拍和对应字色 |
| `Still Alive - Lyric Edition.zh-Hans.srt` | 纯文本简体中文字幕，译文和时间轴相同 |
| `The Type Specimen - Lyric Edition.png` | 2400 × 3200 竖版海报 |

两份影片使用同一时间轴，均可加载任一中文字幕文件。播放器若没有自动匹配，在字幕菜单里手动打开一份即可。部分播放器会在同目录自动加载字幕，如只想看画面上的英文可关闭外挂字幕。ASS 字体由播放器解析，缺少微软雅黑时可能替换为系统中文字体。视频本身的字形全部来自工程里的路径。

## 重新绘制

请自行准备原曲录音，保存为本目录下的 `Still Alive.mp3`，在 `LyricEdition` 目录打开 PowerShell。实测环境为 Windows 64 位、Python 3.12 和 OpenGL 3.3 以上。首次安装依赖需要联网。FFmpeg 由 imageio-ffmpeg 提供，随后可离线绘制。

```powershell
py -3.12 -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install -r requirements.txt
```

通用命令默认采用软件编码和 AAC。可指定任意正帧率与偶数宽高。省略高度时按 16∶9 取整，其他比例保留完整构图并补深墨色边缘。

```powershell
& $py render.py -W 1920 -H 1080 --fps 30 --jobs 6 -o "output/Example.mp4"
```

以下命令重现交付规格，重新运行会覆盖同名输出。母版使用 NVIDIA 硬件编码。没有对应编码器时，可去掉前两行的 `--nv`，并把第一行的 `--crf 19` 换成 `--crf 15`。不同平台、图形驱动、字体回退与压缩器可能产生轻微差异。

```powershell
& $py render.py -W 2560 -H 1440 --fps 48 --jobs 8 --nv --crf 19 --copy
& $py viewing_copy.py --nv
& $py subtitles.py
& $py cover.py --width 2400
```

## 校样与检查

```powershell
& $py render.py -W 640 --fps 48 --stills 2.04 13.46 63.66 81.83 110.90 159.84 --cols 3 -o work/pages.png
& $py render.py -W 1280 -H 720 --fps 25 --start 145 --length 4 -o work/turn.mp4
& $py proofread.py
& $py inspect_print.py "output/Still Alive - Lyric Edition.mp4" --fps 48
```

- 命令行的时间和 `lyrics.tsv` 均从音频开头算起，单位是秒。绘制函数以第一个重拍为零点，内部时间比文件时间少 0.170 秒。
- `--copy` 在整片渲染时直接封装源音轨。片段渲染自动改用 AAC。只选取录音中的音频流，封面不会参与绘图或封装。
- `--instant` 关闭快速段的三次时间采样。`--raw` 跳过纸张与分色着墨，适合没有图形环境的机器检查动作。默认完整画质需要 OpenGL。
- `--jobs` 控制绘制进程数。内存较少时可用 2。软件编码线程数用 `--threads` 调整。工作文件位于 `work/`，首次运行会自动建立音频分析缓存。
- `subtitles.py` 从 `lyrics.tsv` 输出 UTF-8 字幕。它核对英文底本、时码先后、持续时间及中文阅读速度。修改译文只需改最后一栏，随后重新运行该命令。英文画面按镜头排字，改动时间表不会修改已绘入场景的文字。
- `proofread.py` 在 60 处读取真实排印调用，去掉套印、翻牌背面和被概率表盖住的旧单据，核对全部英文的顺序、大小写及标点。它检查用字，遮挡和节奏仍需看实际样片。
- `inspect_print.py` 比较音频包哈希和五处解码波形，并逐帧检查时间戳、相邻帧变化和亮度。检查短片段时加上对应的 `--offset` 秒数。

## 工程索引

| 文件 | 职责 |
| --- | --- |
| `render.py`、`viewing_copy.py` | 并行渲染队列、FFmpeg 封装与播放版转码 |
| `film/score.py`、`sequence.py` | 分频能量、旋律估计、28 段切点。表内省略的同级文件前缀都是 `film/` |
| `etch.py`、`punch.py` | 纸面几何、仪表字、手绘大小写、重体与斜体、字距和铅字动作 |
| `inscription.py`、`pressure.py` | 标本室与第一次副歌的排印，纸带、裂解、火和数据的文字调度 |
| `away.py`、`echo.py` | 室外、检验单、翻牌、末段应答和收光前的两行小字 |
| `instrument.py`、`creature.py` | 机械构件、蛾翼版画、触须和四翼投影 |
| `first.py`、`flight.py`、`fault.py`、`mirror.py` | 标本台、逃离、测谎、压力表、火与机械仿制 |
| `outside.py`、`interlude.py`、`reversal.py`、`last.py` | 地平线、转送、观察反转、复制、日蚀与尾声 |
| `press.py`、`press.glsl` | 时间采样、纸张纤维、网点、错版和颗粒 |
| `cover.py` | 从字模与两只蛾重新排版竖幅海报 |

旧版成片及工程不参与渲染。此目录只需自己的文件。
