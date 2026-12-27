import * as THREE from 'three'

export function exportVertices() {
  const g = createBladeGeometry()
  const p = g.attributes.position.array
  const points = []
  for (let i = 0; i < p.length; i += 3) {
    points.push([+p[i].toFixed(4), +p[i + 1].toFixed(4), +p[i + 2].toFixed(4)])
  }
  const blob = new Blob([JSON.stringify(points)], { type: 'application/json' })
  const a = document.createElement('a')
  a.href = URL.createObjectURL(blob)
  a.download = 'blade_vertices.json'
  a.click()
}

export function createBladeGeometry({
  span = 4, rootChord = 1.2, tipChord = 0.6,
  twistDeg = 35, thickness = 0.12, camber = 0.06,
  sweep = 0.5, lean = 0.35,
  nChord = 40, nSpan = 60,
} = {}) {

  const ring = []
  const pt = (i, sign) => {
    const x = 0.5 * (1 - Math.cos((Math.PI * i) / nChord))
    const yt = 5 * thickness * (0.2969 * Math.sqrt(x) - 0.126 * x
      - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1015 * x ** 4)
    const yc = 4 * camber * x * (1 - x)
    return [x, yc + sign * yt]
  }
  for (let i = 0; i <= nChord; i++) ring.push(pt(i, +1))
  for (let i = nChord - 1; i >= 1; i--) ring.push(pt(i, -1))
  const R = ring.length


  const positions = [], colors = [], uvs = [], indices = []
  for (let j = 0; j <= nSpan; j++) {
    const s = j / nSpan
    const chord = THREE.MathUtils.lerp(rootChord, tipChord, s)
    const twist = -THREE.MathUtils.degToRad(twistDeg) * s
    const c = Math.cos(twist), sn = Math.sin(twist)
    for (const [x, y] of ring) {
      const px = (x - 0.3) * chord
      const pz = y * chord
      positions.push(
        px * c - pz * sn + sweep * s * s,
        s * span,
        px * sn + pz * c + lean * s * s
      )
      colors.push(0, 0, 1)
      uvs.push(x, s)
    }
  }


  for (let j = 0; j < nSpan; j++) {
    for (let i = 0; i < R; i++) {
      const a = j * R + i, b = j * R + ((i + 1) % R)
      const c2 = a + R, d = b + R
      indices.push(a, c2, b, b, c2, d)
    }
  }

  const g = new THREE.BufferGeometry()
  g.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3))
  g.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3))
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2))
  g.setIndex(indices)
  g.computeVertexNormals()
  return g
}