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

let grid
function archive(w, s) {
  if (!grid)
    grid = JSON.parse(
      require('fs').readFileSync(require('path').join(process.argv[2], 'grid.json'), 'utf8'),
    )
  const { t, scene: p, b } = w
  const net = S(1.41, 3.28, s)
  const shake = 45 * bump(3.17, 3.74, s) + 36 * bump(3.96, 4.66, s)
  const wing = net * (4 + shake)
  const [x, y, z, aimX, aimY, roll] = track(s, [
    [0, -161, -208, 78, -121, -192, 2],
    [0.74, -134, -145, 119, -62, -162, -7],
    [1.3, 22, -196, 369, -13, -150, -14],
    [1.93, 124, -636, 1174, 53, -32, -4],
    [2.57, 871, -518, 2926, 113, 7, 11],
    [3.22, 202, -310, 5172, 0, -6, 0],
    [3.77, -295, 80, 5145, 0, 24, -3],
    [4.38, -301, 123, 5061, 0, 15, -4],
    [4.77, 0, 69, 4790, 0, -32, 0],
    [5.08, 81, -116, 2164, 0, -200, 11],
    [5.4, 0, -201, 1367, 0, -186, 0],
  ])
  camera(w, x, y, z, aimX, aimY, 0, roll)
  w.sky = 0x06101f
  w.focus = z
  w.lux = 0.44
  w.exposure = 1.03
  let body = group(p, 0, -118 * net)
  let shafts = {}
  for (let k of [-1, 1]) {
    const base = group(body)
    base.rotation.y = -k * wing * rad
    shafts[k] = base
  }
  let j = 0
  for (let [ix, iy, col] of grid) {
    let d = hypot(ix * 0.9, iy * 0.62)
    let a = abs(ix) * 0.041 + (iy - 7) * 0.013
    const f = S(0.28 + a, 1.63 + a, s)
    const beat = sin(PI * f)
    const k = ix < 0 ? -1 : 1
    const face = (j * 17 + abs(iy * 13 + ix + iy * ix * 11)) % 16
    let wave = sin(0.19 * ix + 0.1 * iy - 2.45 * s)
    let bend = 0.12 * ix * ix * net
    let zz = 2 * wave + 79 * beat + (0.7 + 0.3 * wave) * net * (29 + abs(ix) * 1.83) - bend
    const h = object(
      shafts[k],
      solid('cube', () => new T.BoxGeometry(1, 1, 1)),
      ix * 46,
      iy * 27,
      zz - 20,
      44.5,
      26.25,
      38,
      col,
      0,
      'memories',
      face / 16,
    )
    h.rotation.x = rad * (-25 * beat + 3 * wave)
    h.rotation.y = rad * (15 * k * beat + 0.17 * ix * net)
    j++
  }
  if (net > 0) {
    for (let k of [-1, 1]) {
      let wingholder = shafts[k]
      for (let [cx, cy, r, n] of [
        [884, -483, 219, 29],
        [559, 161, 174, 23],
      ]) {
        let r0 = r * (0.73 + 0.27 * net)
        let gear = group(wingholder, k * cx, cy, 96, 0, net)
        disc(gear, 0, 0, -7, r0 * 1.08, 49, C.ink, 64)
        band(gear, 0, 0, 18, r0, 6, 7, C.teal)
        wheel(gear, 0, 0, 48, r0 * 0.91, 91 * k * t, C.gold, n)
        band(gear, 0, 0, 60, r0 * 0.5, 7, 22, C.gold)
      }
      let top = group(body, 0, -229, 81, 34 * k + 3 * waver(s), net)
      rod(top, [0, 0, 0], [0, -481, 24], 12, C.gold)
      bead(top, 0, -481, 24, 39, C.red)
      bead(top, 4, -493, 49, 10, C.white)
    }
    let hub = group(body, 0, -99, 121, 0, net)
    cogs(hub, 0, 0, 0, 281, 63, s * 57, C.brass, 0.8, 0.28)
    iris(hub, 0, 0, 63, 239, t, -0.37, 0.2)
    let galaxy = group(p, 0, -141, -1104, 72 - s * 14, net)
    for (let j = 0; j < 4; j++) {
      band(galaxy, 0, 0, -74 * j, 1513 + 429 * j, 3 + j * 2, 5, j % 2 ? C.gold : C.teal)
      ticks(galaxy, 1483 + 429 * j, 0, 96, 74 + j * 17, 5, j % 2 ? C.teal : C.steel, s * j * 4)
    }
    motes(p, s, 192, 6471, C.gold)
  }
}
module.exports = { archive }
