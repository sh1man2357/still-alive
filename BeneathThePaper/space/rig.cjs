/* Three.js builds and animates all geometry and cameras. The renderer consumes
   exact world matrices, grouping meshes by solid and print. Camera looks down
   -Z. Read back from bottom to top, so design +Y is down like the Skia plates. */
const T = require('../vendor/three.cjs'),
  fs = require('node:fs'),
  path = require('node:path')
const { sin, cos, PI, sqrt, exp, abs, atan2, hypot, min, max } = Math,
  tau = 2 * PI,
  rad = PI / 180
const C = {
  ink: 0x101e29,
  black: 0x080f19,
  deep: 0x0b1d2b,
  navy: 0x112f40,
  sea: 0x18647b,
  brass: 0xd18431,
  blue: 0x157a8c,
  teal: 0x189ba5,
  cyan: 0x68ddd3,
  mint: 0xa5ddd2,
  white: 0xfff6de,
  red: 0xf13a19,
  ruby: 0xb0291a,
  rust: 0x79231d,
  fire: 0xff7025,
  gold: 0xffb53b,
  sun: 0xffdf78,
  paper: 0xf3e7c9,
  bone: 0xd9caac,
  steel: 0x45656a,
  dim: 0x293d46,
  zero: 0xffffff,
}
const step = (a, b, t) => min(1, max(0, (t - a) / (b - a))),
  S = (a, b, t) => {
    let f = step(a, b, t)
    return f * f * (3 - 2 * f)
  }
const bump = (a, b, t) => sin(PI * step(a, b, t)) ** 2,
  mix = (a, b, t) => a + (b - a) * t,
  ease = (a, b, t) => 1 - (1 - step(a, b, t)) ** 3
const waver = (t) => sin(1.61 * t) + 0.54 * sin(t * 2.87 + 0.4) + 0.21 * sin(t * 5.09 - 1.1)
const rgb = (h) => [((h >> 16) & 255) / 255, ((h >> 8) & 255) / 255, (h & 255) / 255]
const tint = (a, b, f) =>
  rgb(a).reduce((v, c, i) => (v << 8) + Math.round(255 * mix(c, rgb(b)[i], min(1, max(0, f)))), 0)
function track(t, k) {
  const i = k.findIndex((v) => v[0] > t)
  if (i === 0 || i < 0) return k[i === 0 ? 0 : k.length - 1].slice(1)
  let a = k[max(0, i - 2)],
    b = k[i - 1],
    c = k[i],
    d = k[min(k.length - 1, i + 1)]
  let dt = c[0] - b[0],
    u = (t - b[0]) / dt
  return b
    .map((v, j) => {
      let m = ((c[j] - a[j]) * dt) / (c[0] - a[0]),
        n = ((d[j] - v) * dt) / (d[0] - b[0])
      if (a[j] === v || v === c[j]) m = 0
      if (c[j] === d[j] || v === c[j]) n = 0
      return mix(v, c[j], u * u * (3 - 2 * u)) + u * (1 - u) * ((1 - u) * m - u * n)
    })
    .slice(1)
}
function rand(seed = 19) {
  return () => (seed = (Math.imul(1664525, seed) + 1013904223) >>> 0) / 4294967296
}
const shapes = new Map(),
  mats = new Map()
function solid(key, fn) {
  if (!shapes.has(key)) shapes.set(key, fn())
  return shapes.get(key)
}
function group(p, x = 0, y = 0, z = 0, a = 0, size = 1) {
  let g = new T.Group()
  g.position.set(x, y, z)
  g.rotation.order = 'ZYX'
  g.rotation.z = a * rad
  g.scale.setScalar(size)
  p.add(g)
  return g
}
function object(p, shape, x, y, z, w, h, d, c, a = 0, texture = '', glow = 0) {
  if (abs(w * h * d) < 0.000001) return
  let key = c + ':' + texture + ':' + glow
  if (!mats.has(key)) {
    let material = new T.MeshBasicMaterial({ side: T.DoubleSide })
    material.userData = { texture, colour: [...rgb(c), glow] }
    mats.set(key, material)
  }
  let o = new T.Mesh(shape, mats.get(key))
  o.position.set(x, y, z)
  o.rotation.order = 'ZYX'
  o.rotation.z = a * rad
  o.scale.set(w, h, d)
  p.add(o)
  return o
}
const box = (p, x, y, z, w, h, d, c, a = 0, f = 0) =>
  object(
    p,
    solid('cube', () => new T.BoxGeometry(1, 1, 1)),
    x,
    y,
    z,
    w,
    h,
    d,
    c,
    a,
    '',
    f,
  )
function panel(p, tex, x, y, z, w, h, c = C.zero, a = 0, lit = 0.82) {
  return object(
    p,
    solid('flat', () => new T.PlaneGeometry(1, 1)),
    x,
    y,
    z,
    w,
    h,
    1,
    c,
    a,
    tex,
    lit,
  )
}
function band(p, x, y, z, r, wide, d, col, angle = 0, n = 80, f = 0) {
  const ratio = Math.round(max(0, 1 - wide / r) * 300) / 300
  if (!(r > 0.01) || !(wide > 0.001)) return
  const geo = solid('c' + ratio + ':' + n, () => {
    if (!ratio) return new T.CylinderGeometry(1, 1, 1, n).rotateX(PI / 2)
    const s = new T.Shape()
    s.absarc(0, 0, 1, 0, tau, false)
    const hole = new T.Path()
    hole.absarc(0, 0, ratio, 0, tau, true)
    s.holes.push(hole)
    return new T.ExtrudeGeometry(s, {
      depth: 1,
      bevelEnabled: false,
      curveSegments: Math.ceil(n * 0.5),
    }).translate(0, 0, -0.5)
  })
  return object(p, geo, x, y, z, r, r, d, col, angle, '', f)
}
const disc = (p, x, y, z, r, d, col, n = 40, f = 0) => band(p, x, y, z, r, r, d, col, 0, n, f)
function bead(p, x, y, z, r, col, sy = 1, sz = 1) {
  return object(
    p,
    solid('sphere', () => new T.SphereGeometry(1, 18, 12)),
    x,
    y,
    z,
    r,
    r * sy,
    r * sz,
    col,
  )
}
function bar(p, x, y, z, u, v, w, d, col, lit = 0) {
  return box(
    p,
    (x + u) / 2,
    (y + v) / 2,
    z,
    hypot(u - x, v - y),
    w,
    d,
    col,
    atan2(v - y, u - x) / rad,
    lit,
  )
}
function rod(p, a, b, r, col, n = 10) {
  let d = new T.Vector3(...b).sub(new T.Vector3(...a)),
    s = d.length()
  if (s < 0.0001) return
  let v = new T.Vector3(...a).addScaledVector(d, 0.5)
  let o = object(
    p,
    solid('beam' + n, () => new T.CylinderGeometry(1, 1, 1, n)),
    v.x,
    v.y,
    v.z,
    r,
    s,
    r,
    col,
  )
  if (o) o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize())
}
function cogs(p, x, y, z, r, n, a, col, inner = 0.75, thick = 0.105) {
  let g = solid('tooth' + n + ':' + inner, () => {
    let sh = new T.Shape(),
      h = new T.Path(),
      rr = 1 - min(0.16, 3.1 / n)
    for (let j = 0; j < n; j++)
      for (let [q, rt] of [
        [0, rr],
        [0.17, rr],
        [0.23, 1],
        [0.61, 1],
        [0.69, rr],
      ]) {
        let t = ((j + q) * tau) / n
        sh[j || q ? 'lineTo' : 'moveTo'](cos(t) * rt, sin(t) * rt)
      }
    sh.closePath()
    if (inner > 0) {
      h.absarc(0, 0, inner, 0, tau, true)
      sh.holes.push(h)
    }
    return new T.ExtrudeGeometry(sh, {
      depth: 1,
      curveSegments: Math.max(n, 18),
      bevelEnabled: false,
    }).translate(0, 0, -0.5)
  })
  return object(p, g, x, y, z, r, r, r * thick, col, a)
}
function stud(p, x, y, z, r, c = C.gold) {
  disc(p, x, y, z, r, r * 0.34, C.black, 16)
  disc(p, x, y, z + r * 0.23, r * 0.76, r * 0.23, c, 16)
  box(p, x, y, z + r * 0.37, 1.02 * r, 0.17 * r, 0.5, C.black, 37)
}
function ticks(p, r, z, n, length, w, col, a = 0, maj = 5, hi = 1.9) {
  for (let i = 0; i < n; i++) {
    let v = (tau * i) / n + a * rad,
      l = length * (i % maj ? 1 : hi)
    box(p, cos(v) * (r - l * 0.5), sin(v) * (r - l * 0.5), z, l, w, 1.2, col, v / rad, 0.72)
  }
}
function camera(world, x, y, z, u = 0, v = 0, w = 0, roll = 0, focal = 1580, far = 58000) {
  let cam = world.cam
  cam.fov = (2 * Math.atan(540 / focal)) / rad
  cam.far = far
  cam.updateProjectionMatrix()
  cam.position.set(x, y, z)
  cam.lookAt(u, v, w)
  cam.rotateZ(roll * rad)
  cam.updateMatrixWorld()
  world.vp.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)
  return cam
}
function make(t, bands) {
  const w = {
    t,
    b: bands,
    scene: new T.Scene(),
    cam: new T.PerspectiveCamera(40, 16 / 9, 8, 58000),
    vp: new T.Matrix4(),
    sky: C.black,
    air: 0,
    mode: 0,
    fade: 1,
  }
  camera(w, 0, 0, 1580)
  return w
}
function bake(folder) {
  const cuts = require('./cuts.json'),
    direct = require('./stage.cjs')
  const file = fs.openSync(path.join(folder, 'pack.bin'), 'w'),
    index = { models: {}, frames: [] }
  let addr = 0
  function put(obj) {
    let loc = addr
    fs.writeSync(file, obj)
    addr += obj.byteLength
    return loc
  }
  const fr = new T.Frustum()
  for (let [t, ...bands] of JSON.parse(fs.readFileSync(0, 'utf8'))) {
    let take = cuts.find((r) => r[0] <= t && t < r[1])
    if (!take) {
      index.frames.push(null)
      continue
    }
    const w = make(t, bands)
    direct[take[2]](w, t - take[0])
    let batches = new Map()
    w.scene.updateMatrixWorld()
    fr.setFromProjectionMatrix(w.vp)
    w.scene.traverseVisible((o) => {
      if (!o.isMesh || !fr.intersectsObject(o)) return
      let { colour, texture } = o.material.userData,
        id = o.geometry.id,
        key = id + ':' + texture
      if (!batches.has(key)) batches.set(key, [id, texture, []])
      batches
        .get(key)[2]
        .push(
          ...o.matrixWorld.elements,
          colour[0],
          colour[1],
          colour[2],
          colour[3] + (o.userData.through ? 2 : 0),
        )
    })
    const packets = []
    for (let [id, tex, raw] of batches.values())
      packets.push([id, tex, put(new Float32Array(raw)), raw.length / 20])
    const eye = w.cam.position.toArray()
    const optics = [w.lux ?? 0.34, w.heat ?? 0, w.focus ?? 0, w.exposure ?? 1]
    index.frames.push([w.vp.elements, rgb(w.sky), w.air, w.mode, w.fade, packets, eye, optics, t])
  }
  for (const g of shapes.values()) {
    let v = g.attributes.position,
      n = g.attributes.normal,
      uv = g.attributes.uv,
      fa = new Float32Array(v.count * 8)
    for (let i = 0; i < v.count; i++)
      fa.set(
        [v.getX(i), v.getY(i), v.getZ(i), n.getX(i), n.getY(i), n.getZ(i), uv.getX(i), uv.getY(i)],
        i * 8,
      )
    const ix = new Uint32Array(g.index ? g.index.array : Array.from({ length: v.count }, (_, i) => i))
    index.models[g.id] = [put(fa), fa.byteLength, put(ix), ix.byteLength]
  }
  fs.closeSync(file)
  fs.writeFileSync(path.join(folder, 'pack.json'), JSON.stringify(index))
}
module.exports = {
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
}
if (require.main === module) bake(process.argv[2])
