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

// The visible points have a single identity from the last embers to the wing edge.
let curve = new T.CurvePath()
let tip = new T.Vector2(0, -29)
for (let [a, b, c, d, x, y] of [
  [159, -264, 462, -300, 602, -255],
  [531, -92, 522, 16, 296, 41],
  [465, 84, 159, 219, 145, 398],
  [71, 193, 50, 29, 0, 8],
]) {
  const v = new T.Vector2(x, y)
  curve.add(new T.CubicBezierCurve(tip, new T.Vector2(a, b), new T.Vector2(c, d), v))
  tip = v
}
let wing = curve.getSpacedPoints(54)
let plan = wing
  .slice(1)
  .reverse()
  .map((p) => [-p.x, p.y])
  .concat(wing.map((p) => [p.x, p.y]))
function plot(w, s) {
  let { scene: g, t, b } = w
  const clear = S(1.04, 2.52, s),
    free = 1 - clear
  w.sky = C.deep
  w.air = 4500
  camera(
    w,
    593 * free - 127 * clear,
    -419 * free + 54 * clear,
    1686 + 47 * sin(s * 1.91),
    0,
    -61,
    0,
    -7 * sin(2.4 * s) * free + 4 * clear,
  )
  let r = rand(844)
  for (let j = -8; j <= 8; j++) {
    let col = j === 0 ? C.teal : 0x144253
    box(g, 0, j * 170, -463, 3650, 1.59, 2, col)
    box(g, j * 212, 0, -462, 1.59, 2570, 2, col)
    for (let h = -5; h <= 5; h++) box(g, j * 212, h * 170, -461, 18, 2, 2, C.teal)
  }
  let body = group(g, 0, 0, 0)
  for (let i = 0; i < 8; i++) {
    let a = i / 7,
      line = i === 0 ? C.sun : i === 4 ? C.gold : i % 2 ? C.teal : C.cyan
    let last
    let up = S(0.38 + 0.087 * i, 2.56 + 0.011 * i, s)
    const phase = tau * a
    for (let j = 0; j < plan.length; j++) {
      const [xx, yy] = plan[j],
        sign = Math.sign(xx)
      const x = (j - 54) * 23,
        ind = j / 108
      const y = 198 * sin(x / 248 - 4.2 * t) + 83 * sin(x / 133 + 2 * t) + 27 * sin(2.7 * t + x / 52)
      let local = S(1.08 + 0.072 * i, 2.31 + 0.032 * i, s)
      let shift = (j / 108) * tau * 2 + 0.6 * s + phase
      let u = mix(x, xx * (1 - 0.4 * a), local)
      let v = mix(y + sin(shift) * 154 * a, yy * (1 - 0.75 * a) + 26 * a * sin(shift * 2), local)
      let z = mix(
        603 * cos(shift) * a + 254 * sin(x / 170 + s),
        -115 * a + 41 * sin(6 * ind) * sign,
        local,
      )
      let pt = [u, v, z]
      if (last && ind < up + 0.01 && (i === 0 || s > 0.4)) {
        rod(body, last, pt, i === 0 ? 3.94 : 2.11, line, 5)
        if (j % 7 === 0 && i !== 0) bead(body, u, v, z, 3.9, C.gold)
      }
      last = pt
      if (i === 0 && j % 2 === 0) {
        let settle = S(-0.44 + ind * 1.88, 0.32 + ind * 1.99, s)
        let h = group(
          body,
          mix(u + (r() - 0.5) * 1206, u, settle),
          mix(812 - 1610 * r(), v, settle),
          mix((r() - 0.41) * 2170, z, settle),
        )
        let size = mix(9 + 7 * b[0], 8, settle)
        bead(h, 0, 0, 0, size, tint(C.red, C.sun, settle))
        if (j % 6 === 0) {
          band(h, 0, 0, 0, 21, 2.5, 6, C.sun, 0, 21)
          box(h, 0, 50, -9, 2.2, 89, 1, C.teal)
        }
      }
    }
  }
  for (let k of [-1, 1]) {
    for (let [i, x, y] of [
      [0, 308, -101],
      [1, 179, 117],
    ]) {
      let f = ease(1.71 + i * 0.12, 2.76, s)
      if (f > 0.002) {
        let h = group(body, k * (x + 781 * (1 - f)), y + (1 - f) * (i ? 427 : -391), 6 + 610 * (1 - f))
        h.rotation.y = k * (1 - f) * 3.2
        wheel(h, 0, 0, 0, (i ? 54 : 70) * f, t * (i ? -91 : 65), C.gold)
      }
    }
  }
  let f = ease(2, 2.78, s)
  if (f > 0.005) iris(body, 0, 0, 57 + 720 * (1 - f), 91 * f, t, sin(t * 4), 0)
  motes(g, t, 132, 3041, C.cyan)
}
function assemble(w, s) {
  const { scene: p, t, b } = w,
    arrive = ease(0.05, 2.7, s),
    spread = 1 - arrive,
    release = S(2.53, 4.4, s),
    mid = S(4.23, 5.73, s)
  let orbit = sin((PI * s) / 6)
  let offset = 365 * (1 - mid),
    rot = -11 + 13 * sin(s * 1.47)
  camera(
    w,
    -647 * sin(s * 1.3) + 782 * mid,
    -442 * orbit,
    1811 + 128 * orbit - 256 * mid,
    -offset,
    31,
    -48,
    9 * sin(s * 1.08),
    1530,
  )
  w.sky = C.deep
  w.air = 5440
  let axis = group(p, 0, 0, -450)
  panel(axis, 'rule1', 0, 0, -211, 2197, 2197, 0x9cdde9, t * 17)
  cogs(axis, 0, 0, -55, 877, 85, -32 * t, C.blue, 0.87, 0.11)
  cogs(axis, 0, 0, -99, 1006, 85, 16 * t, C.brass, 0.94, 0.06)
  for (let j = 0; j < 3; j++) {
    let a = group(axis, 0, 0, 98, 40 * j + s * 12)
    a.rotation.x = (33 * sin(s * 1.67 + j * 0.8) + 21 * j) * rad * (1 - S(3.85, 5.45, s))
    a.rotation.y = 52 * cos(s * 1.58 + j) * rad
    let r = 601 + 93 * j + 578 * release
    band(a, 0, 0, 0, r, 8, 12, [C.teal, C.gold, C.cyan][j])
    band(a, 0, 0, 0, r + 27, 2, 4, C.teal)
    for (let k = 0; k < 8; k++) {
      const v = (k * tau) / 8
      bead(a, r * cos(v), r * sin(v), 0, k % 2 ? 12 : 17, k % 2 ? C.teal : C.gold)
    }
  }
  for (let j = 0; j < 12; j++) {
    let a = group(p, 0, 0, -34, 30 * j + 32 * s)
    let r = 342 + 689 * (1 - bump(-0.35 + (j % 2) * 0.3, 4.54, s))
    box(a, 0, -r - 450, -114, 13, 931, 32, C.steel)
    stud(a, 0, -r, -104, 24, C.gold)
    box(a, 0, -r - 375, -92, 4, 709, 9, C.sun)
  }
  let h = group(p, 0, -57, 0, rot, 1.15 - 0.08 * mid + 0.053 * b[0])
  const flap1 = 7 + release * flap(t) * 0.77
  const flex = flap1 * rad
  for (let k of [-1, 1]) {
    let side = group(h, 0, 0, 0)
    side.scale.x = k
    let wing = group(side, 451 * spread, -64 * spread, 218 * spread, -35 * spread)
    wing.rotation.y = -flex + sin(s * 4) * 0.07 + spread * PI
    panel(wing, 'filigree', 236, 55, 0, 520, 707, C.zero, 0, 0.46)
    for (let [j, x, y] of [
      [0, 235, -89],
      [1, 148, 99],
    ]) {
      let gap = 1 - ease(0.83 + 0.27 * j, 3.19 + 0.18 * j, s)
      let a = group(wing, x + 44 * gap, y + (j ? 421 : -469) * gap, 7 + 517 * gap)
      a.rotation.x = gap * PI * 2.1
      wheel(a, 0, 0, 0, j ? 53 : 67, t * (j ? -93 : 79), C.gold, 24)
      if (gap > 0.02)
        rod(wing, [x, y, 0], [x + 44 * gap, y + (j ? 421 : -469) * gap, 510 * gap], 1.6, C.cyan)
    }
    rod(side, [0, -73, 0], [61, -184, 0], 4, C.gold)
    bead(side, 61, -184, 0, 11, C.red)
    stud(side, 29, 0, 14, 25, C.brass)
  }
  let join = 1 - S(1.2, 3.14, s)
  rod(h, [0, -225 - 392 * join, -4], [0, 224, -4], 7, C.gold)
  bead(h, 0, -137 - 400 * join, 0, 41, C.red)
  bead(h, -13, -149 - 400 * join, 34, 7, C.white)
  for (let i = 0; i < 9; i++)
    box(h, 0, 42 + i * 14 + join * (25 + i * 51), 13, 36 - 3 * i, 8, 17, i % 2 ? C.gold : C.brass)
  iris(h, 0, 0, 32 + 258 * join, 71, t, -0.4 + 1.2 * mid, -0.45)
  motes(p, s, 170, 3200, C.cyan)
}
module.exports = { plot, assemble }
