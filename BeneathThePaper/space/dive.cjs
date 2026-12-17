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
const { crown } = require('./city.cjs')
// Each tooth of the wheel has a different inspection lamp and mortise.
function drive(g, x, y, z, r, theta, n, metal, heavy = true) {
  let axle = group(g, x, y, z, theta, r / 1000)
  cogs(axle, 0, 0, 0, 1000, n, 0, metal, 0.78, 0.33)
  for (let [rad, width, depth, ink] of [
    [942, 17, 171, C.ink],
    [901, 35, 170, C.steel],
    [811, 9, 167, C.gold],
    [650, 37, 83, C.brass],
    [313, 51, 107, metal],
  ])
    band(axle, 0, 0, depth, rad, width, 26, ink)
  if (heavy) ticks(axle, 887, 186, 120, 43, 6, C.gold)
  for (let j = 0; j < 12; j++) {
    let a = group(axle, 0, 0, 0, j * 30)
    box(a, 0, 526, -16, 74, 578, 145, metal)
    box(a, 0, 554, 76, 12, 438, 21, j % 2 ? C.gold : C.teal, 0, 0.9)
    stud(a, 0, 914, 190, 26, j % 2 ? C.brass : C.white)
    if (j % 3 == 0) wheel(a, 0, 561, 89, 163, -theta * 4, C.brass, 18)
  }
  disc(axle, 0, 0, 0, 288, 653, C.dim)
  disc(axle, 0, 0, 317, 222, 156, C.brass)
  stud(axle, 0, 0, 422, 174, C.steel)
  if (heavy)
    for (let i = 0; i < n; i++) {
      let m = group(axle, 0, 0, 0, (360 * (i + 0.42)) / n)
      box(m, 983, 0, 0, 36, 14, 337, C.gold, 0, 0.72)
      box(m, 965, 0, 173, 31, 23, 14, C.ink)
      box(m, 964, 0, 184, 19, 9, 6, i % 4 ? C.sun : C.cyan, 0, 1)
    }
  return axle
}
function pursuit(w, s) {
  const { t, b, scene: p } = w
  let fly = S(1.72, 6.51, s),
    ride = 1 - S(1.27, 2.76, s)
  let theta = -0.42 + 3.84 * S(0.2, 2.89, s)
  let z = 1337 + 667 * (1 - S(0, 1.88, s)) - 12230 * fly
  let X = 1110 * cos(theta) * ride + 394 * sin(3.01 * s) * bump(2, 5.72, s)
  let Y = 1110 * sin(theta) * ride + 223 * cos(3.71 * s) * bump(2, 5.5, s)
  let aim = 1140 * ride,
    dx = aim * cos(theta),
    dy = aim * sin(theta)
  let roll = (theta / rad) * 0.79 - 36 * S(1.62, 3.23, s) + 242 * S(3.14, 5.99, s) + 28 * S(5.74, 6.91, s)
  let focal = 1185 - 303 * bump(1.38, 3.21, s) - 217 * bump(3.26, 5.62, s) + 316 * S(5, 6.67, s)
  camera(w, X, Y, z, dx, dy, z - 1460, roll, focal)
  w.sky = 0x071926
  w.air = 6822
  w.heat = -1
  w.focus = 1250 - 479 * ride
  w.lux = 0.96 - 0.55 * S(5.26, 6.73, s)
  w.exposure = 1.16 - 0.13 * S(5.18, 6.55, s)
  // The first wheel carries us with the stamp, then rolls aside.
  if (z > -711) {
    const escape = S(1.16, 2.61, s),
      cx = 1932 * escape
    drive(p, cx, 0, 0, 1091, theta / rad - 3, 45, C.brass)
    drive(p, -2376 + 116 * escape, 0, -9, 1361, ((-theta / rad) * 45) / 56 + 2.8, 56, C.steel)
    drive(p, 384, -2010, -35, 827, ((-theta / rad) * 45) / 34, 34, C.teal, false)
  }
  for (let j = 0; j < 4; j++) {
    let at = -1124 - 2075 * j
    if (at > z + 955 || at < z - 7219) continue
    let shelf = group(p, 0, 0, at, j * 63 + s * (j % 2 ? 21 : -17))
    shelf.rotation.y = 0.24 * sin(t + j)
    for (let k of [-1, 1]) {
      let y = (0.5 + 0.5 * cos(s * 4 + 0.7 * j)) * 260
      let r = 1636 - y
      let centre = 2020 + 678 * (1 - S(195, 2074, z - at))
      let q = group(shelf, k * centre, 0, 0)
      q.rotation.z = rad * (j * 7 + 12 * sin(t * 2.3))
      if (j % 2 == 0)
        drive(q, 0, 0, 0, r + 46, k * (s * 49 + j * 6), 59, k === 1 ? C.brass : C.steel, false)
      else {
        q.rotation.x = 0.5 * sin(s * 2 + j)
        cogs(q, 0, 0, 0, r, 51, k * 41 * s, C.teal, 0.71, 0.26)
        band(q, 0, 0, 234, r * 0.826, 36, 49, C.gold)
        ticks(q, 0.91 * r, 225, 85, 63, 11, C.cyan, s * 41 * k)
        for (let i = 0; i < 7; i++) box(q, k * 130, 477 * i - 1430, 42, r * 1.25, 34, 196, C.ink)
      }
    }
    let cage = group(shelf, 0, 0, -639, -79 * s)
    cogs(cage, 0, 0, 0, 2588, 136, 0, C.ink, 0.623, 0.103)
    band(cage, 0, 0, 97, 1682, 38, 94, C.brass)
    for (let i = 0; i < 16; i++) {
      const a = group(cage, 0, 0, 0, i * 22.5)
      box(a, 0, 1501, 125, 57, 671, 86, C.steel)
      box(a, 0, 1491, 177, 13, 653, 21, i % 3 ? C.sun : C.cyan, 0, 0.98)
      stud(a, 0, 1211, 191, 43, C.brass)
    }
  }
  // Counter-rotating galleries form the lens of the eye.
  const end = S(4.82, 6.57, s)
  let rear = group(p, 0, 0, -12645, -28 * t)
  disc(rear, 0, 0, 0, 6100, 223, C.ruby)
  for (let j = 0; j < 6; j++) band(rear, 0, 0, 167, 1211 + 235 * j, 92, 55, j % 2 ? C.gold : C.ink)
  panel(rear, 'caliper', 0, 0, 212, 2824, 2824)
  panel(rear, 'eye', 0, 0, 285, 1342 + 550 * end, 1342 + 550 * end, C.zero, 61 * t)
  for (let j = 0; j < 4; j++) {
    let a = group(p, 0, 0, -8535 - 816 * j, 53 * j + 23 * s)
    if (a.position.z > z + 560) continue
    a.rotation.x = (1 - end) * 0.58 * sin(s + j)
    a.rotation.y = (1 - end) * 0.42 * cos(s * 1.22 + j)
    const r = 1780 - j * 157
    cogs(a, 0, 0, 0, r + 341, 123, -79 * t, j % 2 ? C.teal : C.brass, 0.69, 0.11)
    ticks(a, r + 108, 147, 144, 78, 11, C.gold)
    band(a, 0, 0, 88, r, 45, 156, C.ink)
    band(a, 0, 0, 194, r - 91, 14, 21, j % 2 ? C.red : C.cyan, 0, 114, 0.97)
  }
  // The living wings stay large enough to follow through the rotating chase.
  const r = 1 - S(5.36, 6.37, s)
  if (r > 0) {
    let a = group(p)
    a.position.copy(w.cam.position)
    a.quaternion.copy(w.cam.quaternion)
    const [xx, yy, zz, spin] = track(s, [
      [0, -647, -124, 1461, 41],
      [1.3, -233, 65, 1270, 62],
      [1.83, 38, -94, 918, 119],
      [2.36, 366, -74, 1316, 152],
      [3.21, -101, 185, 1530, 248],
      [4.16, -273, -101, 1068, 378],
      [4.99, 255, 64, 1334, 471],
      [5.58, 146, -149, 965, 585],
      [6.18, 0, 0, 1878, 747],
      [6.54, 0, 0, 2103, 892],
    ])
    let carrier = group(
      a,
      xx,
      yy,
      -zz * (1 - 0.34 * ride),
      spin,
      (0.59 + 0.095 * sin(s * 4)) * r * (1 - 0.26 * ride),
    )
    const lift = flap(t, 1.96) * 0.77
    let arc = group(carrier, 0, 0, -72, 0, 1.03)
    // Filigree carrier casts a narrow shadow and opens away from the wings.
    if (ride > 0.001) {
      let deck = group(arc, 0, 0, -110, 0, ride)
      disc(deck, 0, 0, 0, 508, 19, C.black)
      band(deck, 0, 0, 16, 491, 9, 6, C.gold)
      ticks(deck, 469, 16, 60, 33, 4, C.teal)
    }
    insect(carrier, t, false, lift, 17 * cos(s * 6.02), 21)
  }
  motes(group(p, 0, 0, z - 1353), s, 271, 4074, C.gold)
}
module.exports = { pursuit }
