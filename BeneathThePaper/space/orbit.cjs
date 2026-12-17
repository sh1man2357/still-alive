const {
  T,
  C,
  rad,
  tau,
  sin,
  cos,
  PI,
  sqrt,
  exp,
  abs,
  atan2,
  hypot,
  min,
  max,
  step,
  S,
  mix,
  ease,
  bump,
  waver,
  tint,
  rand,
  track,
  solid,
  group,
  object,
  box,
  band,
  panel,
  disc,
  bead,
  rod,
  bar,
  cogs,
  ticks,
  stud,
  camera,
} = require('./rig.cjs')
const { insect, needle, motes, flap, iris, wheel } = require('./actors.cjs')

const period = 1 / 0.233,
  end = (3 * period) / 4
// Construct the crossed curves in the reveal camera's plane. Lift each
// point along its viewing ray, so they never touch in three dimensions.
function path(q, k) {
  const v = (q * tau) / period,
    z = 307 * k * cos(v) - 36
  const f = (1580 - z) / 1580
  return [-585 * k * sin(v) * f, -267 * k * sin(2 * v) * f, z]
}
// The teal thread remains one continuous 3D curve. The tail is wound onto
// a reel while the last sample stays bolted to the moth's thorax.
function ribbon(root, s, k, bolt) {
  const red = k > 0
  const coil = red ? 0 : S(2.75, 3.89, s)
  const pull = S(4.87, 5.96, s),
    back = S(6.02, 6.35, s)
  const strain = bump(5.81, 6.23, s)
  const reveal = S(4.82, 5.66, s)
  const reel = [-1123 + 276 * reveal, 174 - 188 * reveal, -96 - 99 * reveal]
  if (!red && coil > 0.001) {
    let winding = group(root, ...reel, 19 * pull + 8 * back, coil)
    let radius = 157
    winding.rotation.y = -rad * (36 - 21 * pull)
    disc(winding, 0, 0, -113, radius, 136, C.steel)
    disc(winding, 0, 0, -31, radius - 19, 19, C.ink)
    band(winding, 0, 0, -5, 129, 7, 17, C.cyan)
    for (let i = 0; i < 4; i++) band(winding, 0, 0, -104 + 16 * i, 144, 6, 13, C.teal)
    wheel(winding, 0, 0, 6, 113, 76 * s - 292 * pull + 198 * back, C.brass, 27)
    cogs(winding, 0, 0, -35, 166, 48, 76 * s - 292 * pull + 198 * back, C.ink, 0.86, 0.16)
    stud(winding, 0, 0, 21, 31, C.red)
    rod(winding, [0, 0, -54], [-700, 0, -54], 34, C.steel)
  }
  let life = red ? 1 - S(2.92, 3.6, s) : 1 - 0.6 * coil + 0.36 * strain
  if (life < 0.003) return
  let n = 192,
    last = min(s, end)
  let cut = red ? S(2.76, 3.55, s) : 0
  let color = red ? C.red : tint(C.cyan, 0xd5a65a, S(5.07, 5.98, s))
  let output = (f) => {
    const a = path(f * last, k)
    if (red || !coil) return a
    let q = sin(f * PI)
    let sag = 179 * (1 - pull) + 148 * back + 22 * bump(6.24, 6.5, s)
    let h = [
      mix(reel[0], bolt[0], f) - 61 * q * (1 - pull),
      mix(reel[1], bolt[1], f) + sag * q + 23 * sin(16 * f - 44 * s) * bump(6.02, 6.34, s) * q,
      mix(reel[2], bolt[2] - 22, f) - 108 * q * (1 - pull) + 93 * q * back,
    ]
    const wind = S(0.14 * f, 0.71 + 0.23 * f, coil)
    return a.map((v, i) => mix(v, h[i], wind))
  }
  let prev = output(0)
  for (let j = 1; j <= n; j++) {
    const f = j / n,
      a = prev,
      b = output(f)
    prev = b
    if (f < 0.72 * cut) continue
    let v = life * (0.82 + 0.21 * S(0.5, 1, f))
    let dark = 17 * v + 1.4
    rod(root, a, b, dark, C.black, 8)
    const up = (p, z) => [p[0], p[1], p[2] + z]
    rod(root, up(a, dark * 0.88), up(b, dark * 0.88), 13 * v, color, 9)
    rod(root, up(a, dark * 1.57), up(b, dark * 1.57), 3.2 * v, red ? C.sun : C.white, 6)
    if (!red && j % 6 === 0 && coil > 0.04) {
      let l = coil * (6 + reveal * 3.3)
      bead(root, ...up(a, dark * 0.9), l, C.ink)
      bead(root, ...up(a, dark * 0.9 + l * 0.65), l * 0.68, j % 18 === 0 ? C.red : C.gold)
    }
  }
  if ((red && s < 3.35) || (!red && coil < 1)) {
    for (let i = 0; i < 82; i++) {
      let f = (s * 0.49 + i / 82) % 1
      let q = output(f)
      let a = 35 * f + 6 * s
      let r = (17 + 19 * sin(i * 17)) * (1 - coil)
      let size = life * (1 - coil) * (1 + (i % 5))
      if (size > 0.11) bead(root, q[0] + r * cos(a), q[1] + r * sin(a), q[2] + 8, size, color)
    }
  }
}
function traveller(root, s, k, t) {
  const live = k > 0,
    slow = S(2.65, 3.36, s),
    leave = S(4.9, 5.45, s),
    machine = !live
  let q = min(s, end)
  let [x, y, z] = path(q, k)
  const hang = live
    ? [
        [3.2, 461, -23, 65, -58, 0.74],
        [3.66, 402, -3, 48, -64, 0.82],
        [4.5, 403, -23, 2, -58, 0.86],
        [4.92, 371, -38, 4, -55, 0.85],
        [5.3, 506, -174, 177, 46, 0.74],
        [5.76, 414, -82, 614, 127, 0.72],
        [6.08, 306, 32, 849, 174, 0.72],
        [6.5, 107, 96, 503, 239, 0.56],
        [6.83, 20, 75, 132, 328, 0.48],
        [7, 0, 0, 0, 399, 0.467],
      ]
    : [
        [3.2, -459, 25, -40, 58, 0.78],
        [3.52, -448, 34, -9, 57, 0.78],
        [4, -431, 34, 6, 56, 0.77],
        [4.53, -404, 19, 0, 60, 0.84],
        [5.27, -398, 15, 24, 65, 0.83],
        [5.67, -249, -52, 136, 67, 0.77],
        [6, -83, -122, 192, 65, 0.69],
        [6.31, -345, -84, -58, 82, 0.63],
        [6.5, -435, -57, -88, 92, 0.59],
        [6.76, -418, -50, -92, 90, 0.57],
        [7, -426, -60, -123, 80, 0.51],
      ]
  let [X, Y, Z, A, R] = track(s, hang)
  let v = (q * tau) / period,
    angle = 90 + atan2(-534 * k * cos(2 * v), -585 * k * cos(v)) / rad
  // A directed turn avoids a one-frame 360° wrap as the two tangents oppose.
  if (slow < 1) A = mix(angle, A + (live ? 360 : 0), slow)
  let size = mix(0.437 + 0.068 * sin(4.75 * s + k) + (!live ? 0.7 : 0.1) * (1 - S(0, 0.46, s)), R, slow)
  const beatAt = live ? 3.25 : 3.88,
    call = s - beatAt
  const fold = live
    ? 65 * bump(-0.03, 0.52, call) - 8 * bump(0.43, 0.88, call)
    : track(call, [
        [0, 0],
        [0.11, 21],
        [0.22, 62],
        [0.37, 66],
        [0.51, -12],
        [0.59, 3],
        [0.68, 0],
      ])[0]
  const bow = live
    ? -29 * bump(-0.015, 0.55, call) + 9 * bump(0.45, 0.89, call)
    : 33 * S(0.04, 0.27, call) - 38 * S(0.35, 0.55, call) + 5 * S(0.56, 0.7, call)
  x = mix(x, X, slow)
  y = mix(y, Y, slow) - fold * (live ? 1.06 : 0.69)
  z = mix(z, Z, slow)
  ribbon(root, s, k, [x, y, z])
  const brake = bump(6.01, 6.35, s)
  let g = group(root, x, y, z, A + bow + (live ? 0 : brake * 11), size)
  const wait = slow * (1 - leave)
  let beat = mix(0.8 * flap(live ? t : s, live ? 1.94 : 2, k), 10 + fold, wait)
  if (live) beat = mix(beat, flap(t, 1.73) * 0.87, S(6.48, 7, s))
  const bank = mix(k * 21 * sin(1.53 * s + 0.5), 4, wait)
  insect(g, t, machine, beat, bank, mix(live ? 21 : 11, 7, wait), 0.95 - 0.82 * S(5.92, 6.41, s))
}
function lemniscate(w, s) {
  const { scene: g, t, b } = w,
    align = 1 - S(0, 1.98, s),
    reach = S(2.88, 4.65, s) * (1 - S(5.4, 6.7, s))
  camera(
    w,
    1091 * align - 121 * reach - 483 * bump(4.91, 6.89, s),
    453 * align * cos(2.36 * s) + 72 * reach + 202 * bump(4.91, 6.89, s),
    1580 - 481 * align - 53 * reach - 83 * bump(4.91, 6.89, s),
    0,
    0,
    0,
    -39 * align + 3 * reach + 8 * bump(4.91, 6.89, s),
    1580 - 158 * align,
  )
  w.sky = C.deep
  w.air = 5500
  w.lux = 0.54
  w.focus = 1620
  const f = S(0.16, 1.94, s) * (1 - S(5.34, 6.7, s)),
    rest = S(2.65, 3.54, s) * (1 - S(5.15, 6.41, s))
  for (let k of [-1, 1]) {
    let h = group(g, k * 4100 * (1 - S(-0.91, -0.06, s)), 0, -770, -7 + 4.8 * s - 10 * S(2.4, 3.44, s))
    h.rotation.y = k * rad * (7 + 4 * f + 18 * rest)
    const light = k < 0,
      base = light ? C.paper : C.navy,
      ink = light ? C.ink : C.teal,
      accent = light ? C.red : C.cyan
    box(h, 3500 * k, 0, -48, 7000, 6600, 92, base, 0, 0.97)
    const pos = k * (1170 + 980 * f + 490 * rest)
    let design = group(h, k * 540, 0, 1, -k * 8 * s)
    for (let d of [88, 96, 212, 668, 679]) {
      band(design, 0, 0, 0, d, 2, 1, light ? 0xb7a88a : 0x215169, 0, 108, 1)
    }
    ticks(design, 651, 1, 72, 15, 2.2, light ? 0xad9775 : 0x286379, 0, 6)
    disc(design, 0, 0, 3, 34 + 11 * b[0], 2, accent)
    disc(design, 0, 0, 5, 15, 1, base)
    const dial = group(h, pos, 0, 0, k * 32 * s)
    panel(dial, light ? 'rule0' : 'rule1', 0, 0, 5, 1520, 1520)
    band(dial, 0, 0, 14, 824, 11, 41, ink)
    band(dial, 0, 0, 25, 923, 32, 48, ink)
    cogs(dial, 0, 0, 94, 1081, 84, 29 * k * s, ink, 0.91, 0.1)
    for (let j = 0; j < 4; j++) band(dial, 0, 0, 12, 255 + j * 81, 3, 19, ink)
    for (let j = 0; j < 12; j++)
      stud(dial, 924 * cos((tau * j) / 12), 924 * sin((tau * j) / 12), 57, 17, accent)
    disc(dial, 0, 0, 14, 187 + 15 * b[0], 56, accent)
    disc(dial, 0, 0, 43, 95, 10, base)
    box(h, 9 * k, 0, 36, 6, 3200, 12, light ? C.ink : C.cyan)
    for (let j = -16; j <= 16; j++) box(h, k * 32, 64 * j, 34, j % 4 ? 17 : 41, 2.1, 3, ink)
  }
  if (s >= 0) for (let k of [-1, 1]) traveller(g, s, k, t)
  motes(g, s, 107, 3300, C.white)
}
module.exports = { lemniscate }
