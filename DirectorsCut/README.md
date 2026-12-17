# Still Alive · 模式标本
### The Type Specimen · Director’s Cut

为《传送门》片尾曲创作的英文歌词动画。词曲 Jonathan Coulton，演唱 Ellen McLain。

[导演手记，含结尾](NOTES.md)

## 本地渲染产物

| 文件 | 用途 |
| --- | --- |
| `output/Still Alive - Directors Cut.mp4` | 推荐用于换源。2560 × 1440，48 fps，逐行 H.264 High，BT.709，立体声 AAC |
| `output/Still Alive - Directors Cut 1080p.mp4` | 1920 × 1080，48 fps，音频与正片相同 |
| `output/Still Alive - Directors Cut.zh-Hans.ass` | 简体中文外挂字幕，保留分拍、字色和排版 |
| `output/Still Alive - Directors Cut.zh-Hans.srt` | 纯文本简体中文字幕，译文和时间轴与 ASS 一致 |
| `output/The Type Specimen - Directors Cut.png` | 2400 × 3200 竖版海报 |
| `comparison/Still Alive - Side by Side.mp4` | 左边为英文歌词版，右边为导演剪辑版。全片同步，底栏有 25 段中文提示，音频取自新版 |

英文直接绘制在画面中。中文字幕可选，部分播放器会自动加载同名外挂。两份正片的时间轴一致，沿用英文歌词版的 65 条中文字幕。对照视频的文字只印在上下留白处，正片没有这些提示。

## 渲染

请自行准备原曲录音，保存为本目录下的 `Still Alive.mp3`，在 `DirectorsCut` 目录打开 PowerShell。实测环境是 64 位 Windows、Python 3.12、OpenGL 3.3 以上。FFmpeg 随 imageio-ffmpeg 安装。完成依赖安装后，正片绘制可以离线进行，与旧工程无关。

~~~powershell
py -3.12 -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install -r requirements.txt
& $py release.py --jobs 8
& $py viewing_copy.py --nv
& $py subtitles.py
& $py cover.py --width 2400
~~~

交付版使用 NVIDIA NVENC，1440p 的 CQ 为 18。无对应编码器时可用 `release.py --cpu` 并省略 `viewing_copy.py` 后的 `--nv`。光栅绘制与纸张着墨仍需要相应的图形环境。内存紧张时可用 `--jobs 2`。使用不同显卡、驱动和编码器时，细节与压缩率可能不同。重新执行会覆盖本目录下对应的输出。

四段素材在 `work/` 下，分界在 52、97 和 128 秒。只调整第三段时可以在四段都存在的情况下执行以下命令。第一行仅重绘选中的一段，第二行重新封装，第三行更新播放副本。

~~~powershell
& $py release.py --reel 3
& $py release.py --finish
& $py viewing_copy.py --nv
~~~

`release.py` 直接复制四段画面码流，抵消分段文件的音频预卷造成的视频起始偏移。整首音乐从原始 MP3 连续编码一次，统一衰减 2.5 dB，AAC-LC 目标码率 320 kb/s，保留 44.1 kHz 立体声。要额外封装一份保留原始 MP3 音频包的存档片，可以使用 `release.py --finish --copy`。

## 局部检查

~~~powershell
& $py render.py -W 640 --fps 48 --stills 26.8 86.07 100.67 101.31 106.94 143.6 --cols 3 -o work/prints.jpg
& $py render.py -W 1280 -H 720 --fps 48 --start 97 --length 11 -o work/duet.mp4
& $py proofread.py
& $py inspect_print.py "output/Still Alive - Directors Cut.mp4" --fps 48
~~~

- 命令行与 `lyrics.tsv` 采用文件时间，单位是秒。场景函数以音乐开头的第一个重拍为零，内部时间比文件时间少 0.170 秒。
- `proofread.py` 抽查 60 处实际绘字调用，与英文底本中的 278 个词核对。修改英文需同步修改场景绘字、时间表与底本。只改中译时，改时间表最后一栏后重跑 `subtitles.py` 即可。
- `inspect_print.py` 比较声音与原录音的波形、检查视频时间戳和亮度变化。AAC 和源 MP3 的压缩包哈希不同是预期结果。短片检查可加 `--offset 97` 等对应起点。
- 如需重制对照视频，额外准备此前的英文歌词版成片，执行 `python compare.py --nv --old "旧版文件路径.mp4"`。默认从同级 LyricEdition 目录读取。对照版的中文标签使用微软雅黑，英字使用 Georgia 和 Consolas。

## 工程索引

| 文件 | 内容 |
| --- | --- |
| `film/score.py`、`film/sequence.py` | 音频分析、场景与切点 |
| `film/etch.py`、`film/punch.py` | 仪表字、大小写、笔画、标点与排字 |
| `film/instrument.py`、`film/creature.py` | 缺角红签、机械构件、两层蛾翼和触须 |
| `film/first.py`、`film/flight.py`、`film/fault.py` | 标本柜、穿门、测谎、表盘与火 |
| `film/mirror.py`、`film/gesture.py`、`film/outside.py` | 蓝图、仿制、双蛾分开的动作轨迹、窗与花 |
| `film/interlude.py`、`film/reversal.py`、`film/last.py` | 转送单、烛火、换签与最后的针 |
| `film/inscription.py`、`film/pressure.py`、`film/away.py`、`film/echo.py` | 英文排印及动作 |
| `film/press.py`、`film/press.glsl` | 时间采样、纸纹、分色、网点和油墨颗粒 |
