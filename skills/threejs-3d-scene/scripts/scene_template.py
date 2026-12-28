#!/usr/bin/env python3
"""Generate a starter three.js scene HTML file (lights, camera, ground, hero).

Usage:
    python3 scene_template.py --title "Product Shot" -o scene.html
    python3 scene_template.py --color 0xff5533 --background 0x101418
"""
import argparse

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>html,body{{margin:0;height:100%;overflow:hidden;background:{bg_css}}}</style>
<script type="importmap">
{{"imports":{{"three":"https://unpkg.com/three@0.160.0/build/three.module.js"}}}}
</script>
</head>
<body>
<script type="module">
import * as THREE from 'three';

const scene = new THREE.Scene();
scene.background = new THREE.Color({background});
scene.fog = new THREE.Fog({background}, 18, 40);

const camera = new THREE.PerspectiveCamera(45, innerWidth / innerHeight, 0.1, 100);
camera.position.set(6, 4, 8);
camera.lookAt(0, 1, 0);

const renderer = new THREE.WebGLRenderer({{ antialias: true }});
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

const ground = new THREE.Mesh(
  new THREE.PlaneGeometry(60, 60),
  new THREE.MeshStandardMaterial({{ color: 0x2a2f36, roughness: 1 }})
);
ground.rotation.x = -Math.PI / 2;
ground.receiveShadow = true;
scene.add(ground);

const hero = new THREE.Mesh(
  new THREE.IcosahedronGeometry(1.2, 0),
  new THREE.MeshStandardMaterial({{ color: {color}, roughness: 0.35, metalness: 0.1, flatShading: true }})
);
hero.position.y = 1.4;
hero.castShadow = true;
scene.add(hero);

addEventListener('resize', () => {{
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
}});

const clock = new THREE.Clock();
function animate() {{
  requestAnimationFrame(animate);
  const dt = clock.getDelta();
  hero.rotation.y += dt * 0.6;
  hero.position.y = 1.4 + Math.sin(clock.elapsedTime * 2) * 0.15;
  renderer.render(scene, camera);
}}
animate();
</script>
</body>
</html>
"""


def render(title="3D Scene", color="0x3fa7ff", background="0x101418"):
    bg_css = "#" + background.lower().replace("0x", "").rjust(6, "0")
    return TEMPLATE.format(title=title, color=color, background=background, bg_css=bg_css)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--title", default="3D Scene")
    ap.add_argument("--color", default="0x3fa7ff", help="hero color, e.g. 0xff5533")
    ap.add_argument("--background", default="0x101418")
    ap.add_argument("-o", "--output", help="write to file instead of stdout")
    a = ap.parse_args()
    html = render(a.title, a.color, a.background)
    if a.output:
        open(a.output, "w").write(html)
        print(f"wrote {a.output} ({len(html)} bytes)")
    else:
        print(html)


if __name__ == "__main__":
    main()
