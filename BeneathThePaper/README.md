# Still Alive · 模式标本

**The Type Specimen / Beneath the Paper · 纸下之城**

英文歌词动画。采用《传送门》片尾曲录音和歌词。词曲 Jonathan Coulton，演唱 Ellen McLain。字形、版画、三维场景和镜头由工程代码生成。

[创作手记，含结尾](NOTES.md)

## 本地渲染产物

| 文件 | 说明 |
| --- | --- |
| `Still Alive - Beneath the Paper.mp4` | 2560 × 1440，逐行 H.264 High，BT.709，48 fps，2 分 56.46 秒。建议换源使用这一份 |
| `Still Alive - Beneath the Paper 1080p.mp4` | 1920 × 1080，48 fps，使用正片的同一条 AAC 音轨 |
| `Metamorphosis - 32s.mp4` | 从 01:12 到 01:44，连续 1,536 帧。只在截取版的声音首尾做极短淡入和淡出 |
| `Still Alive - Beneath the Paper Comparison.mp4` | 左为《纸上轨道》，右为《纸下之城》。35 段中文提示放在画面外，结尾留白 |
| `Still Alive - Beneath the Paper.zh-Hans.ass` · `Still Alive - Beneath the Paper.zh-Hans.srt` | 65 条简体中文字幕，沿用英文歌词版的底本与时间轴。ASS 保留配色和排版 |
| `Beneath the Paper - 16x9.jpg` · `Beneath the Paper - 4x3.jpg` · `The Type Specimen - Beneath the Paper.png` | 2560 × 1440、1920 × 1440、2400 × 3200 |

英文歌词直接绘制在画面中。播放器若自动读取了同名的简体字幕，关闭外挂轨即可观看原始英文画面。正片保留原曲的长度，统一衰减 2.5 dB 后一次编码为 AAC 立体声，采样率 44.1 kHz。

## 从源码重绘

请自行准备原曲录音，保存为本目录下的 `Still Alive.mp3`，进入 `BeneathThePaper`。使用工作副本做试验，重新生成会写入同名文件。本机使用 Windows、Python 3.12.10、Node.js 24.19.0 和 OpenGL 3.3。Three.js r180 随工程保存在 `vendor/`，无需 npm 安装。Python 依赖包含 FFmpeg。

```powershell
py -3.12 -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -r requirements.txt
node --version
& $python proofread.py
& $python render.py -W 960 --fps 48 --stills 3.35 48.2 79.63 83.5 96.71 99.59 --cols 2 -o work/proof.jpg
& $python render.py -W 1280 --fps 48 --start 72 --length 32 --jobs 4 -o work/test.mp4
```

制作完整成片时，按顺序执行以下命令。默认视频编码使用 NVIDIA NVENC。改用 x264 时给 `release.py` 加 `--cpu`，同时省略其余命令中的 `--nv`。两种编码方式都需要 OpenGL 绘图。

```powershell
& $python release.py --jobs 8
& $python viewing_copy.py --nv
& $python excerpt.py --nv
& $python subtitles.py
& $python cover.py --width 2400
& $python cover.py --wide --width 2560
& $python cover.py --bili --width 1920
```

四段的起点按播放器时间分别是 0、52、97、128 秒。只重画一段时，执行 `& $python release.py --reel 2` 等命令。四段齐全后执行 `& $python release.py --finish`，画面直接封装，声音从完整原曲生成。`render.py --raw` 用于检查二维叠印层，会跳过三维几何与印刷效果。

## 画面结构

- `film/score.py` 分析录音。`space/cuts.json` 的分镜时间以第一拍为原点，换算到播放器时间要加 0.170 秒。`render.py` 直接接收播放器时间。
- `space/rig.cjs` 用 Three.js 构造几何、关节、透视摄影机和逐帧矩阵，`space/press.py` 将网格批量交给本地 OpenGL。`space/metal.vert`、`space/metal.frag` 和 `film/press.glsl` 处理烧蚀、反光、深度、接触阴影、纸纹和套印。`film/punch.py` 提供英文轮廓。
- `space/city.cjs` 与 `space/fonts.cjs` 把字模制成立体活字。`space/dive.cjs` 负责齿轮追逐。`space/metamorph.cjs` 和 `space/traces.py` 负责火炉到机械翅膀的转化。`space/orbit.cjs` 负责交会、收翅和青线回卷。
- `space/library.cjs` 把 3,015 个抽屉装到两侧翼架。`memory.py` 会从本工程重绘 16 组短片，各取 88 帧，按每秒 24 帧回放。抽屉和摄影机按每秒 48 帧运动。第一次渲染这段时会自动建立 `work/projectors.rgba`。如果改过前面的素材镜头，先单独运行 `& $python memory.py` 更新缓存，再重画第四段。
- `work/` 存放分段成片、试印、影片检查日志和首轮样片。首次渲染时会自动创建该目录。

## 检查与对照

```powershell
& $python inspect_print.py "output/Still Alive - Beneath the Paper.mp4" --fps 48
& $python inspect_print.py "extras/Metamorphosis - 32s.mp4" --fps 48 --offset 72
& $python verify_splices.py
& $python compare.py --old "../PaperOrbit/output/Still Alive - Paper Orbit.mp4" --nv
```

`inspect_print.py` 检查解码帧、时间戳、运动变化和五处音频定位。`verify_splices.py` 需要四份渲染中间片，比较三个接缝的音频和前后共 36 帧的原生像素。`proofread.py` 在 60 处校对 278 个英文单词及标点，涉及活字的两处读取同一份字模文本。文字校对无法代替画面遮挡检查。

仅制作对照版时需要旧视频，以及微软雅黑、Georgia 和 Consolas 字体。
