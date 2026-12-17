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

function examine(w, s) {
  const { scene: g, t, b } = w
  const k = Math.floor(s * 2) + S(0.27, 0.48, s % 0.5)
  const u = bump(19.4, 22.84, t),
    breathe = waver(t * 0.937)
  const side = sin(s * 0.81),
    rise = sin(0.55 * s)
  camera(
    w,
    side * 348 - 300 * u,
    -80 - 467 * rise,
    1760 - 235 * u + 55 * breathe,
    -40 * side,
    20,
    -24,
    5 * sin(s * 1.02),
    1630,
  )
  w.sky = C.paper
  panel(g, 'rule0', 0, 0, -100, 1750, 1750, C.zero, 5 * s)
  panel(g, 'rule1', 0, 0, -39, 1220, 1220, C.ink, -16 * s)
  band(g, 0, 0, -51, 658, 36, 45, C.navy)
  cogs(g, 0, 0, -51, 761, 83, -31 - 1.26 * k, C.ink, 0.88, 0.047)
  for (let i = 0; i < 4; i++) {
    let a = group(g, 0, 0, -34, i * 90 + 25 + 0.63 * s + 3.13 * k)
    let h = 620 - 175 * S(2 + 0.52 * i, 2.33 + 0.52 * i, s) + b[2] * 45 - 69 * u
    const tip = group(a, 0, -h, 0)
    box(tip, 0, -540, 0, 104, 1078, 80, C.ink)
    box(tip, 0, -540, 46, 86, 1076, 18, C.navy)
    for (let sign of [-1, 1]) {
      box(tip, sign * 38, -530, 61, 3, 1067, 7, C.gold)
      rod(tip, [sign * 38, -340, 68], [0, 0, 125], 9, C.steel)
    }
    for (let j = 0; j < 17; j++) box(tip, 0, -66 - 24 * j, 60, j % 4 ? 21 : 54, 5, 5, C.paper)
    band(tip, 0, 0, 41, 61, 24, 127, C.ink)
    stud(tip, 0, 0, 144, 42, C.gold)
    rod(tip, [0, 0, 0], [0, 245, 21], 9, C.deep)
    bead(tip, 0, 244, 19, 15, C.red)
  }
  let a = group(g, 0, -30, 50, 10 * sin(s * 0.68), 1.025)
  panel(g, 'tissue', 23, 44, -15, 1000, 860, 0xbcb294, 10 * sin(s * 0.68), -0.95)
  insect(
    a,
    t,
    false,
    8 +
      4 * waver(2 * t) +
      32 * bump(18.2, 19.92, t) +
      55 * bump(21.62, 22.22, t) +
      26 * bump(22.3, 22.98, t),
    5 * waver(2 * t),
    6,
  )
  needle(g, 0, -24, 41, 30 + 18 * sin(2 * s), 252)
  motes(g, t, 52, 3100, C.brass)
}
const flight = [
  [0, 0, 0, -417, 0],
  [0.44, -115, -44, -61, -48],
  [0.95, -382, 16, 210, -123],
  [1.46, -184, 185, 11, -213],
  [1.99, 179, -60, -125, -281],
  [2.43, 380, -92, -13, -234],
  [2.78, 665, 8, -40, -285],
  [3.23, 947, 27, -49, -290],
  [3.97, 1240, 9, -310, -303],
  [4.25, 1449, -82, 241, -321],
  [4.76, 1439, -103, 112, -390],
  [5.1, 1194, -90, -192, -475],
  [5.45, 987, 83, -112, -524],
  [5.87, 1126, 117, 185, -625],
  [6.18, 1485, 30, 237, -663],
  [6.5, 1696, -38, 170, -647],
  [6.67, 1714, -48, 105, -693],
  [6.94, 1609, -68, 28, -743],
  [7.13, 1593, -68, 44, -725],
  [7.28, 1690, -50, -14, -678],
  [7.5, 1980, 34, -96, -636],
  [7.75, 2230, 39, -27, -650],
  [8, 2387, -11, 0, -704],
]
function door(w, s) {
  let { scene: p, t, b } = w
  const push = S(3.13, 5.95, s) * (1 - S(7.13, 7.99, s)),
    brake = S(6.37, 6.61, s) * (1 - S(7.11, 7.34, s))
  let sweep = sin(1.06 * s)
  camera(
    w,
    373 * sweep - 385 * push,
    165 * sin(s * 1.57),
    1715 - 334 * push,
    225 * push,
    27 * sin(s),
    0,
    7 * sin(s * 1.19) - 7 * push,
    1570,
  )
  w.sky = C.deep
  w.air = 5990
  w.lux = 0.92
  w.focus = 1540
  w.heat = -1
  w.exposure = 1.13
  let bg = group(p, 0, 0, -1257, t * 11)
  panel(bg, 'caliper', 0, 0, 0, 2770, 2770, 0x708fa8, 0, 0.8)
  for (let j = 0; j < 4; j++) band(bg, 0, 0, 27, 237 + 556 * j, 3, 5, C.blue, 0, 128)
  for (let i = 0; i < 32; i++) {
    let a = group(bg, 0, 0, 0, (360 / 32) * i)
    box(a, 0, -1477, 50, 3, 1715, 5, C.steel)
    bead(a, 0, -650 - 90 * sin(s * 2.2 + i * 0.6), 55, 9, C.teal)
  }
  for (let sd of [-1, 1]) {
    let c = sd < 0 ? C.cyan : C.fire
    let g = group(p, sd * 654, 0, 0)
    g.rotation.y = (-sd * PI) / 2
    for (let i = 0; i < 6; i++) {
      let d = -sd * (3 + i * 37)
      band(g, 0, 0, d, 384 + 8 * i, 13 + (5 - i) * 6, 25, i ? C.navy : c, 0, 94, 0.89)
      band(g, 0, 0, d + sd * 19, 433 + 11 * i, 6, 9, i % 2 ? c : C.gold)
    }
    cogs(g, 0, 0, 0, 475, 47, 43 * s * sd, c, 0.85, 0.085)
    band(g, 0, 0, 36, 391, 19, 34, C.black)
    band(g, 0, 0, -40, 382, 18, 7, C.white)
    for (let i = 0; i < 3; i++)
      band(g, 0, 0, 43 + i * 18, 379 - 13 * i, 9 + (2 - i) * 8, 14, i === 1 ? C.white : c, 0, 96, 1)
    let a = group(g, 0, 0, 0, 38 * s * sd)
    for (let j = 0; j < 16; j++) {
      let h = group(a, 0, 0, 0, 22.5 * j)
      box(h, 0, 399, -96 * sd, 19, 48, 208, C.ink)
      box(h, 0, 427, -99 * sd, 6, 14, 218, c)
      stud(h, 0, 409, 21 * sd, 14, c)
    }
    for (let j = 0; j < 8; j++) {
      let x = -495 + j * 139,
        ht = 825 - 239 * bump(2.32, 5.82, s - 0.19 * j) - b[0] * 56 - 31 * sin(3 * s + j)
      box(p, x, sd * (ht + 550), -185, 37, 1103, 53, C.black)
      box(p, x, sd * (ht + 550), -155, 3, 1103, 12, C.teal)
      bead(p, x, sd * ht, -145, 22, C.gold)
    }
  }
  const traveler = group(p)
  const [x, y, z, a] = track(s, flight)
  for (let j = 0; j < 3; j++) {
    let off = j * 1308
    if (x - off < -900 || x - off > 1810) continue
    if (abs(x - off) < 879) {
      let f = (0.436 + 0.05 * waver(s)) * ease(0.02, 0.44, s) * (1 - 0.32 * S(574, 824, abs(x - off)))
      if (f > 0.02) {
        let h = group(traveler, x - off, y, z, a, f)
        insect(
          h,
          t,
          false,
          mix(flap(t) * 0.83, 9 + 6 * waver(t * 6), brake),
          14 * waver(2 * t) - 13 * brake,
          13 + 26 * b[4] + 16 * brake,
        )
      }
    }
    for (let i = 0; i < 82; i++) {
      let q = s - i * 0.023,
        [X, Y, Z] = track(q, flight),
        [x2, y2, z2] = track(q - 0.023, flight)
      if (abs(X - off) > 715 || q < 0.023) continue
      let f = 1 - i / 82
      rod(traveler, [X - off, Y, Z - 16], [x2 - off, y2, z2 - 16], 7.8 * f, C.red, 6)
      rod(traveler, [X - off, Y, Z - 9], [x2 - off, y2, z2 - 9], 4 * f, C.sun, 6)
      if (i % 5 === 0) bead(traveler, X - off, Y + 19, Z, 3.2 * f, C.paper)
    }
  }
  traveler.traverse((o) => {
    if (o.isMesh) o.userData.through = true
  })
  // Cathode trails coil around either lip, advancing in opposite directions.
  for (let k of [-1, 1]) {
    const hit = bump(2.48, 3.18, s) + bump(7.25, 7.93, s)
    const glow = k < 0 ? C.cyan : C.fire
    const ring = group(p, k * 654, 0, 0)
    ring.rotation.y = (-k * PI) / 2
    for (let i = 0; i < 3; i++) {
      let v = (i * tau) / 3 + t * 3 * k
      let q = group(ring, 0, 0, 0, v / rad)
      let last
      for (let j = 0; j < 22; j++) {
        const angle = 0.069 * j,
          R = 470 + 45 * sin(t * 3 + j * 0.18) + hit * 88
        let pt = [cos(angle) * R, sin(angle) * R, -21 + 76 * sin(angle * 2 + v)]
        if (last) rod(q, last, pt, 1.7 + j * 0.104, glow, 5)
        last = pt
      }
      bead(q, ...last, 8 + hit * 6, glow)
    }
  }
  motes(p, t, 188, 3650, C.sun)
}
function clock(w, s) {
  let { scene: p, t, b } = w
  const inlay = S(0.4, 3.8, s),
    zoom = S(4.09, 6.03, s),
    q = 1 - zoom
  w.sky = C.paper
  camera(
    w,
    -623 * q + 380 * sin(1.32 * s) * q,
    402 * cos(0.94 * s) * q,
    1720 - 1090 * zoom,
    427 * q,
    61 * q * sin(s),
    0,
    -9 * q * sin(1.4 * s),
    1620,
  )
  panel(p, 'rule0', 0, 0, -385, 3180, 3180, C.zero, 12 * t)
  for (let j = 0; j < 7; j++) {
    let v = (tau * j) / 7 + 0.17 * s,
      r = 932
    let g = wheel(p, r * cos(v), r * sin(v), -112, 401, 46 * s + 29 * j, C.ink, 32)
    disc(g, 0, 0, -43, 281, 12, C.paper, 64)
    ticks(g, 241, 1, 48, 13, 5, C.blue)
    band(g, 0, 0, 0, 170, 7, 13, C.red)
    stud(g, 0, 0, 53, 73, C.red)
  }
  cogs(p, 0, 0, -63, 581, 48, -32 * s, C.ink, 0.72, 0.12)
  band(p, 0, 0, -21, 479, 192, 64, C.paper)
  panel(p, 'rule0', 0, 0, 19, 969, 969, C.zero, s * 17)
  for (let j = 0; j < 8; j++) {
    const r = 870 - 410 * S(0.23 * j, 0.23 * j + 0.46, s)
    let g = group(p, 0, 0, 0, j * 45 - 57 * s)
    let pin = needle(g, 0, -r, 13, 4, 386)
    pin.rotation.x = -0.17
  }
  band(p, 0, 0, -20, 331, 47, 64, C.navy)
  disc(p, 0, 0, -88, 328, 57, C.deep)
  band(p, 0, 0, -36, 242, 7, 25, C.cyan)
  ticks(p, 282, 0, 72, 17, 3, C.gold)
  let v = -1.81 * s + 0.63,
    r = (267 + 34 * waver(s)) * q
  if (q > 0.002) {
    let a = group(
      p,
      r * cos(v),
      r * sin(v),
      117 + 86 * bump(2, 4, s),
      v / rad,
      (0.44 + 0.17 * bump(2, 4, s)) * q,
    )
    insect(a, t, false, flap(t) * 0.86, 16 * sin(t * 3), 21)
  }
  motes(p, s, 56, 3500, C.steel)
}
module.exports = { examine, door, clock }
