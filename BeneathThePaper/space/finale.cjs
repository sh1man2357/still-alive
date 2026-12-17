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

function pinned(w, s) {
  const { t, b, scene: p } = w
  const swing = 1 - ease(0, 1.46, s),
    pull = S(2.65, 5.07, s)
  camera(
    w,
    1414 * swing + 109 * sin(s * 1.05),
    -763 * swing - 68 * sin(s * 1.4),
    1448 - 620 * swing - 511 * pull,
    25 * swing,
    0,
    0,
    -7 * swing,
  )
  w.sky = C.ink
  w.lux = 0.52
  w.focus = 1480
  const h = group(p, 0, 0, 0, -161 * swing + 2 * sin(s * 3))
  h.rotation.y = -0.21 * swing
  box(h, 0, 0, -818, 1698, 1018, 1626, C.navy)
  for (let k = 0; k < 7; k++) {
    box(h, 0, 0, -132 - 238 * k, 1717, 1033, 29, k % 2 ? C.brass : C.steel)
  }
  panel(h, 'drawer', 0, 0, 0, 1680, 1000)
  for (let k of [-1, 1]) for (let i of [-1, 1]) stud(h, 778 * k, 425 * i, 7, 16, C.gold)
  panel(h, 'caliper', 0, -10, 4, 882, 882, C.steel)
  for (let i = 0; i < 4; i++) {
    let a = group(h, 0, -1, 0, 38 + 90 * i + 4 * sin(t * 3.4) + (i === 3 ? 16 : 0))
    let l = 774 - 390 * ease(-0.04, 0.42, s) + 119 * S(1.64, 3.72, s)
    box(a, 0, -l - 540, 129, 86, 1073, 52, C.black)
    box(a, 0, -l - 540, 155, 52, 1073, 24, C.steel)
    box(a, 0, -l - 516, 169, 16, 996, 12, C.paper)
    rod(a, [0, -l, 64], [0, -l, 154], 25, C.ink)
    stud(a, 0, -l, 169, 37, C.gold)
    bar(a, 0, -l, 101, 0, 112 - l, 14, 29, C.ink)
    bead(a, 0, 117 - l, 100, 18, C.red)
  }
  panel(h, 'robot', 15, 76, 8, 1118, 901, 0xc8ba9f, 0, -1)
  const b0 =
    7 +
    42 * bump(0.3, 0.9, s) +
    28 * bump(1.8, 2.27, s) +
    24 * bump(2.65, 3.1, s) +
    13 * bump(3.19, 3.55, s) +
    6 * bump(3.61, 3.85, s)
  insect(
    group(h, 0, -17, 43, 2 * bump(2.68, 3.2, s), 1.055 + 0.034 * b[0]),
    t,
    true,
    b0,
    6 * sin(s * 6),
    6,
    1 - S(2.62, 3.72, s),
  )
  const hit = 1 - ease(0.055, 0.34, s)
  const point = needle(
    h,
    494 * hit,
    -34 - 761 * hit,
    72 + 442 * hit,
    31 + 8 * sin(s * 19) * (1 - S(0.3, 0.63, s)),
    309,
  )
  point.rotation.x = -0.21
  for (let j = 0; j < 10; j++) {
    let a = group(h, 0, 0, 29, j * 36 + 11)
    let f = ease(2 + j * 0.192, 2.47 + j * 0.192, s)
    needle(a, 0, -939 + 626 * f, 0, 13 + 2 * sin(s * 4 + j), 596)
  }
  motes(p, t * 0.7, 78, 3441, C.steel)
}
function bank(w, s) {
  let { scene: p, t } = w
  const f = S(0.04, 3.78, s),
    spin = 0.96 * f
  let r = 1990
  camera(w, -591 * f, -705 * f, 846 + 3677 * f, 380 * f, 64 * sin(s * 2), -106, 13 * sin(1.36 * s))
  w.sky = C.deep
  w.air = 6622
  let drum = group(p, 0, 0, -r)
  drum.rotation.y = spin
  for (let j = -5; j <= 5; j++) {
    const q = group(drum, 0, j * 374, 0)
    q.rotation.y = (j % 2 ? 1 : -1) * (0.047 + 0.047 * cos(s * 4 + j * 0.33))
    for (let i = -10; i <= 10; i++) {
      let g = group(q)
      g.rotation.y = (i * tau) / 26
      let beat = S(0.44 + 0.054 * j - 0.12 * i, 1.28 + 0.054 * j - 0.12 * i, s)
      let h = group(g, 0, 0, r + 168 * sin(PI * beat))
      h.rotation.x = PI * beat
      box(h, 0, 0, 0, 458, 351, 57, C.ink)
      if (beat < 0.85) panel(h, 'type', 0, 0, 29, 453, 346)
      if (beat > 0.15) {
        let back = group(h, 0, 0, -29)
        back.rotation.x = PI
        panel(back, 'type', 0, 0, 0, 451, 345, [0xff552c, 0xffc568, 0xff8f47][(60 + j + i) % 3])
        panel(back, 'eye', 0, -10, 6, 188, 188, C.zero, 34 * t)
      }
    }
    if (j % 2 === 0) {
      let a = band(q, 0, 183, 0, r - 99, 401, 21, C.brass, 0, 104)
      a.rotation.x = PI / 2
    }
  }
  // Receding cylinders come into view only as the camera clears the first.
  for (let k of [-1, 1]) {
    let outer = group(p, 3910 * k, 0, -3100)
    outer.rotation.y = -spin * 1.28
    for (let j = -5; j <= 5; j++) {
      for (let i = -9; i <= 9; i++) {
        let a = group(outer, 0, j * 441, 0)
        a.rotation.y = (tau * i) / 20 + j * 0.025
        let face = group(a, 0, 0, 1620)
        box(face, 0, 0, -81, 472, 419, 152, C.ink)
        panel(face, 'type', 0, 0, 0, 465, 389, j % 2 ? 0x6cbfb6 : 0xa5c8bc)
        let lift = S(1.35 + 0.08 * j, 2.04 + 0.08 * j, s)
        if (lift > 0.01) panel(face, 'eye', 0, 0, 6, 202 * lift, 202 * lift, C.zero, 61 * t)
      }
    }
  }
  for (let k of [-1, 1]) {
    box(p, 2200 * k, 0, -2120, 124, 6110, 152, C.ink)
    box(p, 2200 * k, 0, -2025, 14, 6120, 36, C.gold)
    for (let j = -5; j <= 5; j++) stud(p, 2200 * k, 531 * j, -2010, 51, C.steel)
  }
  motes(p, t, 151, 5418, C.gold)
}
function rosette(w, s) {
  s = 0.72 + 1.14 * s
  const { compose, slug } = require('./fonts.cjs')
  w.lux = 0.69
  w.exposure = 1.025
  w.focus = 1310
  let { scene: p, t, b } = w
  w.sky = C.navy
  const open = S(0.03, 1.27, s),
    raise = S(2.3, 4, s)
  camera(
    w,
    -55 * sin(4 * s) * S(0.92, 1.67, s),
    -57 * cos(s * 4) * S(0.93, 1.62, s),
    1790 - 287 * raise + 71 * sin(3 * s) - 598 * (1 - S(0.72, 1.45, s)),
    0,
    0,
    0,
    16 * (1 - open) - 23 * raise,
  )
  const fan = group(p, 0, 0, 0, -17 * s)
  const size = 1.11 + 0.077 * b[0] - 0.035 * sin(3 * s)
  fan.scale.setScalar(size)
  let curtain = group(fan, 0, 0, -626, 22 * s)
  for (let i = 0; i < 46; i++) {
    let h = group(curtain, 0, 0, 0, (360 * i) / 46)
    box(h, 0, -1322, 0, 73, 2441, 90, i % 2 ? C.blue : C.deep)
    box(h, 0, -1469, 49, 3, 2471, 3, C.cyan)
  }
  for (let j = 0; j < 3; j++) {
    let n = [21, 17, 13][j],
      v = group(fan, 0, 0, -309 + j * 152, s * (j === 1 ? -26 : 23))
    let d = S(0.093 * j, 0.89 + 0.19 * j, s)
    const dist = 421 - 98 * j + 48 * sin(s * 5 + j) + 1124 * (1 - d)
    v.rotation.x = (1 - d) * 0.79
    for (let i = 0; i < n; i++) {
      const a = group(v, 0, 0, 0, (i * 360) / n)
      let blade = group(a, 0, -dist, 0, -49 - 16 * cos(s * 3 + j * 0.93))
      blade.rotation.x = 0.21 * sin(((i * tau) / n) * 3 - s * 5) + 0.26 * raise
      blade.rotation.y = 1.22 * (1 - d) + 0.24 * cos(s * 6 + j)
      if (j === 1) panel(blade, 'fore', 211, -77, 0, 439, 329)
      else panel(blade, 'filigree', 228, -19, 0, 474, 393)
      if (j === 0) wheel(blade, 246, -102, 17, 56, 76 * t, C.gold, 17)
      if (j === 2) stud(blade, 193, -46, 18, 14, C.red)
    }
    cogs(v, 0, 0, 82, dist + 31, 81, t * 7, C.black, 0.8, 0.08)
    band(v, 0, 0, 88, dist - 20, 14, 17, j === 1 ? C.red : C.gold)
  }
  let hub = group(fan, 0, 0, 206, s * 48)
  disc(hub, 0, 0, 0, 211, 34, C.ink, 108)
  ticks(hub, 208, 19, 107, 16, 3, C.gold)
  iris(hub, 0, 0, 31, 162, t, 0.2, -0.31)
  motes(p, t, 143, 4000, C.sun)
  // The machine's second superlative comes out of the very same moulds.
  if (t > 158.55 && t < 160.1) {
    let u = S(158.55, 158.94, t),
      kick = bump(158.91, 159.16, t),
      off = S(159.86, 160.1, t)
    let holder = group(p)
    holder.position.copy(w.cam.position)
    holder.quaternion.copy(w.cam.quaternion)
    let a = group(holder, 0, 0, -782, -9 + 5 * S(158, 160, t) - 0.71 * kick, 0.49)
    let plate = group(a, 0, 0, 0, 0, 0.962 + kick * 0.044)
    plate.rotation.x = PI * off * 0.5
    for (let k of [-1, 1]) {
      let strip = group(plate, k * 724 * u, 0, -68, 18 * k * (1 - u), u)
      box(strip, 0, 0, 0, 247, 194, 62, C.ink)
      for (let y of [-1, 1]) box(strip, 0, y * 74, 36, 233, 5, 4, C.gold)
      wheel(strip, k * 47, 0, 56, 74, 61 * t, C.gold, 23)
    }
    box(plate, 0, 0, -28, 1444 * u, 298 * u, 52, C.ink)
    box(plate, 0, 0, 7, 1407 * u, 276 * u, 24, C.brass)
    box(plate, 0, 0, 23, 1380 * u, 254 * u, 18, C.red)
    const [span, letters] = compose('last')
    let type = group(plate, 0, 0, 39, -0.2, 1.337)
    for (let [ch, x, l] of letters) {
      let j = x / span
      let f = 1 - S(158.62 + 0.13 * j, 158.95 + 0.09 * j, t)
      if (f > 0.99) continue
      let a = group(type, x + 0.5 * l - span / 2, -38 * f, 121 * f, 0, 1 - 0.52 * f)
      a.rotation.x = -f * 1.9
      slug(a, ch, -l * 0.5, -50, 0, C.ink, 2.66, 19, 0.09)
      slug(a, ch, -l * 0.5, -50, 21, C.white, 0.55, 3, 0.87)
    }
  }
}

function word(w, s) {
  const { scene: g, t, b } = w
  const shift = S(146.03, 146.68, t),
    flip = S(146.13, 146.52, t),
    pull = S(143.31, 145.75, t)
  w.sky = C.deep
  w.lux = 0.59
  w.focus = 1900
  w.heat = -1
  w.exposure = 0.94
  camera(
    w,
    594 * (1 - pull) + 241 * shift,
    -482 * (1 - pull) + 45 * shift,
    2254 - 583 * pull + 770 * shift,
    675 * shift,
    -64 + 112 * shift,
    31,
    7 - 9 * pull + 2 * shift,
    1540,
  )
  for (let k of [-1, 1]) {
    for (let j = 0; j < 2; j++) {
      let h = group(g, k * (858 + 614 * j), 0, -218 + 56 * j)
      h.rotation.y = rad * (k * 24 + 13 * j)
      wheel(h, 0, 0, 0, 367, t * 52 * k, C.brass, 37)
      wheel(h, 0, 0, 75, 251, -t * 78 * k, C.blue, 27)
    }
    for (let j = -4; j <= 4; j++) {
      let force = (0.5 + 0.5 * cos(4 * PI * t - PI * j)) ** 4
      let a = group(g, j * 236, k * (711 + 63 * force), -130)
      box(a, 0, 0, 0, 96, 801, 88, C.navy)
      box(a, 0, 0, 55, 17, 781, 42, C.teal)
      for (let i = 0; i < 6; i++) box(a, 0, -k * (66 + i * 49), 67, 114, 11, 28, C.steel)
      stud(a, 0, -k * 342, 87, 59, C.gold)
    }
  }
  let h = group(g, 0, -34 * shift, 0, 0, 1.03)
  for (let k of [-1, 1]) {
    box(h, 0, k * 245, 136, 1270, 91, 121, C.black)
    box(h, 0, k * 275, 212, 1250, 6, 7, C.gold)
    box(h, 0, k * 265, 208, 1246, 2, 8, C.paper)
    for (let i = -4; i <= 4; i++)
      bead(h, i * 95, k * 232, 207, 10, (Math.floor(t * 8) + i) % 4 ? C.steel : C.red)
    box(h, k * 581, 0, 42, 133, 553, 338, C.ink)
    box(h, k * 617, 0, 214, 5, 557, 8, C.gold)
    box(h, k * 513, 0, 0, 12, 549, 439, C.steel)
    stud(h, k * 563, 0, 218, 42, C.gold)
    for (let y of [-231, 231]) stud(h, k * 577, y, 216, 22, C.fire)
    let ratchet = group(h, 685 * k, 0, 0)
    ratchet.rotation.y = PI / 2
    wheel(ratchet, 0, 0, 0, 218, 90 * flip, C.brass, 24)
    rod(h, [667 * k, 0, 0], [1451 * k, 0, 0], 41, C.gold)
  }
  const drum = group(h)
  drum.rotation.x = ((flip + 0.027 * bump(146.38, 146.63, t) - 0.007 * bump(146.62, 146.79, t)) * PI) / 2
  box(drum, 0, 0, 0, 1025, 386, 386, C.black)
  panel(drum, 'For', 0, 0, 194, 1024, 380)
  let lower = panel(drum, 'On', 0, 194, 0, 1024, 380)
  lower.rotation.x = -PI / 2
  motes(g, s, 75, 3200, C.sun)
}
module.exports = { pinned, bank, rosette, word }
