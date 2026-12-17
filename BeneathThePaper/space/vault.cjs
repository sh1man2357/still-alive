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

function cabinet(w, s) {
  let { t, scene: p, b } = w
  w.sky = C.deep
  w.air = 13100
  w.lux = 0.47
  w.focus = 0
  w.heat = 0
  const drag = S(24.08, 26.72, t) * (1 - S(27.65, 29.58, t)),
    z = S(23.73, 28.55, t)
  const pull = drag * 1510 + 150 * z,
    end = S(28.58, 29.98, t)
  const cx = 2480 * drag - 610 * S(27.21, 29.8, t)
  camera(
    w,
    cx,
    -1890 * drag + 448 * end,
    1520 + 3910 * z - 580 * end,
    -120 * drag,
    394 * drag - 107 * end,
    pull,
    7.6 * drag - 3 * end,
    1650,
  )
  for (let j = -3; j <= 3; j++)
    for (let i = -5; i <= 5; i++) {
      const main = i === 0 && j === 0,
        delay = 0.055 * (abs(i) + abs(j)),
        fall = S(27.96 + delay, 29.39 + delay, t)
      let slip = main ? pull : 158 * sin(i * 2.85 + j * 4.82) * drag - 4380 * fall
      let g = group(p, i * 1746, j * 1072 + fall * (main ? 0 : 416), slip)
      if (!main) g.rotation.x = fall * (i % 2 ? 1 : -1)
      box(g, 0, 0, -956, 1702, 1025, 1900, main ? C.navy : C.dim)
      for (let h of [-1, 1]) {
        box(g, h * 852, 0, -900, 6, 19, 1756, C.gold)
        box(g, 0, h * 513, -890, 1688, 4, 1732, C.ink)
        for (let m of [-1, 1]) box(g, h * 852, m * 380, -900, 7, 75, 1775, C.ink)
      }
      if (!main) {
        let num = ((18 + i + j * 7 + 42) % 42) + 1
        if (num === 19) num = 42
        panel(
          g,
          'case' + num,
          0,
          0,
          0,
          1680,
          1000,
          tint(C.zero, C.deep, min(1, fall + 0.12 * drag)),
          0,
          0.52,
        )
      } else {
        for (let k = 0; k < 6; k++) {
          box(g, 854, 0, -140 - k * 265, 6, 963, 27, C.brass)
          box(g, 0, -514, -140 - k * 265, 1700, 8, 27, C.steel)
          for (let q of [-1, 1]) box(g, q * 472, -517, -140 - k * 265, 21, 7, 263, C.brass)
        }
        for (let h of [-1, 1])
          for (let side of [-1, 1]) {
            box(g, h * 838, 0, 9, 22, 1010, 23, C.ink)
            box(g, 0, h * 494, 10, 1668, 16, 20, C.ink)
            stud(g, h * 778, side * 425, 14, 17, C.gold)
          }
        panel(g, 'drawer', 0, 0, 0, 1680, 1000)
        const pulse = bump(26.43, 26.83, t),
          press = bump(28.19, 28.82, t),
          rise = S(28.6, 29.65, t)
        panel(g, 'tissue', 12 + 64 * rise, -6 + 126 * rise, 4, 1167, 976, 0xbfb59e, -19 * press, -0.99)
        const a = group(
          g,
          -155 * rise,
          -62 + 55 * press - 331 * rise,
          55 + 1467 * rise,
          9 * pulse - 18 * press + 49 * rise,
          1.13,
        )
        insect(
          a,
          t,
          false,
          6 + 2 * waver(t * 3) + 19 * pulse + 54 * press + rise * flap(t, 1.84) * 0.84,
          3 + 14 * press - 14 * rise,
          5 + 19 * rise,
        )
        needle(g, 0, -62, 12, 31 + 87 * S(28.4, 29.65, t), 310)
      }
    }
  motes(p, t, 188, 4680, C.paper)
}
function escapement(w, s) {
  const { scene: p, t, b } = w
  let end = S(4.65, 6.52, s),
    shoot = S(0.03, 6.3, s)
  let a = tau * (0.06 + s * 0.2),
    f = 1 - S(4.6, 6.16, s)
  let z = 1630 - 10060 * shoot,
    xx = 389 * sin(2.07 * s) * f,
    yy = 287 * sin(3.13 * s + 0.24) * f
  camera(
    w,
    xx,
    yy,
    z,
    -xx * 0.21,
    -yy * 0.19,
    z - 1780,
    -8 + 118 * S(0.2, 4.99, s) - 42 * end,
    1230 - 422 * bump(1.8, 4.84, s),
  )
  w.air = 4450
  w.sky = 0x0d2130
  const panelColors = [C.red, C.paper, C.teal, C.red, C.gold, C.paper, C.cyan, C.red]
  for (let j = 0; j < 12; j++) {
    let zz = 165 - j * 886
    if (zz > z + 227 || zz < z - 8450) continue
    const col = tint(panelColors[j % 8], C.navy, 0.18),
      alt = j % 2 ? C.navy : C.black,
      theta = (j % 2 ? 1 : -1) * (21 * t + 18 * j)
    const ring = group(p, 0, 0, zz, theta)
    ring.rotation.x = sin(t * 1.3 + j * 4) * 0.07
    band(ring, 0, 0, 0, 2090, 1155, 124, alt, 0, 128)
    band(ring, 0, 0, 85, 1244, 290, 55, col, 0, 114)
    cogs(ring, 0, 0, 19, 1055, 69, 4, C.ink, 0.795, 0.14)
    cogs(ring, 0, 0, 125, 1310, 80, -t * 41, col, 0.87, 0.065)
    band(ring, 0, 0, 173, 1138, 12, 6, C.black)
    band(ring, 0, 0, 123, 928, 29, 24, C.gold)
    band(ring, 0, 0, 124, 871, 12, 23, C.paper)
    ticks(ring, 1104, 130, 96, 62, 12, C.ink, 0, 4, 1.4)
    for (let h = 0; h < 12; h++) {
      const arm = group(ring, 0, 0, 0, h * 30)
      if (h % 3 == 0) wheel(arm, 0, -873, 190, 192, -t * 138, C.brass, 16)
      else stud(arm, 0, -961, 132, 43, C.paper)
      box(arm, 0, -885, -405, h % 3 === 0 ? 84 : 28, 62, 802, C.ink)
      box(arm, 0, -846, -405, 8, 17, 802, h % 2 ? C.gold : col)
      if (j % 2 === 0) {
        let l = 213 * bump(1.3, 3.7, s) * sin(h * 1.54 + 0.3 + t * 5)
        box(arm, 0, -990 + l, 204, 68, 601, 69, C.ink)
        box(arm, 0, -990 + l, 244, 20, 577, 11, col)
        stud(arm, 0, -727 + l, 251, 35, col)
      }
    }
  }
  for (let j = 0; j < 4; j++) {
    let u = a + (j * PI) / 2,
      q = 1 - S(4.26 + 0.16 * j, 5.46 + 0.18 * j, s)
    if (!q) continue
    let r = 421 + 107 * sin(s * 4.4 + j * 0.4),
      d = 1540 + 435 * cos(s * 3.66 + j * 0.9)
    let x = mix(0, xx * 0.44 + r * cos(u), q),
      y = mix(0, yy * 0.5 + r * sin(u), q)
    let h = group(
      p,
      x,
      y,
      z - d - (1 - q) * 500,
      u / rad + 45 + 28 * sin(s * 6 + j),
      q * (j === 0 ? 0.593 : 0.296),
    )
    if (j === 0) {
      disc(h, 0, 0, -224, 538, 28, C.deep, 72)
      for (let k of [-1, 1]) stud(h, k * 502, 0, -181, 21, C.gold)
      ticks(h, 461, -183, 48, 26, 6, C.teal)
      band(h, 0, 0, -201, 528, 8, 12, C.teal)
      band(h, 0, 0, -187, 480, 4, 8, C.gold)
      insect(h, t, false, flap(t, 2) * 0.77, 16 * sin(5 * s), 26)
    } else panel(h, 'dead', 0, 0, 0, 1000, 853)
  }
  let rear = group(p, 0, 0, -9938, 28 * t)
  disc(rear, 0, 0, 0, 3800, 221, C.red)
  for (let j = 0; j < 6; j++) band(rear, 0, 0, 170, 1180 + 151 * j, 33, 31, C.rust)
  panel(rear, 'caliper', 0, 0, 207, 2840, 2840)
  cogs(rear, 0, 0, 190, 1360, 101, t * 37, C.black, 0.909, 0.08)
  panel(rear, 'eye', 0, 0, 246, 1011 + 524 * end, 1011 + 524 * end, C.zero, -46 * t)
  motes(group(p, 0, 0, z - 1481), s, 95, 4300, C.sun)
}
module.exports = { cabinet, escapement }
