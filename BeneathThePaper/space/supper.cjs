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

const chocolate = 0x56202a
function stand(p, y, r, h, col, n = 88, holes = false) {
  let a = group(p, 0, y, 0)
  a.rotation.x = PI / 2
  if (holes) cogs(a, 0, 0, 0, r, n, 0, col, 0, h / r)
  else disc(a, 0, 0, 0, r, h, col, n, 0.25)
  return a
}
function cake(w, s) {
  let { scene: p, t, b } = w
  const focus = S(4.02, 6.21, s),
    inset = S(0.12, 1.58, s)
  const rise = -0.64 + 0.17 * s,
    depth = 1740 - 493 * focus
  const dx = 339 * inset - 58 * focus
  camera(
    w,
    430 * sin(rise) + 130,
    -746 + 302 * inset - 112 * focus,
    depth,
    -dx,
    -27 - 52 * S(1.84, 3.05, s) - 214 * focus,
    0,
    3 - 3 * inset,
    1554,
  )
  w.sky = C.paper
  w.lux = 0.6
  w.focus = depth
  w.exposure = 0.965
  const dial = group(p, 0, 0, -673, 0.0)
  disc(dial, 0, 0, 0, 810, 17, C.red, 123, 1)
  ticks(dial, 1040, 0, 168, 142, 3, C.ruby, t * 3, 7, 1.43)
  band(dial, 0, 0, 8, 846, 6, 16, C.red)
  let g = group(p, 0, 54, 0)
  g.rotation.y = s * 0.455
  stand(g, 337, 291, 34, C.ink, 78, true)
  stand(g, 328, 247, 28, C.gold)
  stand(g, 309, 224, 27, C.navy)
  stand(g, 226, 56, 204, C.black)
  for (let i = 0; i < 4; i++) stand(g, 261 - i * 23, 64 + i * 3, 6, C.gold)
  for (let j = 0; j < 5; j++) stand(g, 162 - 12 * j, 78 + 10 * j * j, 16, C.ink)
  stand(g, 104, 437, 47, C.navy, 91, true)
  stand(g, 82, 421, 12, C.gold)
  stand(g, 71, 404, 13, C.black)
  for (let j = 0; j < 3; j++) {
    let a = group(
      g,
      0,
      20 -
        j * 108 -
        1010 * (1 - ease(0.37 * j, 0.68 + 0.37 * j, s)) +
        9 * bump(0.53 + 0.37 * j, 0.91 + 0.37 * j, s),
      0,
    )
    stand(a, 0, 352, 87, chocolate, 83, true)
    stand(a, -37, 350, 14, C.rust)
    stand(a, -63, 359, 31, C.white)
    stand(a, -77, 349, 8, C.paper)
    for (let i = 0; i < 38; i++) {
      let f = group(a)
      f.rotation.y = (i * tau) / 38 + j * 0.07
      if (j === 1) stud(f, 0, 0, 352, 15, C.gold)
      else {
        bead(f, 0, -35, 349, 13 + (i % 3), C.white, 1.45 + 0.5 * sin(i * 47), 0.81)
        box(f, 0, 5, 352, 5, 36, 7, C.ruby)
      }
    }
  }
  const upper = group(g, 0, -281 - 950 * (1 - ease(0.9, 1.83, s)), 0)
  stand(upper, -1, 363, 32, C.ink)
  stand(upper, -12, 361, 16, 0x742433)
  for (let i = 0; i < 3; i++) {
    let q = band(upper, 0, -23, 0, 235 - 48 * i, 5, 3, C.ruby)
    q.rotation.x = PI / 2
  }
  // Nineteen cherries, each piped rosette sitting on a tooth of the turntable.
  for (let i = 0; i < 19; i++) {
    let v = (i * tau) / 19,
      rosette = group(upper, 308 * cos(v), -33, 308 * sin(v))
    bead(rosette, 0, 0, 0, 33, C.white, 0.87, 1)
    for (let j = 0; j < 9; j++) {
      let q = (tau * j) / 9
      let pip = bead(rosette, 25 * cos(q), -2, 25 * sin(q), 10, C.white, 1.9, 1.02)
      pip.rotation.y = -q
      pip.rotation.x = 0.29
    }
    bead(rosette, 0, -31, 0, 19, C.red)
    bead(rosette, -7, -38, 13, 3.9, C.white)
    rod(rosette, [-2, -46, 1], [3, -60, 0], 1.4, C.steel)
    rod(rosette, [3, -60, 0], [12, -68, 0], 1.1, C.ink)
    bead(rosette, 12, -68, 0, 2, C.gold)
  }
  let candle = group(upper, 0, -24, 0)
  candle.scale.y = max(0.001, ease(1.51, 2.53, s))
  stand(candle, -87, 19, 173, C.white)
  for (let k = 0; k < 84; k++) {
    let v = k * 0.57,
      a = group(candle, 0, -6 - 1.93 * k, 0)
    a.rotation.y = v
    box(a, 0, 0, 18, 14, 9, 4, C.red, 9)
  }
  rod(candle, [0, -172, 0], [0, -202, 0], 3, C.ink)
  if (s > 2.32) {
    let lick = group(
      p,
      0,
      -454,
      0,
      9 * waver(t * 4) - 32 * bump(3.24, 3.89, s) - 29 * bump(5.21, 5.83, s),
      ease(2.32, 2.61, s),
    )
    let f = solid(
      'wick',
      () =>
        new T.LatheGeometry(
          [
            [0.01, 5],
            [12, 1],
            [21, -11],
            [24, -23],
            [22, -35],
            [13, -48],
            [4, -61],
            [0.01, -87],
          ].map((v) => new T.Vector2(...v)),
          24,
        ),
    )
    object(lick, f, 0, 9, 0, 1.26, 1.07 + b[1] * 0.29, 1, C.gold, 0, '', 0.97)
    bead(lick, 0, -14, 16, 14, C.white, 2.22, 0.83)
    let wave = bump(3.24, 3.98, s) + bump(5.21, 5.91, s)
    for (let i = 0; i < 32; i++) {
      let f = (s * 1.15 + i * 0.6492) % 1
      let x = 23 * sin(i * 7.3 + t) + f * 32 * cos(i + f * 4) - 137 * wave * f
      let q = (2.76 + 2.53 * wave) * sin(f * PI)
      box(
        lick,
        x,
        -28 - 213 * f,
        21 * sin(i),
        q,
        q * 1.66,
        q,
        i % 3 ? C.gold : C.sun,
        i * 98 + t * 20,
        0.95,
      )
    }
  }
  if (s > 2.15) {
    let [x, y, z, a, r] = track(s, [
      [2.15, 1147, -351, 207, -68, 0.24],
      [2.84, 392, -399, 132, -49, 0.36],
      [3.41, 197, -448, 56, -68, 0.32],
      [3.86, 265, -448, 77, -87, 0.32],
      [4.34, 365, -392, -74, -108, 0.31],
      [4.78, 318, -409, 61, -76, 0.35],
      [5.35, 193, -473, 83, -71, 0.326],
      [5.71, 213, -514, 31, -29, 0.34],
      [6.4, 376, -811, 11, 38, 0.29],
      [6.94, 417, -990, 0, 40, 0.16],
    ])
    let pause = bump(3.16, 3.84, s) + bump(5.12, 5.78, s)
    insect(group(p, x, y, z, a, r), t, true, mix(flap(t) * 0.77, 9, pause), 12, 14, -1)
  }
  motes(p, s, 61, 4310, C.brass)
}
function keys(w, s) {
  const { scene: g, b, t } = w
  w.sky = C.black
  w.air = 4100
  w.lux = 0.89
  w.heat = -1
  w.exposure = 1.22
  camera(
    w,
    -514 + 271 * s,
    263 * cos(s * 1.06),
    1841 - 211 * s,
    -323 + 176 * s,
    -54,
    0,
    -14 + 7 * s,
    1550,
  )
  for (let i = -5; i <= 5; i++) wheel(g, i * 448, 49, -204, 235, (i % 2 ? -54 : 54) * s, C.steel, 36)
  for (let k of [-1, 1]) {
    for (let y of [303, 671]) {
      box(g, 0, k * y, 1, 4848, 91, 191, C.ink)
      box(g, 0, k * y, 99, 4848, 14, 5, C.teal)
      box(g, 0, k * (y + 36), 99, 4848, 5, 6, C.gold)
    }
    for (let i = -13; i <= 13; i++) {
      let tt = s - 0.053 * (i + 13),
        up = Math.pow((1 + cos(tt * 4 * PI)) * 0.5, 5) * (95 + 65 * b[0]) + 45 * b[3] + 19
      let a = group(g, 172 * i, k * (389 - up), 129)
      if (k > 0) a.rotation.z = PI
      box(a, 0, -331, 0, 83, 701, 78, C.bone)
      for (let n = 0; n < 9; n++) box(a, 0, -73 - n * 36, 43, 93, 6, 8, C.steel)
      box(a, 0, -1, 0, 134, 74, 104, C.black)
      box(a, 0, 0, 49, 119, 55, 23, up > 104 ? C.red : C.blue)
      stud(a, 0, 0, 62, 18, C.paper)
      box(a, 0, 62, 17, 9, 55, 10, C.ink)
      bead(a, 0, 96, 17, 16, C.red)
    }
  }
  box(g, 0, 0, 0, 3838, 142, 11, C.paper)
  for (let j = -26; j <= 26; j++) {
    let x = 86 * j - ((t * 370) % 86)
    for (let side of [-1, 1]) box(g, x, side * 57, 10, 11, 13, 6, C.ink)
    let a = 33 * sin(s * 7 + j * 0.3),
      c = 33 * sin(s * 7 + (j + 1) * 0.3)
    bar(g, x, a, 13, x + 86, c, 6, 5, C.red)
  }
  let h = group(
    g,
    268 * cos(1.22 * s) - 204 * S(2.93, 4.11, s),
    94 + 31 * sin(s * 4),
    297,
    8 * sin(s * 4),
    0.81,
  )
  for (let side of [-1, 1]) {
    let a = group(h, 0, 0, -50, -side * (52 + 9 * sin(3 * s)))
    box(a, 0, 662, 0, 96, 991, 74, C.navy)
    box(a, 0, 652, 43, 21, 1009, 20, C.gold)
    stud(a, 0, 243, 60, 32, C.red)
  }
  cogs(h, 0, 0, 0, 284, 53, 45 * t, C.teal, 0.71, 0.32)
  ticks(h, 234, 81, 64, 25, 4, C.paper)
  iris(h, 0, 0, 62, 208, t, cos(s * 1.22), b[4], C.teal)
  motes(g, s, 102)
}
module.exports = { cake, keys }
