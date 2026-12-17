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

const flap = (s, hz = 2, phase = 0) =>
  38 - 41 * cos(tau * hz * s + phase) + 7 * sin(2 * (tau * hz * s + phase))
function wheel(g, x, y, z, r, t, col = C.gold, n = 24) {
  let a = group(g, x, y, z, t)
  cogs(a, 0, 0, 0, r, n, 0, col, 0.7, 0.14)
  band(a, 0, 0, 0.075 * r, 0.76 * r, 0.042 * r, r * 0.02, C.ink, 0, 42)
  for (let i = 0; i < 3; i++) {
    const v = (i * PI) / 3
    box(a, 0, 0, 0, r * 1.48, 0.077 * r, 0.09 * r, col, v / rad)
  }
  disc(a, 0, 0, 2, r * 0.24, r * 0.21, C.ink, 24)
  stud(a, 0, 0, r * 0.14, r * 0.155, C.red)
  return a
}
function iris(g, x, y, z, r, t, dx = 0, dy = 0, col = C.red) {
  const a = group(g, x, y, z, 0, r / 100)
  disc(a, 0, 0, 0, 100, 34, C.ink, 72)
  band(a, 0, 0, 16, 98, 4, 9, C.gold)
  disc(a, 0, 0, 18, 86, 6, col, 72, 0.75)
  disc(a, 0, 0, 22, 75, 6, C.white, 72, 0.68)
  let o = group(a, dx * 10, dy * 10, 28)
  bead(o, 0, 0, 0, 63, C.black, 1, 0.61)
  band(o, 0, 0, 7, 62, 4, 4, C.blue)
  bead(o, -21, -28, 32, 9, C.white, 0.74, 0.5)
  bead(o, -7, -36, 31, 4, C.cyan)
  return a
}
function needle(p, x, y, z, towards, length = 291, red = C.red) {
  const g = group(p, x, y, z, towards)
  rod(g, [0, 0, 0], [0, -length, 191], 5, C.ink)
  rod(g, [-2, -20, 17], [-2, -length, 194], 1.5, C.paper)
  bead(g, 0, -length, 191, 29, red)
  bead(g, -9, -length - 10, 211, 5, C.white)
  return g
}
function insect(g, t, machine, beat, bank = 0, pitch = 0, glance = 0) {
  let body = group(g)
  body.rotation.x = pitch * rad
  body.rotation.y = bank * rad
  if (!machine) {
    for (let k of [-1, 1]) {
      const l = group(body, k * 3, 0, 0)
      l.scale.x = k
      let front = group(l, 0, 0, 4)
      front.rotation.y = -rad * beat
      front.rotation.z = rad * 2.5 * sin(beat * rad * 2)
      let rear = group(l, 0, 0, -4)
      rear.rotation.y = -rad * (beat - 8 * sin(beat * rad * 1.8))
      rear.rotation.z = rad * (4 * sin(beat * rad * 2) + 2 * sin(t * 9))
      panel(rear, 'hind', 155, 173, 0, 330, 462, C.zero, 0, 0.56)
      panel(front, 'fore', 224, -83, 0, 462, 347, C.zero, 0, 0.6)
    }
    bead(body, 0, 9, 6, 20, C.ink, 3.58, 0.82)
    panel(body, 'face', 0, 0, 19, 172, 303)
    panel(body, 'feel', 0, 0, 20, 285, 380, C.zero, 3 * sin(t * 9))
  } else {
    for (let k of [-1, 1]) {
      let l = group(body, 0, 0, 0)
      l.scale.x = k
      let fo = group(l, 0, 0, 0)
      fo.rotation.y = -rad * beat
      panel(fo, 'filigree', 236, 55, -4, 520, 707, C.zero, 0, 0.53)
      wheel(fo, 235, -89, 3, 67, t * 82, C.gold, 26)
      wheel(fo, 148, 99, 4, 54, 142 - t * 97, C.gold, 22)
      rod(fo, [15, -13, 6], [107, -66, 8], 6, C.sun)
      rod(fo, [12, 13, 6], [109, 110, 9], 5, C.brass)
      let a = group(l, 0, -62, 0, 28 + 3 * sin(t * 8))
      rod(a, [0, 0, 0], [0, -118, 5], 4, C.ink)
      rod(a, [1, 0, 3], [1, -118, 8], 2, C.white)
      bead(a, 0, -118, 5, 10, C.red)
    }
    for (let i = 0; i < 8; i++)
      box(body, 0, 40 + 12 * i, 13, 30 - i * 2.8, 8, 14, i % 2 ? C.gold : C.brass)
    rod(body, [0, -105, 15], [0, 198, 15], 8, C.ink)
    rod(body, [-2, -110, 23], [-2, 194, 23], 2, C.sun)
    bead(body, 0, -109, 13, 40, C.red)
    bead(body, -13, -124, 42, 8, C.white)
    iris(body, 0, 0, 31, 64, t, glance, -0.2)
  }
  return body
}
function motes(g, s, n = 110, span = 3900, col = C.sun, seed = 48) {
  const r = rand(seed)
  for (let j = 0; j < n; j++) {
    let x = (r() - 0.5) * span + 36 * waver(s * 0.83 + j),
      y = (r() - 0.5) * span * 0.64 + 29 * sin(s * 1.41 + j * 7.5),
      z = (r() - 0.53) * 1830
    let a = 0.7 + 3.6 * r()
    box(g, x, y, z, a * 2.3, a, a, j % 3 ? col : C.steel, s * 78 + j * 19, 0.67)
  }
}
module.exports = { insect, needle, motes, flap, iris, wheel }
