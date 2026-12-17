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
function ribbon(root, s, k) {
  const life = 1 - S(2.8, 3.45, s),
    r = k > 0 ? C.red : C.cyan
  if (!life) return
  const last = min(s, 3.205)
  const n = 146,
    hi = (last / (period / 2)) * n
  for (let i = 0; i < hi; i++) {
    let u = (i * period) / (2 * n),
      a = path(u, k),
      b = path(min(last, u + period / (2 * n)), k)
    let f =
      (0.74 + 0.26 * S(last - 1, last, u)) * life * (1 - S(2.56, 3.11, s) * (1 - S(s - 1.8, s - 0.86, u)))
    if (f < 0.035) continue
    rod(root, a, b, 17 * f, C.ink, 8)
    let x = [a[0], a[1], a[2] + 14],
      y = [b[0], b[1], b[2] + 14]
    rod(root, x, y, 12.8 * f, r, 9)
    rod(
      root,
      [a[0], a[1] - 2, a[2] + 25],
      [b[0], b[1] - 2, b[2] + 25],
      3.6 * f,
      k > 0 ? C.sun : C.white,
      5,
    )
    if (i % 4 === 0) {
      let h = (i * tau) / (2 * n)
      bead(root, a[0] + 29 * cos(h) * f, a[1] + 38 * cos(2 * h) * f, a[2] + 4, 4 * f, r)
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
  if (!live && s > 5.24) {
    let f = S(5.24, 5.9, s),
      a = [-1400, 380, -267],
      b = [x, y, z - 10]
    let pt = (q) => a.map((v, i) => mix(v, b[i], q * f))
    rod(root, a, pt(1), 17, C.ink)
    rod(
      root,
      a.map((v, i) => (i === 2 ? v + 17 : v)),
      pt(1).map((v, i) => (i === 2 ? v + 17 : v)),
      3,
      C.gold,
    )
    for (let i = 1; i <= 16; i++) bead(root, ...pt(i / 16), 10, C.brass)
  }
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
    693 * align - 121 * reach,
    -323 * align + 72 * reach,
    1580 - 196 * align - 53 * reach,
    0,
    0,
    0,
    -17 * align + 3 * reach,
  )
  w.sky = C.deep
  w.air = 5500
  const f = S(0.16, 1.94, s) * (1 - S(5.34, 6.7, s)),
    rest = S(2.65, 3.54, s) * (1 - S(5.15, 6.41, s))
  for (let k of [-1, 1]) {
    let h = group(g, 0, 0, -770, -7 + 4.8 * s - 10 * S(2.4, 3.44, s))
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
  for (let k of [-1, 1]) ribbon(g, s, k)
  for (let k of [-1, 1]) traveller(g, s, k, t)
  motes(g, s, 107, 3300, C.white)
}
module.exports = { lemniscate }
