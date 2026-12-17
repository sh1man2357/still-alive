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
const { compose, slug } = require('./fonts.cjs')
// Each section of the street has a different number of stories. Use the
// same pitch on all the rotating drive shafts so one shaft feeds the next.
function block(p, j, i, side, t, rnd) {
  const x = side * (944 + i * 642 + rnd() * 250),
    z = 5156 - j * 604
  const h = 486 + 1898 * rnd(),
    top = 1455 - h
  const a = group(p, x, top, z)
  const dark = j % 3 ? 0x162936 : 0x123347
  box(a, 0, h * 0.5, 0, 452, h, 466, dark)
  box(a, 0, 0, 0, 502, 66, 487, C.steel)
  const stripe = j % 4 ? C.gold : C.cyan
  for (let k of [-1, 1]) {
    box(a, k * 180, h / 2, 236, 19, h, 28, C.brass)
    box(a, -side * 241, h / 2, k * 180, 47, h, 49, C.ink)
    box(a, -side * 268, h / 2, k * 180, 8, h, 8, k > 0 ? stripe : C.teal, 0, 0.86)
  }
  for (let k = 0; k < 5; k++) {
    let y = 65 + 151 * k
    if (y > h) break
    box(a, -side * 235, y, 0, 21, 13, 381, k % 3 ? C.steel : stripe, 0, 0.81)
    box(a, 0, y, 245, 429, 37, 25, C.deep)
    for (let q = -2; q <= 2; q++)
      if (rnd() < 0.72) box(a, 60 * q, y, 261, 46, 19, 4, q == -2 ? C.fire : stripe, 0, 0.99)
  }
  let cap = group(a, 0, -48, 0)
  cap.rotation.x = PI * 0.5
  disc(cap, 0, 0, 64, 159, 172, C.ink)
  cogs(cap, 0, 0, 151, 197, 41, 41 * t * (j % 2 ? 1 : -1), 0x995024, 0.38, 0.32)
  disc(cap, 0, 0, 204, 48, 130, C.gold)
  if (i > 0) return
  for (let k of [-1, 1]) {
    rod(a, [k * 111, -225, -71], [k * 111, -693, -71], 12, C.steel)
    bead(a, k * 111, -698, -71, 16, C.red)
  }
  let axle = group(a, -side * 305, 422, 0)
  axle.rotation.y = -side * PI * 0.5
  wheel(axle, 0, 0, 5, 261, (j % 2 ? 73 : -73) * t, 0xa66325, 33)
  wheel(axle, 0, -335, 46, 104, (j % 2 ? -176 : 176) * t, C.teal, 13)
  for (let i = 0; i < 5; i++) box(axle, 0, 780 + 88 * i, -126, 512, 33, 86, C.steel)
}
function avenues(w, g, eye, t, mode = 0) {
  const r = rand(440 + mode)
  for (let side of [-1, 1]) {
    for (let j = 0; j < 18; j++) {
      for (let i = 0; i < 2; i++) block(g, j, i, side, t, r)
    }
    for (let k = 0; k < 3; k++) {
      let x = side * (793 + 125 * k),
        y = 840 + 36 * k
      rod(g, [x, y, -6924], [x, y, 6242], 55, C.steel)
      rod(g, [x, y - 50, -6924], [x, y - 50, 6242], 13, k == 1 ? C.red : C.gold)
    }
  }
  let rng = rand(13)
  for (let i = 0; i < 141; i++) {
    let x = 380 + 2897 * rng()
    let y = -3300 + 6130 * rng()
    let z = -5656 - rng() * 3702
    let a = group(g, x * (i % 2 ? 1 : -1), y, z)
    let len = 472 + rng() * 1241
    box(a, 0, 0, 0, 97 + 282 * rng(), len, 423, C.dim)
    box(a, 0, 0, 222, 8, len - 25, 10, i % 2 ? C.brass : C.teal, 0, 0.9)
    box(a, 0, 0, 249, 113, 8, 9, C.sun, 0, 0.92)
  }
  for (let i = 0; i < 16; i++) {
    let a = group(g, 0, 1203, 5270 - i * 654)
    let roll = group(a, 0, 0, 0, -13)
    roll.rotation.x = PI / 2
    wheel(roll, 0, 0, 0, 545, i % 2 ? 91 * t : -91 * t, 0x8d5826, 54)
    box(a, 0, 98, 0, 2212, 187, 688, C.navy)
    for (let h of [-1, 1]) {
      box(a, h * 418, -158, 0, 47, 128, 728, C.gold)
      box(a, h * 433, -229, 0, 9, 14, 733, C.sun, 0, 0.92)
    }
  }
}
function crown(machine, t, r = 1331) {
  for (let j = 0; j < 3; j++) {
    let y = j % 2 ? 1 : -1
    let d = group(machine, 0, 0, -j * 151, t * y * (7 + j * 5))
    let R = r + 89 * j
    cogs(d, 0, 0, -69, R, 88 + j * 8, 0, j % 2 ? C.steel : C.brass, 0.895, 0.116)
    band(d, 0, 0, 0, 0.96 * R, 17, 5, C.ink)
    band(d, 0, 0, 5, 0.909 * R, 6, 9, j % 2 ? C.mint : C.sun, 0, 120, 0.98)
    if (j === 2) continue
    ticks(d, 0.935 * R, 9, 188, 21, 4, C.gold)
    for (let i = 0; i < 16; i++) {
      let f = group(d, 0, 0, 0, i * 22.5)
      if (i % 4 == 0) wheel(f, 0, R, 55, 153, y * 74 * t, C.brass, 24)
      else stud(f, 0, R * 0.969, 21, 18, i % 2 ? C.gold : C.teal)
      box(f, 0, R * 1.31, -98, 55, R * 0.68, 94, C.ink)
      box(f, 0, R * 1.31, -42, 9, R * 0.68, 10, C.teal, 0, 0.86)
    }
  }
}
function press(p, t) {
  const [span, letters] = compose('first')
  let hit = 5.99,
    force = bump(hit - 0.14, hit + 0.11, t)
  const reveal = S(4.51, 5.56, t)
  let a = group(p, 0, 32, 0, -4 * S(4.75, 6.06, t), 1)
  a.rotation.x = -1.12 * (1 - S(4.76, 5.94, t)) - 0.079 * bump(6, 6.36, t)
  box(a, 0, 0, -156, 1440, 422, 281, C.navy)
  box(a, 0, 0, -22, 1449, 402, 53, C.brass)
  box(a, 0, 0, 1, 1417, 379, 34, C.black)
  box(a, 0, 0, 15, 1372, 323, 19, C.ruby)
  for (let i of [-1, 1]) {
    box(a, 0, i * 144, 36, 1339, 5, 21, C.gold)
    box(a, 0, i * 134, 34, 1339, 2, 7, C.gold)
    box(a, i * 668, 0, 37, 7, 284, 18, C.gold)
    box(a, i * 691, 0, 32, 11, 344, 22, C.ink)
    for (let j = -3; j <= 3; j++) stud(a, j * 207, i * 181, 12, 9, C.gold)
    let end = group(a, i * 773, 0, -108)
    end.rotation.y = PI * 0.5
    for (let k = 0; k < 4; k++) {
      cogs(end, 0, 0, (k * 42 - 40) * i, 237 - k * 11, 35, 111 * t, C.brass, 0.5, 0.12)
      disc(end, 0, 0, (k * 42 - 18) * i, 155, 49, C.ink)
    }
    box(a, 1155 * i, 0, -86, 648, 100, 149, C.steel)
    for (let j = -3; j <= 3; j++) {
      let arm = group(p, j * 201, 0, -156)
      let lift = 307 + 86 * cos(t * 6.28 + j * 2.7) + 118 * (1 - reveal) - 123 * force
      let v = group(arm, 0, lift * i, 0)
      box(v, 0, 481 * i, 0, 127, 1096, 133, C.dim)
      box(v, 0, 556 * i, 78, 37, 991, 35, C.brass)
      box(v, 0, 446 * i, 99, 6, 631, 3, C.sun, 0, 0.9)
      disc(v, 0, 0, 31, 96, 147, C.ink)
      wheel(v, 0, 0, 112, 71, i * (285 * t + j * 5), C.brass, 19)
      for (let h of [-1, 1]) rod(v, [60 * h, 0, 2], [60 * h, -325 * i, 3], 16, C.brass)
    }
  }
  if (t < 4.23) return
  let id = 0
  for (let [ch, x, len] of letters) {
    if (ch === ' ') continue
    const k = id++
    const ready = 1 - S(4.49 + 0.068 * k, 5.39 + 0.04 * k, t)
    const y = k % 2 ? 1 : -1
    const plate = group(
      a,
      x - 0.5 * span + len * 0.5,
      y * ready * (578 + 322 * sin(k * 1.7)),
      29 + ready * 402 + 90 * bump(5.76, 6.01, t) - 12 * force,
      13 * y * ready,
    )
    plate.rotation.x = ready * 1.52 * y
    plate.rotation.y = -0.58 * ready
    box(plate, 0, 0, -3, len + 34, 202, 17, 0xb82e20)
    slug(plate, ch, -len * 0.5, -50, 8, C.gold, 2.1, 25, 0.13)
    slug(plate, ch, -len * 0.5, -50, 33, C.white, 0.38, 2, 0.89)
  }
}
function printworks(w, s) {
  const { t, scene: p, b } = w
  w.sky = 0x092135
  w.air = 6891
  w.heat = -1
  w.lux = S(0.31, 1.72, t)
  w.exposure = 1.04 + 0.06 * bump(5.91, 6.26, t)
  if (t < 0.49) return
  const dive = S(1.28, 4.91, t)
  let [x, y, z, tx, ty, tz, roll, lens] = track(t, [
    [0.42, 0, 0, 6840, 0, 0, 4690, 0, 1380],
    [1.68, -30, -95, 6293, 0, 0, 3812, 4, 1390],
    [2.54, -103, -683, 5330, 125, 166, 2431, -18, 1010],
    [3.38, 396, -2444, 3822, 0, 255, 2317, -54, 982],
    [4.09, -218, -1184, 2641, 383, 79, -10, 6, 1257],
    [4.93, -459, 179, 2031, 4, -135, 0, 13, 1467],
    [5.55, 301, 91, 1776, 0, -64, 0, -7, 1530],
    [5.96, 0, 0, 1436, 0, -48, 0, 0, 1554],
    [6.1, 0, 0, 1524, 0, -62, 0, 0, 1536],
    [6.45, -86, 11, 1514, 0, -62, 0, -1, 1539],
    [7.12, 113, -39, 1572, 17, -61, 0, -1, 1582],
    [7.41, 201, 13, 1355, 180, -8, 0, -3, 1421],
    [7.99, 649, 31, 219, 642, 33, 68, -4, 1081],
  ])
  camera(w, x, y, z, tx, ty, tz, roll, lens)
  w.focus = mix(2090, z, S(3.42, 5.5, t))
  avenues(w, p, z, t)
  let ceiling = group(p, -84, -726, 5500)
  if (t < 3.22) crown(ceiling, t, 1231)
  let base = group(p, 0, 0, -819, -8)
  crown(base, t, 1645)
  for (let side of [-1, 1]) {
    let q = group(p, side * 1047, 0, -321)
    wheel(q, 0, 0, 0, 635, side * t * 27, C.brass, 82)
    for (let k of [-1, 1]) {
      wheel(q, 131 * side, k * 876, 187, 311, -side * t * 51, C.teal, 40)
      rod(q, [0, 0, 0], [0, k * 1129, 230], 61, C.steel)
    }
  }
  let end = group(p, 0, 0, -4300)
  panel(end, 'kiln', 0, 0, 0, 5888, 5888)
  motes(group(p, 0, 0, z - 1656), s, 338, 3970, C.sun)
  press(p, t)
}
module.exports = { printworks, crown, avenues }
