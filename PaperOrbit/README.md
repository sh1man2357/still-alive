# Still Alive · 模式标本

**The Type Specimen / Paper Orbit · 纸上轨道**

一部用代码制作的英文歌词动画。采用《传送门》片尾曲录音和歌词，词曲 Jonathan Coulton，演唱 Ellen McLain。版画、装置、字形和镜头均由本工程绘制。

[创作手记，含结尾](NOTES.md)

## 本地渲染产物

正片长 2 分 56.46 秒，48 帧每秒。英文是画面的一部分。简体中文字幕可以单独打开。部分播放器会自动加载同名字幕，想看全英文画面时可关闭字幕轨。

| 成品 | 说明 |
| --- | --- |
| `Still Alive - Paper Orbit.mp4` | 换源首选。2560 × 1440，H.264 High，BT.709，逐行，立体声 AAC |
| `Still Alive - Paper Orbit 1080p.mp4` | 1920 × 1080，音频与正片相同 |
| `Still Alive - Paper Orbit Comparison.mp4` | 左为导演剪辑版，右为纸上轨道。29 段中文旁注置于画面外，音轨取自右边 |
| `Still Alive - Paper Orbit.zh-Hans.ass` · `Still Alive - Paper Orbit.zh-Hans.srt` | 65 条外挂字幕，与英文歌词版的中文底本及时间轴一致。ASS 含配色和排版 |
| `Paper Orbit - 16x9.jpg` · `Paper Orbit - 4x3.jpg` · `The Type Specimen - Paper Orbit.png` | 2560 × 1440、1920 × 1440、2400 × 3200。三幅图独立排版 |

## 读工程

- `film/score.py` 从本地录音计算声部特征。乐句起点比文件零点晚 0.170 秒。`space/cuts.json` 的时间按乐句计算，`render.py` 接收播放器时间。
- `space/rig.cjs` 用 Three.js r180 构造场景、几何、透视摄影机和变换矩阵。`space/press.py` 读取逐帧矩阵与网格，在本机 OpenGL 上完成深度测试与多重采样。`space/metal.frag` 画出分阶明暗和交叉排线。
- `space/actors.cjs` 控制前翅、后翅、躯体与机械件。`space/orbit.cjs` 控制双蛾交会，`space/free.cjs` 控制窗内外，`space/finale.cjs` 控制换签、转鼓和柜阵。
- `film/layers.py` 将 17 段合计 114 秒的三维场景与纸面印版合成。其余段落由 `film/sequence.py` 调用。英文字模在 `film/punch.py`，纸纹、油墨与套印偏移在 `film/press.glsl`。
- `work/` 是渲染和校验用的工作目录。分段主片保存在 `reel1.mp4` 至 `reel4.mp4`，可以重绘其中一段再合片。

## 从源码重绘

请自行准备原曲录音，保存为本目录下的 `Still Alive.mp3`，进入 `PaperOrbit`。本次环境为 Windows、Python 3.12.10、Node.js 24.19.0 和支持 OpenGL 3.3 的显卡。Three.js 已放在 `vendor/`，无需 npm 安装。Python 依赖包含 FFmpeg。建议在工作副本中试验，重新出片会写入同名文件。

```powershell
py -3.12 -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -r requirements.txt
node --version
& $python proofread.py
& $python render.py -W 960 --fps 48 --stills 26.58 48.25 68.95 99.58 107.1 146.47 --cols 2 -o work/proof.jpg
& $python render.py -W 1280 --fps 48 --start 97 --length 7 --jobs 4 -o work/duet.mp4
```

正片由四段视频组成。合片时直接复制画面，整首歌只编码一次。默认使用 NVIDIA NVENC，改用 x264 时给 `release.py` 加 `--cpu` 并去掉 `viewing_copy.py` 的 `--nv`。软件编码仍需 OpenGL 绘制图像。

```powershell
& $python release.py --jobs 8
& $python viewing_copy.py --nv
& $python subtitles.py
& $python cover.py --width 2400
& $python cover.py --wide --width 2560
& $python cover.py --bili --width 1920
```

只改双蛾片段时，保留另外三段文件，依次执行 `& $python release.py --reel 3` 和 `& $python release.py --finish`。`render.py --raw` 仅用于检查二维图层，会跳过三维场景和最后的印刷处理。

## 检查与对照

```powershell
& $python inspect_print.py "output/Still Alive - Paper Orbit.mp4" --fps 48
& $python verify_splices.py
& $python compare.py --old "../DirectorsCut/output/Still Alive - Directors Cut.mp4" --nv
```

`verify_splices.py` 需要四段渲染文件。只有对照片需要旧版视频，旁注使用微软雅黑、Georgia 和 Consolas。制作对照片时可省略 `--nv` 改用软件编码。

本次检查覆盖三份视频全部 8,470 帧的时间戳、三个接缝前后共 36 帧画面和八处音频定位。正片采用原曲统一衰减 2.5 dB 后编码的 44.1 kHz 立体声，实测综合响度 −10.7 LUFS，真峰值 −1.5 dBTP。`proofread.py` 在 60 个时间点检查绘制文字，与歌词表的 278 个英文单词及标点核对。它不检测字形遮挡，另用成片抽帧检查构图。
