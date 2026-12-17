![Still Alive · 模式标本横版海报，一只蛾的左翼是橙红色的眼斑，右翼由金色齿轮和蓝色翅脉组成](assets/still-alive.jpg)

<h1 align="center">模式标本 · The Type Specimen</h1>

<p align="center">
  <strong>一只蛾被编成第十九号。</strong><br>
  仪器量过它的一生，唯独漏掉了离开这件事。
</p>

<p align="center">
  为《Portal》片尾曲《Still Alive》创作的独立动画短片<br>
  <sub>词曲 Jonathan Coulton　·　演唱 Ellen McLain</sub>
</p>

<p align="center">
  <a href="assets/the-type-specimen.jpg">竖版海报</a> ·
  <a href="NOTES.md">创作手记与分镜</a> ·
  <a href="#版本与目录">版本目录</a> ·
  <a href="#重绘">重绘指南</a>
</p>

## 版本与目录

| 目录 | 内容 |
| --- | --- |
| 根目录 | 原版《模式标本》，见[创作手记与分镜](NOTES.md) |
| [LyricEdition](LyricEdition/) | 英文歌词版，附简体中文字幕生成脚本 |
| [DirectorsCut](DirectorsCut/) | 导演剪辑版，支持分段渲染与新旧画面对照 |
| [PaperOrbit](PaperOrbit/) | 《纸上轨道》，用 Three.js 构建三维场景 |
| [BeneathThePaper](BeneathThePaper/) | 《纸下之城》，加入立体活字、齿轮追逐与抽屉放映 |
| [Bilibili](Bilibili/) | 使用英文歌词版绘图代码的封面生成脚本 |

仓库包含源码、创作手记、歌词和字幕时间表。原曲录音、成片和渲染缓存未上传。请自行准备可使用的《Still Alive》录音，命名为 `Still Alive.mp3`，放在要渲染的版本的 `render.py` 旁。镜头按约 176.46 秒的录音编排，前奏或时长不同可能导致音画错位。

下文介绍原版。其他版本请进入对应目录，按各自的 README 操作。

## 重绘

Windows 实测使用 64 位 Python 3.12、Skia、OpenGL 和 FFmpeg。首次安装依赖需要联网。完成安装后，渲染只读取本地代码与音频。

在工程根目录打开 PowerShell。以下命令会建立本工程的独立 Python 环境。

```powershell
py -3.12 -m venv .venv
$py = ".\.venv\Scripts\python.exe"
& $py -m pip install -r requirements.txt
```

通用渲染命令使用 libx264 和 AAC。可以调整宽、高和帧率。视频宽高须为偶数，省略高度会自动按 16∶9 取整。其他宽高比保留完整画幅，空白处填深墨色。

```powershell
& $py render.py --width 1920 --height 1080 --fps 30 --jobs 6 -o "output/Still Alive.mp4"
```

下列命令对应交付规格。首行输出 2560 × 1440、48 fps、H.264 和原声 MP3，第二行从母版生成 1080p AAC 版，第三行重绘 2400 × 3200 的竖版海报。若无 NVIDIA 硬件编码器，删掉前两行的 `--nv`。在软件编码模式下，建议将第一行的 `--crf 19` 改为 `--crf 15`。

```powershell
& $py render.py -W 2560 -H 1440 --fps 48 --jobs 8 --nv --crf 19 --copy -o "output/Still Alive - The Type Specimen.mp4"
& $py viewing_copy.py --nv
& $py cover.py --width 2400
```

渲染器会覆盖命令指定的同名成片。复用已有交付目录时，请按需另取输出名。

## 检查某个镜头

所有命令行时间都按音频起点计秒。单帧与连续渲染使用同一套时间函数。以下命令依次输出六帧样张、指定片段和整片的解码检查结果。

```powershell
& $py render.py -W 640 --fps 48 --stills 2.3 14.4 63.2 86.38 114.5 158.7 --cols 3 -o work/proof.png
& $py render.py -W 1280 -H 720 --fps 25 --start 83 --length 5 -o work/preview.mp4
& $py inspect_print.py "output/Still Alive - The Type Specimen.mp4" --fps 48
```

- `--copy` 只对整首歌直接封装原音频。指定起点或长度时，片段会使用 AAC，避免从 MP3 包中间剪断。
- `--instant` 省略快速运动段的时间采样。默认在同一镜头内对前、中、后三个时刻加权累积，硬切处不会跨镜混合。
- `--raw` 跳过 OpenGL 印刷处理，适用于检查几何与动作。完整质感需要支持 OpenGL 3.3 的图形环境。
- `--jobs` 控制并行绘制进程数。内存紧张可降至 2。软件编码线程数用 `--threads` 控制。
- `work/score.npz` 是可再生的音频分析缓存。删除它会触发重新分析。修改输入音频或分析代码后也会重新计算。
- `inspect_print.py` 会对比音频包哈希及五处波形的时间偏移，逐帧解码视频，并在 `work` 下写入时间戳和画面变化数据。检查短片段时可传入 `--offset 83` 一类的起始秒数。

## 工程地图

| 文件 | 作用 |
| --- | --- |
| `render.py` | 命令行、按顺序提交并行帧、共享内存、FFmpeg 封装 |
| `film/score.py` | 解码原声、提取分频能量与音高走势 |
| `film/sequence.py` | 全片 28 段的切点和绘制函数 |
| `film/etch.py` | 绘制工具、手写字形路径、纸面坐标和曲线插值 |
| `film/creature.py` | 蛾翼版画、躯体、触须和四翼透视投影 |
| `film/instrument.py` | 刻度、针、印章、镜片与孔径 |
| `film/first.py`、`film/flight.py` | 收集、脱离和第一次追逐 |
| `film/fault.py`、`film/mirror.py` | 纸带、心脏、裂片、火、仿制和双人舞 |
| `film/outside.py`、`film/interlude.py` | 风景、拒绝转送与蛋糕 |
| `film/reversal.py`、`film/last.py` | 观察反转、复制、日蚀与尾声 |
| `film/press.py`、`film/press.glsl` | 时间采样、纸张纤维、网点、套色和曝光颗粒 |

程序中的随机数均设定了种子。不同操作系统、图形驱动与视频编码器可能产生细微的像素和压缩差异。音频只选用第一条声音流，MP3 内嵌的封面不会参与绘图或封装。
