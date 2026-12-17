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

function landscape(p, s, away = false) {
  panel(p, 'sky', 0, 0, -12000, 32300, 15670, C.zero, 0, 1)
  let sun = group(p, away ? 4130 : 800, -433, -10010, 0, 7.09)
  disc(sun, 0, 0, 0, 243, 6, C.red, 124, 1)
  for (let i = 0; i < 5; i++) band(sun, 0, 0, 8, 244 + 66 * i, 1.74, 2, 0xb48967, 0, 122, 1)
  ticks(sun, 0 + 520, 14, 180, 97, 2, C.white, 4 * s, 6, 2.12)
  ticks(sun, 240, 17, 60, 24, 2, C.sun, 0, 3, 4)
  const t = [-7650, -4980, -3220, -1970, -811]
  for (let j = 0; j < 5; j++) {
    const sc = (1610 - t[j]) / 1530
    panel(p, 'ridge' + j, 0, (321 + 80 * j) * sc, t[j], 3800 * sc, 910 * sc, C.zero, 0, 1)
  }
  for (let j = -6; j <= 6; j++) {
    let h = group(
      p,
      275 * j - 11 * s,
      887,
      -396 - 127 * sin(4.2 * j),
      9 * waver(0.52 * s + j),
      0.99 + 0.21 * cos(j * 14),
    )
    panel(h, 'fern' + ((j + 6) % 3), 0, -202, 0, 460, 910, C.zero, 0, 1)
  }
  let r = rand(98)
  for (let j = 0; j < 82; j++) {
    let z = -5491 * r(),
      x = (r() - 0.5) * 5508 + s * (44 + 27 * r()),
      y = (r() - 0.5) * 1636 + 32 * waver(s * 0.74 + j)
    let k = group(p, x, y, z, 89 * waver(s * 0.36 + j), 0.6 + r())
    box(k, 0, 0, 0, 2, 26, 2, j % 4 ? C.white : C.ink)
    bead(k, 0, -13, 0, 4, j % 4 ? C.white : C.ink, 2)
  }
}
function room(w, s) {
  const { scene: p, t } = w
  const push = S(0, 2.71, s)
  const q = S(2.6, 4.39, s)
  const hit = bump(2.55, 2.92, s)
  // The iris is a solid object on the camera's side of the outside world.
  const f = 1580,
    cz = 1690 - 893 * push + 1251 * q - 57 * hit + 23 * sin(0.99 * s)
  const cx = 222 * q,
    cy = 0
  const rad0 = 226 + 1142 * S(0, 2.47, s) - 1024 * q
  const look = (-cx * cz) / f,
    drift = 108 * sin(s * 1.55) * (1 - q)
  camera(w, look + drift, 0, cz, look + drift, 0, 0, 0, f)
  w.sky = C.deep
  w.lux = 0.61
  w.focus = cz + 219
  w.exposure = 0.95
  w.heat = -0.1
  landscape(p, s)
  let g = group(p, drift, 0, 0)
  let r = (rad0 * cz) / f
  band(g, 0, 0, -126, r * 8, r * 7, 235, C.black, 0, 136)
  band(g, 0, 0, -3, r + 182, 181, 25, C.navy, 0, 104)
  band(g, 0, 0, 8, r + 26, 24, 34, C.ink, 0, 144)
  band(g, 0, 0, 31, r + 17, 6, 9, C.gold, 0, 125)
  band(g, 0, 0, 18, r + 104, 6, 12, C.teal, 0, 124)
  cogs(g, 0, 0, 10, r * 1.73, 91, 16 * s, C.dim, 0.865, 0.074)
  ticks(g, r + 96, 31, 132, 41, 3.3, C.steel, s * 6, 11, 1.51)
  for (let i = 0; i < 10; i++) {
    let a = group(g, 0, 0, 15, i * 36 + 11 * s)
    stud(a, 0, -r - 141, 11, 18, C.gold)
    box(a, 0, -r - 429, 0, 4, 517, 4, C.blue)
  }
  // The first bars pass ahead of the lens, forcing the dolly to retreat.
  for (let i = -3; i <= 3; i++) {
    const a = 2.38 + 0.071 * (3 - i)
    let fall = S(a, a + 0.56, s),
      stop = fall + (0.063 * bump(a + 0.39, a + 0.66, s) - 0.037 * bump(a + 0.62, a + 0.85, s))
    let y = -1356 + stop * (1763 - 28 * abs(i))
    if (!fall) continue
    const x = 116 * i,
      zz = -147 - 8 * i * i
    box(g, x, y - 1060, zz, 25, 2120, 23, C.ink)
    box(g, x - 8, y - 1060, zz + 13, 4, 2117, 3, C.gold)
    bead(g, x, y, zz, 17, C.red)
    for (let j = 0; j < 24; j++) box(g, x + 4, y - 44 - j * 35, zz + 13, j % 4 ? 6 : 11, 2.3, 3, C.steel)
  }
  let [x, y, z, a, size] = track(s, [
    [0, 0, 0, -120, 39, 0.494],
    [0.54, 104, -141, -112, 89, 0.49],
    [1.4, 281, -54, -367, 125, 0.39],
    [2.4, 545, -35, -832, 152, 0.34],
    [2.93, 457, -80, -1100, 225, 0.37],
    [3.46, 399, -159, -1320, 269, 0.38],
    [3.96, 512, -195, -1621, 304, 0.37],
    [4.63, 518, -317, -2556, 401, 0.32],
    [5.76, 914, -451, -3919, 439, 0.24],
    [7.99, 1710, -628, -6081, 388, 0.08],
  ])
  let turn = S(2.78, 3.16, s) * (1 - S(3.52, 4.06, s))
  let live = group(p, x, y, z, a, size)
  insect(
    live,
    t,
    false,
    mix(flap(t, 1.73) * 0.87, 10 + 55 * bump(3.12, 3.46, s), turn),
    13 * sin(4 * t) * (1 - turn),
    15 - 8 * turn,
  )
  if (s > 2.96) {
    let v = S(2.97, 4.26, s),
      x = -2091 + 1398 * v
    let h = group(p, x, 174, 135, 37 + 19 * bump(3.5, 4.11, s) - 17 * S(4.02, 4.78, s), 0.643)
    insect(
      h,
      t,
      true,
      8 + 55 * bump(3.54, 4, s) + 45 * S(4.13, 6.51, s) + 14 * bump(6.57, 7.22, s),
      -8,
      14,
      0.94,
    )
    rod(p, [x, 174, 116], [x - 527, 776, 94], 15, C.ink)
    rod(p, [x, 174, 133], [x - 520, 776, 112], 5, C.gold)
    for (let i = 0; i < 26; i++) {
      let f = i / 26
      let j = group(p, x - 520 * f, 174 + 602 * f, 132 - 20 * f)
      bead(j, 0, 0, 0, 10, C.ink)
      bead(j, 0, 0, 8, 7, i % 3 ? C.gold : C.red)
    }
  }
  motes(p, s, 54, 3694, C.gold)
}
function meadow(w, s) {
  let { scene: p, t, b } = w
  let easein = S(0, 4.85, s),
    leave = S(5.97, 8.37, s)
  const camx = -607 + 663 * easein + 321 * leave
  const camz = 1780 - 322 * easein + 317 * leave
  camera(
    w,
    camx,
    -148 + 191 * easein - 84 * leave,
    camz,
    -208 + 205 * easein + 322 * leave,
    32,
    -76,
    1.58 * sin(s * 0.78),
  )
  w.sky = C.paper
  w.lux = 0.48
  w.focus = camz
  w.exposure = 0.96
  landscape(p, 8 + s, true)
  let touch = S(4.71, 4.95, s) * (1 - S(5.94, 6.13, s))
  let bend =
    33 * touch +
    15 * bump(4.74, 5.04, s) -
    29 * bump(5.99, 6.32, s) +
    10 * bump(6.23, 6.61, s) -
    3 * bump(6.55, 6.95, s)
  let x = 179 + 8 * waver(s) + 0.7 * bend,
    y = 75 + bend + 6 * waver(s * 1.36)
  let stem = new T.CubicBezierCurve3(
    new T.Vector3(57, 823, -100),
    new T.Vector3(89, 395, -78),
    new T.Vector3(x + 56, y + 146, 48),
    new T.Vector3(x, y, 32),
  )
  let pts = stem.getPoints(22).map((v) => v.toArray())
  for (let i = 1; i < pts.length; i++) rod(p, pts[i - 1], pts[i], 5, C.ink)
  for (let j = 0; j < 5; j++) {
    let [u, v, z] = pts[5 + j * 3],
      leaf = group(p, u, v, z, j % 2 ? -51 : 48)
    let len = 201 - 17 * j
    bead(leaf, 0, -len * 0.45, 0, 17 + j, C.navy, len / 40, 0.36)
    box(leaf, 0, -len * 0.52, 19, 1.6, len * 0.87, 1, C.teal)
  }
  let flower = group(p, x, y, 32, 6 * sin(s) - 0.21 * bend)
  for (let i = -9; i <= 9; i++) {
    const a = group(flower, 0, 0, -4, i * 12)
    let l = 69 + 14 * sin(i * 1.91),
      q = i >= 0 && i <= 5 ? max(0, s - 6.038 - 0.016 * i) : 0
    rod(a, [0, 0, 1], [0, -l, 6], 1.37, C.ink)
    let u = group(
      a,
      q * (157 + i * 27),
      -l - 185 * q + 29 * waver(q * 2 + 0.41 * i) * q,
      7 + q * (30 + 31 * i),
      q * (79 + 12 * i),
    )
    bead(u, 0, 0, 0, 6, C.ink, 2.17)
    if (q) box(u, 0, 16, 0, 1.6, 33, 1, C.ink)
  }
  bead(flower, 0, 0, 13, 30, C.ink)
  bead(flower, 0, 0, 26, 23, C.red)
  bead(flower, -7, -8, 46, 5.7, C.white)
  let [xx, yy, zz, a, size] = track(s, [
    [0, -1290, -198, -360, 66, 0.77],
    [1.69, -71, -37, 153, 108, 0.64],
    [3.24, 391, -169, 66, 15, 0.48],
    [3.9, 317, -228, -72, -47, 0.44],
    [4.56, 208, -55, -21, -41, 0.38],
    [4.8, 186, 0, 0, -21, 0.36],
    [5.69, 130, 7, 0, -16, 0.36],
    [6.13, 141, -31, 50, 28, 0.35],
    [6.51, 310, -167, 117, 65, 0.32],
    [7.23, 537, -96, -172, 106, 0.247],
    [8, 981, -273, -587, 72, 0.19],
  ])
  let hold = S(4.28, 4.81, s) * (1 - S(5.96, 6.42, s))
  let f = 11 + 58 * S(4.79, 5.16, s) - 54 * S(5.68, 5.99, s)
  let u = mix(xx, x + 7, hold),
    v = mix(yy, y - 75, hold),
    z = mix(zz, 36, hold)
  if (hold > 0.8)
    for (let k of [-1, 1]) {
      let m = [u + 22 * k, v + 38, z + 14]
      rod(p, [u, v, z], m, 1.6, C.ink)
      rod(p, m, [x + 11 * k, y - 13, 41], 1.6, C.ink)
    }
  let h = group(p, u, v, z, a, size)
  insect(
    h,
    t,
    false,
    mix(flap(t, 1.64) * 0.78, f, hold),
    mix(15 * waver(1.5 * t), 4, hold),
    20 + 23 * b[4] * (1 - hold),
  )
  for (let i of [-3, -2, -1, 1, 2, 3]) {
    let a = group(
      p,
      306 * i + 47 * sin(4 * i),
      (abs(i) > 1 ? 416 : 547) + 61 * cos(i * 72),
      411 + 41 * i,
      13 * waver(0.4 * s + i),
      0.8 + 0.046 * i,
    )
    panel(a, 'fern' + (abs(i) % 3), 0, 110, 0, 460, 910)
  }
}
module.exports = { room, meadow }
