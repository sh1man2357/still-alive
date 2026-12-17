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

// Cast our Skia sorts as bevelled solids. Sort by area because the counter
// of a capital A need not come after its exterior on an even-odd outline.
let sorts
function compose(id) {
  if (!sorts) {
    const fs = require('node:fs'),
      path = require('node:path')
    sorts = JSON.parse(fs.readFileSync(path.join(process.argv[2], 'types.json'), 'utf8'))
  }
  return sorts[1][id]
}
function slug(g, ch, ox, oy, z, c, bevel = 2.1, d = 36, lit = 0.12) {
  if (ch === ' ') return
  const shape = solid('cast' + ch + bevel, () => {
    let paths = [],
      x
    for (let [k, ...q] of sorts[0][ch]) {
      if (k === 0) {
        x = new T.Shape()
        x.moveTo(...q)
        paths.push(x)
      } else if (k === 1) x.lineTo(...q)
      else if (k === 2 || k === 3) x.quadraticCurveTo(...q)
      else if (k === 4) x.bezierCurveTo(...q)
      else x.closePath()
    }
    let ar = (p) => abs(T.ShapeUtils.area(p.getPoints(9)))
    paths.sort((a, b) => ar(b) - ar(a))
    const main = paths.shift()
    for (const p of paths) main.holes.push(p)
    return new T.ExtrudeGeometry(main, {
      depth: 36,
      curveSegments: 8,
      bevelEnabled: bevel > 0,
      bevelSegments: 3,
      bevelSize: bevel,
      bevelThickness: bevel,
    })
  })
  return object(g, shape, ox, oy, z, 1, 1, d / 36, c, 0, '', lit)
}
module.exports = { compose, slug }
