
export function fakeTemperature(chordFrac, spanFrac, t) {
  const d = Math.hypot((1 - spanFrac) * 0.9, chordFrac * 0.7)
  const front = 0.1 + 1.3 * (t / 10)
  const T = 1 - d / front
  return Math.min(1, Math.max(0.03, T))
}

// Blue -> cyan -> green -> yellow -> red
const STOPS = [
  [0.0, [0, 0, 1]],
  [0.25, [0, 1, 1]],
  [0.5, [0, 1, 0]],
  [0.75, [1, 1, 0]],
  [1.0, [1, 0, 0]],
]

export function colormap(v) {
  for (let i = 1; i < STOPS.length; i++) {
    if (v <= STOPS[i][0]) {
      const [t0, c0] = STOPS[i - 1], [t1, c1] = STOPS[i]
      const k = (v - t0) / (t1 - t0)
      return [
        c0[0] + (c1[0] - c0[0]) * k,
        c0[1] + (c1[1] - c0[1]) * k,
        c0[2] + (c1[2] - c0[2]) * k,
      ]
    }
  }
  return STOPS[STOPS.length - 1][1]
}

// Fake temperature se colour (jab predictions.json na ho)
export function paintBlade(geometry, time) {
  const uv = geometry.attributes.uv
  const col = geometry.attributes.color
  for (let i = 0; i < uv.count; i++) {
    const T = fakeTemperature(uv.getX(i), uv.getY(i), time)
    const [r, g, b] = colormap(T)
    col.setXYZ(i, r, g, b)
  }
  col.needsUpdate = true
}

// predictions.json se colour (PINN ya dummy data)
export function paintFromPrediction(geometry, data, time) {
  const col = geometry.attributes.color
  const { times, T } = data

  // time ke dono taraf ke time-steps dhundo
  const k = Math.min(
    times.length - 2,
    Math.max(0, Math.floor((time / 10) * (times.length - 1)))
  )
  // dono ke beech kitna aage hain (0 se 1)
  const f = (time - times[k]) / (times[k + 1] - times[k])

  for (let i = 0; i < col.count; i++) {
    const v = T[k][i] + (T[k + 1][i] - T[k][i]) * f
    const [r, g, b] = colormap(Math.min(1, Math.max(0, v)))
    col.setXYZ(i, r, g, b)
  }
  col.needsUpdate = true
}