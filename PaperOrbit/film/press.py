"""Offline raster press and a simple parallel frame queue."""

from pathlib import Path

import moderngl as gl
import numpy as np
import skia as sk

from .score import LEAD, at


def stock():
    rng = np.random.default_rng(472)
    w, h = 2304, 1296

    def layer(k, ky=None):
        x = w // k
        y = h // (ky or k)
        a = rng.normal(127, 48, (y, x)).clip(0, 255).astype("u1")
        im = sk.Image.fromarray(
            a.reshape((y, x, 1)), colorType=sk.ColorType.kGray_8_ColorType
        )
        pix = im.resize(w, h, sk.SamplingOptions(sk.FilterMode.kLinear)).toarray()
        return pix.reshape(h, w).astype("f") - 127

    arr = np.stack(
        [
            layer(4) * 0.5 + layer(11) * 0.65 + layer(22) * 0.43 + layer(93) * 0.5,
            layer(2) * 0.9 + layer(5) * 0.34,
            layer(10, 1) * 0.38 + layer(1, 14) * 0.32 + layer(53) * 0.86,
            layer(1) * 0.98 + layer(4, 2) * 0.43,
        ],
        axis=2,
    )
    return (arr + 127).clip(0, 255).astype("u1")


class Press:
    def __init__(self, w, h):
        ctx = gl.create_standalone_context(require=330)
        self.ctx = ctx
        self.dev = ctx.info["GL_RENDERER"]
        self.buf = ctx.texture((w, h), 4)
        self.paper = ctx.texture((2304, 1296), 4, stock().tobytes())
        self.buf.repeat_x = self.buf.repeat_y = False
        self.paper.build_mipmaps()
        self.fb = ctx.simple_framebuffer((w, h), components=4)
        self.prog = ctx.program(
            vertex_shader="""#version 330
            out vec2 uv;
            void main(){
                uv=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));
                gl_Position=vec4(uv*2.-1.,0.,1.);
            }""",
            fragment_shader=Path(__file__).with_name("press.glsl").read_text("utf-8"),
        )
        self.prog["plate"] = 0
        self.prog["world"] = 3
        self.stage = None
        self.prog["stock"] = 1
        self.prog["size"] = (w, h)
        self.vao = ctx.vertex_array(self.prog, [])
        self.out = bytearray(w * h * 4)

    def prepare(self, times):
        from space.press import Stage

        self.stage = Stage(self, times)

    def close(self):
        if self.stage:
            self.stage.close()

    def process(self, arr, t, amount=1):
        self.buf.write(arr)
        if self.stage:
            self.stage.process(self)
        self.buf.use(0)
        self.paper.use(1)
        self.prog["time"] = t
        self.prog["strength"] = amount
        self.fb.use()
        self.vao.render(mode=gl.TRIANGLES, vertices=3)
        self.fb.read_into(self.out, components=4)
        return self.out


# Use a short shutter for the rapid camera movements and the print rollers.
# The fibre pattern is applied later, once per output frame, after integration.
EXPOSURES = (
    (3.68, 4),
    (6.82, 8),
    (15.38, 16.72),
    (25, 27.55),
    (30.02, 31.53),
    (33.12, 34.23),
    (35.1, 37.9),
    (39, 49.96),
    (52, 53.06),
    (55.95, 59.72),
    (63.62, 64.94),
    (68.22, 70.96),
    (72.56, 74.91),
    (76.51, 78.8),
    (82.01, 82.97),
    (85.07, 86.31),
    (87.07, 90.72),
    (97, 103.6),
    (112.06, 114.5),
    (120.3, 121.5),
    (124, 124.43),
    (128, 129.7),
    (142.52, 144.54),
    (146.16, 146.5),
    (148.01, 148.97),
    (153.14, 156.65),
    (157.58, 160.98),
    (166, 167.7),
    (170.38, 172.1),
)
_scratch = None


def draw(buf, w, h, time, fps=0):
    from .layers import layer
    from .sequence import SCENES

    global _scratch
    info = sk.ImageInfo.Make(
        w, h, sk.ColorType.kRGBA_8888_ColorType, sk.AlphaType.kPremul_AlphaType
    )
    surf = sk.Surface.MakeRasterDirect(info, buf)
    t = time - LEAD

    def expose(target, instant):
        c = target.getCanvas()
        c.save()
        c.clear(0xFF101E29)
        c.translate(w / 2, h / 2)
        z = min(w / 1920, h / 1080)
        c.scale(z, z)
        if abs(w * 9 - h * 16) > 16:
            c.clipRect(sk.Rect.MakeXYWH(-960, -540, 1920, 1080))
        if not layer(c, instant, *at(instant)):
            for cut, fn in SCENES:
                if instant < cut:
                    fn(c, instant, *at(instant))
                    break
        c.restore()

    expose(surf, t)
    if fps and any(start < t < stop for start, stop in EXPOSURES):
        lag = min(0.089 / fps, 0.0033)
        if all(abs(cut - t) > lag for cut, _ in SCENES):
            if _scratch is None or (_scratch.width(), _scratch.height()) != (w, h):
                _scratch = sk.Surface.MakeRaster(info)
            for when, wt in [(t - lag, 1 / 3), (t + lag, 1 / 4)]:
                expose(_scratch, when)
                _scratch.draw(surf.getCanvas(), 0, 0, sk.Paint(Alphaf=wt))
    surf.flushAndSubmit()
