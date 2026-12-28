---
name: threejs-3d-scene
description: Build code-only 3D scenes with three.js — scene, camera, lighting, materials, animation loop, and frame/video export. Use for any three.js, WebGL, or browser 3D scene task.
---

# three.js 3D Scene

## Rules (in order)

1. **Lights first, or the render is black.** `MeshStandardMaterial` shows
   nothing without lights. Minimum rig: hemisphere light (sky/ground fill)
   + one directional key light with shadows.
2. **Camera framing before detail.** Set `fov` 40–50 for product/hero
   shots, position the camera, `camera.lookAt(target)`, then build.
3. **Motion by clock, not by frame.** Use `THREE.Clock` delta time so
   animation speed is identical on 60 Hz and 144 Hz screens.
4. **One renderer, one resize handler.** Update `camera.aspect` and
   `renderer.setSize` together, always.
5. **Start from the template.** Run
   `python3 scripts/scene_template.py --title "My Scene" -o scene.html`
   and edit it instead of writing boilerplate from memory.

## Scene skeleton

```js
import * as THREE from 'three';

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x101418);
scene.fog = new THREE.Fog(0x101418, 18, 40);

const camera = new THREE.PerspectiveCamera(45, innerWidth / innerHeight, 0.1, 100);
camera.position.set(6, 4, 8);
camera.lookAt(0, 1, 0);

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(innerWidth, innerHeight);
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.appendChild(renderer.domElement);

scene.add(new THREE.HemisphereLight(0xbfd9ff, 0x33261a, 0.7));
const sun = new THREE.DirectionalLight(0xffffff, 2.2);
sun.position.set(6, 10, 4);
sun.castShadow = true;
scene.add(sun);
```

## Animation loop (delta-time)

```js
const clock = new THREE.Clock();
function animate() {
  requestAnimationFrame(animate);
  const dt = clock.getDelta();
  hero.rotation.y += dt * 0.6;          // radians per second, not per frame
  hero.position.y = 1 + Math.sin(clock.elapsedTime * 2) * 0.15;
  renderer.render(scene, camera);
}
animate();
```

## Materials that read well

- Hero objects: `MeshStandardMaterial({ color, roughness: 0.35, metalness: 0.1 })`
- Ground: large plane, `roughness: 1`, `receiveShadow = true`
- Every mesh that should ground the scene: `castShadow = true`
- Emissive accents sparingly: `emissive` + `emissiveIntensity` 0.6–1.2

## Exporting video

- Quick capture: `canvas.captureStream(30)` + `MediaRecorder` (webm).
- Frame-exact: render at fixed `dt = 1/30`, save each frame with
  `renderer.domElement.toBlob()`, stitch with ffmpeg:
  `ffmpeg -framerate 30 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4`
- For frame capture set `preserveDrawingBuffer: true` on the renderer,
  or capture inside the same tick as `render()`.

## Common mistakes

- **Black scene** — standard material with no lights, or light intensity
  far too low after three.js r155 (use physically sensible values above).
- **Camera inside the object** — near plane 0.1 but camera closer than
  the object's radius; pull back and `lookAt` the subject.
- **Speed doubles on gaming monitors** — `rotation.y += 0.01` per frame.
  Always multiply by delta time.
- **Blurry on retina / slow on 4K** — pixel ratio not clamped; use
  `Math.min(devicePixelRatio, 2)`.
- **Shadows missing** — forgot one of: `renderer.shadowMap.enabled`,
  light `castShadow`, mesh `castShadow`, ground `receiveShadow`.
- **CDN version drift** — pin the three.js version in the import map;
  never use `@latest` in a deliverable.
