import { useEffect, useMemo, useState } from 'react'
import { Canvas } from '@react-three/fiber'
import { OrbitControls, Grid, Environment } from '@react-three/drei'
import * as THREE from 'three'
import { createBladeGeometry } from './geometry/bladeGeometry'
import { fakeTemperature, colormap } from './geometry/thermal'

// Blade: har vertex ka colour time ke hisaab se badalta hai
function Blade({ time, wireframe }) {
  const geometry = useMemo(() => createBladeGeometry(), [])

  useEffect(() => {
    const uv = geometry.attributes.uv
    const col = geometry.attributes.color
    for (let i = 0; i < uv.count; i++) {
      const T = fakeTemperature(uv.getX(i), uv.getY(i), time)
      const [r, g, b] = colormap(T)
      col.setXYZ(i, r, g, b)
    }
    col.needsUpdate = true
  }, [geometry, time])

  return (
    <mesh geometry={geometry} position={[0, -2, 0]}>
      <meshStandardMaterial
        vertexColors
        wireframe={wireframe}
        metalness={0.2}
        roughness={0.5}
        side={THREE.DoubleSide}
      />
    </mesh>
  )
}

// Platform aur fir-tree root (blade ke neeche ka hissa)
function Root() {
  const parts = [
    [2.0, 0.12, 1.5, -2.06],
    [0.7, 0.2, 0.7, -2.22],
    [1.0, 0.16, 0.8, -2.4],
    [0.7, 0.16, 0.7, -2.56],
    [1.0, 0.16, 0.8, -2.72],
    [0.6, 0.14, 0.6, -2.87],
  ]
  return parts.map(([w, h, d, y], i) => (
    <mesh key={i} position={[0.24, y, 0]}>
      <boxGeometry args={[w, h, d]} />
      <meshStandardMaterial color="#8a93a6" metalness={0.7} roughness={0.4} />
    </mesh>
  ))
}

function CollocationPoints() {
  const [geo, setGeo] = useState(null)

  useEffect(() => {
    fetch('/collocation.json')
      .then(r => r.json())
      .then(d => {
        const g = new THREE.BufferGeometry()
        g.setAttribute('position', new THREE.Float32BufferAttribute(d.interior.flat(), 3))
        setGeo(g)
      })
  }, [])

  if (!geo) return null
  return (
    <points geometry={geo} position={[0, -2, 0]}>
      <pointsMaterial size={0.025} color="#ffd166" />
    </points>
  )
}

export default function App() {
  const [time, setTime] = useState(6)
  const [wireframe, setWireframe] = useState(false)
  const [showPoints, setShowPoints] = useState(false)

  return (
    <>
      <div style={{
        position: 'absolute', zIndex: 1, left: 16, right: 16, bottom: 16,
        color: 'white', fontFamily: 'sans-serif',
        display: 'flex', alignItems: 'center', gap: 12,
      }}>

        <button onClick={() => setWireframe(w => !w)}>
          {wireframe ? 'Solid' : 'Show mesh'}
        </button>

        <button onClick={() => setShowPoints(p => !p)}>
          {showPoints ? 'Hide points' : 'Show points'}
        </button>

        <span>Time: {time.toFixed(1)} s</span>
        <input
          type="range" min="0" max="10" step="0.1" value={time}
          onChange={e => setTime(parseFloat(e.target.value))}
          style={{ flex: 1 }}
        />

        <span style={{
          width: 120, height: 12, borderRadius: 6,
          background: 'linear-gradient(to right, blue, cyan, lime, yellow, red)',
        }} />

        <span>cold → hot</span>
      </div>

      <Canvas camera={{ position: [4, 1, 5], fov: 45 }}>
        <ambientLight intensity={0.6} />
        <directionalLight position={[5, 8, 5]} intensity={1} />
        <Environment preset="city" />
        <Blade time={time} wireframe={wireframe} />
        <Root />
        {showPoints && <CollocationPoints />} 
        <Grid position={[0, -3.1, 0]} args={[20, 20]} infiniteGrid />
        <OrbitControls makeDefault target={[0, 0, 0]} />
      </Canvas>
    </>
  )
}