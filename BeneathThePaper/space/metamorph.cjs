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

// These quads have endpoints in the two different printing plates. The vertex
// program releases each of them when the local charring edge reaches the wing.
function ashes(g) {
  const geo = solid('centres-of-ash', () => {
    const fs = require('node:fs'),
      path = require('node:path')
    let raw = fs.readFileSync(path.join(process.argv[2], 'traces.bin'))
    let pairs = new Float32Array(raw.buffer, raw.byteOffset, raw.byteLength / 4)
    let P = [],
      N = [],
      UV = [],
      IX = []
    for (let i = 0; i < pairs.length; i += 6) {
      let j = P.length / 3
      for (let [u, v] of [
        [-1, -1],
        [1, -1],
        [1, 1],
        [-1, 1],
      ]) {
        P.push(pairs[i], pairs[i + 1], pairs[i + 4])
        N.push(pairs[i + 2], pairs[i + 3], pairs[i + 5])
        UV.push(u, v)
      }
      IX.push(j, j + 1, j + 2, j, j + 2, j + 3)
    }
    let a = new T.BufferGeometry()
    a.setAttribute('position', new T.Float32BufferAttribute(P, 3))
    a.setAttribute('normal', new T.Float32BufferAttribute(N, 3))
    a.setAttribute('uv', new T.Float32BufferAttribute(UV, 2))
    a.setIndex(IX)
    a.computeBoundingSphere()
    a.boundingSphere.radius += 610
    return a
  })
  object(g, geo, 0, 0, 0, 1, 1, 1, C.zero, 0, 'ash', 1)
}
function spindle(g, t, s) {
  // An expanding machine hangs from a counterweight over the fire.
  const k = S(76.6, 80.97, t),
    pulse = bump(84.33, 85.7, t) + bump(90.3, 91.33, t)
  const furnaceColour = tint(C.fire, C.blue, S(80.64, 84.7, t))
  let z = -430 - 368 * k
  let base = group(g, 0, 874 - 799 * S(75.5, 78.46, t), z, -3 * t, 1.375 + k * 0.435)
  base.rotation.x = 0.35 * sin(s * 0.79) * k
  base.rotation.y = -0.29 * k * sin(s * 1.07)
  const fire = 1 - S(79.46, 83.15, t)
  if (fire > 0.001) {
    const core = group(base, 0, 0, -79, -base.rotation.z / rad, fire)
    panel(core, 'kiln', 0, 0, -226, 1610, 1610)
    if (t > 75.51)
      cogs(core, 0, 0, -138, 1205, 83, 12 * t, tint(C.black, C.ruby, S(75.5, 76.78, t)), 0.72, 0.065)
    band(core, 0, 0, -111, 1016, 168, 39, C.ink)
    ticks(core, 1005, -75, 149, 63, 4, tint(C.black, C.gold, S(75.5, 76.94, t)), 37 * t)
  }
  const spread = 1.16 + S(80, 82.9, t) * 0.33
  for (let i = 0; i < 4; i++) {
    let a = group(base, 0, 0, -42 * i, (i % 2 ? -1 : 1) * t * (18 + i * 3))
    let r = 525 + i * 40
    band(a, 0, 0, 0, r, 23, 40, i % 2 ? C.brass : C.rust)
    band(a, 0, 0, 23, r - 5, 4, 2, i % 2 ? C.gold : furnaceColour, 0, 110, 0.82)
    ticks(a, r, 21, 111, 15, 3, i % 2 ? C.paper : C.sun, 0, 7)
  }
  if (k < 0.001) return
  for (let i = 0; i < 2; i++) {
    let ring = group(base, 0, 0, -110 + 46 * i, s * (i ? 19 : -22), k)
    ring.rotation.x = rad * (27 + 14 * i) * sin(s * 1.07 - i)
    ring.rotation.y = rad * (14 + 8 * i) * cos(s * 0.72 + i)
    let r = 395 + i * 49 - 56 * pulse
    cogs(ring, 0, 0, 0, r, 84, 0, i ? C.steel : C.brass, 0.922, 0.052)
    band(ring, 0, 0, 0, r - 37, 5, 30, furnaceColour)
    ticks(ring, r - 56, 16, 128, 11, 2, i ? C.gold : C.cyan)
    for (let j = 0; j < 12; j++) {
      let h = group(ring, 0, 0, 0, j * 30)
      stud(h, 0, r - 20, 19, 9 + (j % 2) * 3, j % 2 ? C.teal : C.gold)
      box(h, 0, r - 26, 25, 4, 27, 7, C.ink)
    }
  }
  let gear = group(base, 0, 0, -145, s * 5, 1 + 2 * (1 - k))
  for (let i = 0; i < 14; i++) {
    let a = group(gear, 0, 0, 0, i * (360 / 14))
    let y = 816 + 39 * sin(i + 2 * s)
    wheel(a, 0, y, 0, 151, 68 * s + i * 7, C.brass, 30)
    for (let m of [-1, 1]) {
      box(a, m * 85, y + 1141, -188, 78, 2880, 163, C.dim)
      box(a, m * 67, y + 1141, -104, 8, 2871, 17, m > 0 ? furnaceColour : C.gold)
      rod(a, [m * 130, 684, 186], [m * 116, 1144, 14], 9, C.brass)
    }
  }
  if (t > 83) {
    let v = group(g, 0, 0, -990, s * 2.1)
    v.rotation.y = -0.36 * sin(s * 0.66)
    panel(v, 'rule1', 0, 0, -5, 1811, 1811, C.zero, 18 * t)
  }
}
function cast(body, t, beat) {
  const k = S(78.18, 81, t)
  for (let i of [-1, 1]) {
    let root = group(body, i * 3, 0, 0)
    root.scale.x = i
    let a = group(root)
    a.rotation.y = -rad * beat
    if (t < 83.85) {
      panel(a, 'hind', 155, 173, -4, 330, 462, C.zero, 0, 0.66)
      panel(a, 'fore', 224, -83, 4, 462, 347, C.zero, 0, 0.7)
    }
    if (t > 78.05 && t < 87.95) ashes(a)
    if (t > 81.2) panel(a, 'filigree', 236, 55, -7, 520, 707, C.zero, 0, 0.39)
    for (let [x, y, r, dx, dy, n] of [
      [215, -99, 46, 20, 10, 26],
      [134, 89, 53, 14, 10, 22],
    ]) {
      let hi = y < 0,
        q = S(79.53, 85.42, t)
      let arm = group(a, x + dx * q, y + dy * q, 13)
      let arrive = S(hi ? 85.25 : 86.48, hi ? 87.03 : 88.13, t)
      let start = S(77.6, 78.84, t)
      if (start > 0) {
        let rr = r * (0.96 + 0.12 * sin(5 * t)) * (1 - arrive) + r * 0.35 * arrive
        if (arrive < 1) {
          const bearing = group(arm, 0, 0, 0, 23 * t, start * (1 - S(0.81, 1, arrive)))
          disc(bearing, 0, 0, 0, rr * 0.91, 5, C.black)
          band(bearing, 0, 0, 3, rr, rr * 0.16, 3, C.gold, 0, 55, 0.85)
          band(bearing, 0, 0, 6, rr * 0.71, 3, 3, hi ? C.red : C.cyan, 0, 51, 0.78)
          bead(bearing, 0, 0, 8, rr * 0.29, C.red)
          ticks(bearing, rr * 1.17, 2, 24, rr * 0.23, 2, C.sun)
        }
        if (arrive > 0) {
          let gear = group(
            arm,
            314 * (1 - arrive),
            (hi ? -1 : 1) * 241 * (1 - arrive),
            485 * (1 - arrive),
            -118 * (1 - arrive),
            0.23 + 0.77 * arrive,
          )
          gear.rotation.y = 1.38 * (1 - arrive)
          wheel(gear, 0, 0, 0, hi ? 67 : 54, hi ? t * 82 : 142 - t * 97, C.gold, n)
          if (arrive < 1) {
            const slot = group(gear, 0, 0, -47)
            rod(slot, [0, 0, 0], [0, -(hi ? 570 : 322) * (1 - arrive), -160], 9, C.steel)
            stud(slot, 0, 0, 0, 23, C.cyan)
          }
        }
      }
    }
    const f = S(84.67, 86.54, t)
    if (f > 0) {
      rod(a, [15, -13, 11], [15 + 92 * f, -13 - 53 * f, 15], 6, C.sun)
      rod(a, [12, 13, 11], [12 + 97 * f, 13 + 97 * f, 15], 5, C.brass)
      let ant = group(root, 0, -62, 8, 28 + 3 * sin(t * 8), f)
      rod(ant, [0, 0, 0], [0, -118, 5], 4, C.brass)
      bead(ant, 0, -118, 5, 11, C.red)
    }
  }
  if (t < 83.37) {
    panel(body, 'face', 0, 0, 19, 172, 303)
    panel(body, 'feel', 0, 0, 20, 285, 380, C.zero, 3 * sin(t * 9))
  }
  let q = S(80.27, 82.36, t)
  if (q > 0) {
    let stem = group(body, 0, 0, 12, 0, q)
    for (let i = 0; i < 8; i++)
      box(stem, 0, 40 + 12 * i, 13, 30 - i * 2.8, 8, 14, i % 2 ? C.gold : C.brass)
    rod(stem, [0, -105, 15], [0, 198, 15], 8, C.ink)
    rod(stem, [-2, -110, 23], [-2, 194, 23], 2, C.sun)
    bead(stem, 0, -109, 13, 40, C.red)
    bead(stem, -13, -124, 42, 8, C.white)
    iris(stem, 0, 0, 31, 64, t, -0.78 + 0.46 * cos(t * 3), -0.21)
  }
}
function metamorph(w, s) {
  let { t, scene: g, b } = w
  let cool = S(79.32, 84.94, t),
    heat = S(75.5, 76.13, t) * (1 - cool)
  w.lux = 0.93
  w.heat = heat
  w.air = 4380
  w.sky = tint(0x090f19, 0x052839, cool)
  w.exposure = 1.01
  let [yaw, pitch, z, roll, aimX, aimY] = track(t, [
    [75.5, 0, 0, 1580, 0, 0, 0],
    [77.22, 17, -9, 1620, -6, 0, 1],
    [78.61, 2, 0, 1340, 3, -48, 0],
    [80.22, -26, 8, 1193, 12, 63, -9],
    [81.92, -3, 4, 1570, 0, 0, 0],
    [83.75, 34, -18, 1560, -16, -92, 23],
    [85.53, 0, 0, 1595, 0, 0, 0],
    [86.38, 0, 0, 1580, 0, 0, 0],
    [87.21, -25, 11, 1394, 7, -19, -4],
    [88.8, -7, 3, 1630, -3, 0, 0],
    [90.22, 27, -10, 1579, -6, -33, 0],
    [91.22, 16, 12, 1621, 2, -352, 4],
    [93.68, -24, -16, 1424, -10, -378, -2],
    [95.54, -3, 0, 1716, 0, -295, 0],
    [96.88, 0, 0, 1360, 0, 0, 0],
    [97, 0, 0, 1325, 0, 0, 0],
  ])
  w.focus = z
  let ax = yaw * rad,
    ay = pitch * rad
  camera(w, aimX + z * sin(ax) * cos(ay), aimY + z * sin(ay), z * cos(ax) * cos(ay), aimX, aimY, 0, roll)
  const peel = S(95.8, 97, t)
  let furnace = group(g, 0, 0, -3841 * peel, 42 * peel)
  if (peel < 0.99) spindle(furnace, t, s)
  if (t > 95.8) {
    const { lemniscate } = require('./orbit.cjs')
    lemniscate(w, t - 97)
    w.lux = mix(0.93, 0.54, peel)
    w.air = mix(4380, 5500, peel)
    w.focus = mix(z, 1620, peel)
    w.sky = tint(0x052839, C.deep, peel)
    const dx = mix(aimX + z * sin(ax) * cos(ay), 1091, peel)
    const dy = mix(aimY + z * sin(ay), 453, peel)
    camera(
      w,
      dx,
      dy,
      mix(z * cos(ax) * cos(ay), 1099, peel),
      aimX * (1 - peel),
      aimY * (1 - peel),
      0,
      mix(roll, -39, peel),
      1580 - 158 * peel,
    )
    const unfold = S(95.85, 96.56, t),
      rise = S(96.23, 97, t)
    const [X, Y, Z] = track(t, [
      [95.86, 0, -6, -125],
      [96.24, -83, -111, -213],
      [96.55, -211, -207, 46],
      [96.8, 49, -11, 263],
      [97, 0, 0, 271],
      [97.21, -146, -137, 255],
    ])
    if (unfold > 0.002) {
      let living = group(g, X, Y, Z, -47.59 * rise, unfold * (0.71 - 0.116 * rise))
      insect(
        living,
        t,
        false,
        mix(69 - 64 * bump(96.21, 96.96, t), 0.8 * flap(t, 1.94, 1), S(96.63, 97, t)),
        mix(4, 10.0679, rise),
        21 * rise,
      )
    }
  }
  const rise = S(75.5, 77.34, t)
  const y = 381 - 275 * rise - 173 * S(85.89, 87.2, t) + 69 * S(89.65, 91, t) - 45 * S(95.2, 96.7, t)
  const power = S(89.03, 89.92, t)
  let scale =
    0.46 +
    0.38 * rise +
    0.073 * bump(77.21, 78.44, t) +
    0.21 * S(84.53, 85.65, t) -
    0.21 * S(86.35, 87.26, t) +
    0.29 * S(94.1, 96.8, t)
  let body = group(
    g,
    0,
    y + 13 * waver(s * 1.9),
    26,
    -8 * waver(s * 0.87) * (1 - S(79.6, 82.85, t)) + 6 * power * sin(3 * s),
    scale,
  )
  body.rotation.x = (-6 + 8 * sin(t * 2)) * rad * (1 - S(80, 83, t))
  let flight =
    50 * (1 - S(75.5, 76.42, t)) + S(75.5, 76.42, t) * flap(t, 1.55) * 0.615 * (1 - S(78, 80.91, t))
  let beat =
    flight +
    6 +
    3 * waver(s) +
    power *
      (flap(t, 1.75) * 0.68 * (1 - S(91.09, 92.4, t)) +
        22 * bump(92.61, 93.27, t) +
        42 * bump(94.09, 94.83, t))
  if (t <= 95.91) cast(body, t, beat)
  else {
    const u = S(95.91, 97, t)
    body.rotation.z = rad * mix(6 * sin(3 * s), 132.4, u)
    body.scale.setScalar(mix(scale, 1.07978, u))
    body.position.set(0, body.position.y * (1 - u), mix(26, -343, u))
    insect(
      body,
      t,
      true,
      mix(beat, 0.8 * flap(t - 97, 2, -1), u),
      -10.0679 * u,
      11 * u,
      mix(-0.56, 0.95, u),
    )
  }
  const rng = rand(417)
  for (let j = 0; j < 272; j++) {
    let f = (rng() + s * (0.09 + 0.31 * rng())) % 1
    let a = rng() * tau + s * 0.9,
      r = 150 + 810 * rng(),
      zz = r * sin(a)
    let x = r * cos(a) + f * 113 * sin(j),
      y = 687 - 1540 * f
    let m = (0.4 + 3.5 * rng()) * sin(f * PI) * (1 - peel)
    box(
      g,
      x,
      y,
      zz,
      m,
      m * (2 + 5 * heat),
      m,
      j % 4 ? C.sun : cool > 0.8 ? C.cyan : C.red,
      27 * sin(a + j * 9),
      0.95,
    )
  }
}
module.exports = { metamorph }
