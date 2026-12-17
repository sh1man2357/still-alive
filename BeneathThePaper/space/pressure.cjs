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

// Split the engraved bellows along a common Voronoi tessellation. UVs on
// adjacent faces are continuous until the teeth pull the plates apart.
function cells() {
  const rand0 = rand(992)
  const seeds = Array.from({ length: 76 }, (_, i) => [(rand0() - 0.5) * 640, (rand0() - 0.5) * 799])
  const r = rand(192)
  return seeds.map(([x, y], i) => {
    let poly = [
      [-340, -422],
      [340, -422],
      [340, 422],
      [-340, 422],
    ]
    for (let [u, v] of seeds) {
      if (u === x && v === y) continue
      let norm = ([a, b]) => (a - (u + x) / 2) * (u - x) + (b - (v + y) / 2) * (v - y)
      poly = poly.flatMap((p, k) => {
        let q = poly[(k + 1) % poly.length],
          a = norm(p),
          b = norm(q),
          out = []
        if (a < 0) out.push(p)
        if (a < 0 != b < 0) out.push([mix(p[0], q[0], a / (a - b)), mix(p[1], q[1], a / (a - b))])
        return out
      })
    }
    let geo = solid('facet' + i, () => {
      let a = new T.Shape(poly.map(([u, v]) => new T.Vector2(u - x, v - y)))
      let mesh = new T.ExtrudeGeometry(a, { depth: 21, bevelEnabled: false })
      const { position: p, uv } = mesh.attributes
      for (let j = 0; j < p.count; j++)
        uv.setXY(j, (x + p.getX(j)) / 680 + 0.5, (y + p.getY(j)) / 845 + 0.5)
      return mesh.translate(0, 0, -21)
    })
    return { geo, x, y, k: r(), dx: r() - 0.5, dy: r() - 0.5, tw: r() - 0.5 }
  })
}
let pieces
function fracture(w, s) {
  const { scene: p, t, b } = w
  const shock = S(64.3, 65.7, t),
    explode = S(67.55, 69.43, t),
    swell = bump(63, 65.6, t),
    off = S(60, 61.15, t) * (1 - S(66.91, 68.23, t)),
    fall = S(69.95, 74.03, t)
  const roll = -7 * sin(1.54 * s) + 12 * bump(67.35, 71.2, t)
  w.sky = tint(C.ruby, C.black, shock)
  w.lux = 0.625
  w.air = 5600
  w.focus = 1530
  const swipe = 431 * sin(1.2 * s) * (1 - 0.65 * explode),
    flinch = exp(-4 * max(0, t - 64.34)) * S(64.32, 64.4, t) * sin(54 * s)
  camera(
    w,
    swipe - 317 * explode,
    -314 * cos(0.7 * s) + 170 * flinch,
    1696 - 417 * swell + 164 * explode,
    -301 * off,
    19 + 71 * fall,
    0,
    roll - 3 * flinch,
    1660,
  )
  let g = group(p, 41 * off, -21 * b[0] + 18, 0, -13 + 6 * sin(s * 1.07), 1.01 + 0.058 * b[0])
  let dial = group(g, 0, 0, -163 - 2271 * shock - 10800 * S(67.8, 71.2, t), 3 * t)
  let bg = tint(C.paper, C.deep, shock)
  disc(dial, 0, 0, 0, 495, 153, bg, 96, 0.96)
  band(dial, 0, 0, 73, 509, 17, 25, tint(C.ink, tint(C.rust, C.black, explode), shock))
  cogs(dial, 0, 0, 0, 574, 64, t * 4, tint(C.ink, tint(C.rust, C.black, explode), shock), 0.9, 0.09)
  ticks(dial, 471, 82, 144, 19, 3, C.ink)
  for (let i = 0; i < 27; i++) {
    let arm = group(dial, 0, 0, 0, (360 * i) / 27)
    let r = 649 + 61 * waver(0.7 * i + s) - 22 * b[0] + shock * 311
    box(arm, 0, -r - 927, 0, i % 3 ? 7 : 19, 1858, 16, tint(C.ink, tint(C.rust, C.black, explode), shock))
    if (i % 3 === 0) needle(arm, 0, -r + 109, 0, 0, 425, C.paper)
    else bead(arm, 0, -r, 0, 15, C.gold)
  }
  if (!pieces) pieces = cells()
  for (let [j, { x, y, geo, k, dx, dy, tw }] of pieces.entries()) {
    let crack = ease(64.36 + 0.62 * abs(x / 348), 65.68, t)
    let fly = S(67.52 + 0.48 * k, 69.23 + 0.7 * k, t),
      drop = step(70.38 + k * 0.87, 73.68 + k * 0.92, t)
    let sx = x * (1 + crack * 0.055 + fly * 1.55) + dx * 427 * fly
    let sy =
      y * (1 + crack * 0.055 + fly * 1.14) +
      dy * 178 * fly -
      117 * fly +
      2784 * drop * drop -
      396 * bump(69.67, 72.48, t) * k
    let sz = -(x * x + y * y) * 0.00006 + tw * 35 * crack + (2.5 * k - 1.14) * 942 * fly + 427 * drop
    let a = group(g, sx, sy, sz, tw * (8 * crack + 165 * fly + 398 * drop), 1.005)
    a.rotation.x = dx * (0.1 * crack + fly * 4.3 + drop * 3)
    a.rotation.y = dy * (0.1 * crack + fly * 3.2 + drop * 3.9)
    object(a, geo, 0, 0, 0, 1, 1, 1, C.zero, 0, 'muscle', 0.54)
  }
  if (explode < 1) {
    const q = 1 - explode
    let hand = group(g, -100, 43, 9, 45 * sin(tau * t) + 29 * b[0] + 17 * sin(t * 6.55), q)
    rod(hand, [0, -84, 0], [0, 25, 0], 5, C.red)
    stud(hand, 0, 0, 9, 15, C.gold)
    wheel(g, 112, 33, 15, 112 * q, -69 * s, C.gold, 27)
    let f = 1 - ease(61.75, 64.3, t) + S(67.1, 68, t)
    let tool = needle(g, -100 + 822 * f, 42 - 678 * f, 25, 52, 1312)
    tool.scale.set(1.7, 1.09, 1)
  }
  const r = rand(47)
  for (let i = 0; i < 46; i++) {
    let u = r(),
      v = r(),
      j = r()
    let spin = 2 * PI * (i * 0.618),
      q = S(67.66 + j * 0.72, 69.77, t),
      a = q * (323 + u * 731)
    let o = group(
      p,
      cos(spin) * a,
      sin(spin) * a - 47 * q + fall * (1640 + 911 * j),
      (v * 2100 - 1108) * q - 97,
      113 * j + q * 220 + 43 * t,
      q,
    )
    if (q > 0.004) {
      o.rotation.x = q * spin + 0.8 * t
      o.rotation.y = q * t * j
      if (i % 4 === 0) wheel(o, 0, 0, 0, 21 + j * 34, 137 * t, C.brass, 12)
      else box(o, 0, 0, 0, 12, 15 + j * 89, 11, i % 2 ? C.ink : C.gold)
    }
  }
  motes(p, s * 1.74, 221, 3726, C.gold)
}
module.exports = { fracture }
