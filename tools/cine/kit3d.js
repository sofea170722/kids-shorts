// 3D kit for KidsStories4u: soft toy-like look, Ollie the Octopus in 3D, sky, sea, clouds, light waves.
// Everything must be a pure function of time t (no Math.random at update time) so frames can be rendered in any order.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { THREE };
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const io = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const back = x => { x = clamp(x); const c = 1.70158; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
export const lerp = (a, b, k) => a + (b - a) * k;
export const pop = (t, t0, d = 0.45) => t < t0 ? 0.0001 : Math.max(0.0001, back((t - t0) / d));
export function rng(seed) { let s = seed; return () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; }; }
export const mat = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.42, metalness: 0, envMapIntensity: 0.38, ...o });
export const glow = (color, k = 1) => new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: k, roughness: 0.5 });
export function ball(r, m, seg = 32) { const b = new THREE.Mesh(new THREE.SphereGeometry(r, seg, Math.round(seg * 0.7)), m); b.castShadow = true; b.receiveShadow = true; return b; }

export function makeStage(canvas, w, h) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(w, h, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
  const camera = new THREE.PerspectiveCamera(35, w / h, 0.1, 300);
  const hemi = new THREE.HemisphereLight('#ffffff', '#8fb4e8', 0.75); scene.add(hemi);
  const key = new THREE.DirectionalLight('#fff3dc', 1.65); key.position.set(4, 8, 7); key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024); key.shadow.radius = 5; key.shadow.normalBias = 0.04;
  Object.assign(key.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 1, far: 30 }); scene.add(key);
  // sky dome: vertical gradient, setSky(top, bottom[, top2, bottom2, k]) blends two skies
  const u = { a: { value: new THREE.Color() }, b: { value: new THREE.Color() } };
  const dome = new THREE.Mesh(new THREE.SphereGeometry(140, 32, 24), new THREE.ShaderMaterial({ uniforms: u, side: THREE.BackSide, depthWrite: false,
    vertexShader: 'varying float h; void main(){ h = normalize(position).y; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'uniform vec3 a; uniform vec3 b; varying float h; void main(){ gl_FragColor = vec4(mix(b,a,smoothstep(-0.02,0.38,h)),1.); \n#include <colorspace_fragment>\n }' }));
  scene.add(dome); scene.fog = new THREE.Fog('#ffffff', 22, 75);
  const setSky = (top, bot, top2 = top, bot2 = bot, k = 0) => {
    u.a.value.set(top).lerp(new THREE.Color(top2), k); u.b.value.set(bot).lerp(new THREE.Color(bot2), k); scene.fog.color.copy(u.b.value); };
  const look = (px, py, pz, tx, ty, tz) => { camera.position.set(px, py, pz); camera.lookAt(tx, ty, tz); };
  return { renderer, scene, camera, hemi, key, setSky, look };
}

// Tapered tube that follows fn(f) for f in 0..1; call update(fn, radiusFn) each frame.
export class Tube {
  constructor(m, seg = 28, rad = 14) {
    this.seg = seg; this.rad = rad; const g = this.g = new THREE.BufferGeometry(); const n = (seg + 1) * rad;
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(n * 3), 3));
    const ix = []; for (let i = 0; i < seg; i++) for (let j = 0; j < rad; j++) { const a = i * rad + j, b = i * rad + (j + 1) % rad; ix.push(a, b, a + rad, b, b + rad, a + rad); }
    g.setIndex(ix); this.mesh = new THREE.Mesh(g, m); this.mesh.castShadow = this.mesh.receiveShadow = true; this.mesh.frustumCulled = false;
  }
  update(fn, rf) {
    const P = this.g.attributes.position, N = this.g.attributes.normal, pts = [];
    for (let i = 0; i <= this.seg; i++) pts.push(fn(i / this.seg));
    let nrm = V(0.13, 0.2, 1);
    for (let i = 0; i <= this.seg; i++) {
      const T = pts[Math.min(i + 1, this.seg)].clone().sub(pts[Math.max(i - 1, 0)]).normalize();
      nrm = nrm.sub(T.clone().multiplyScalar(nrm.dot(T))).normalize(); const B = T.clone().cross(nrm), r = rf(i / this.seg);
      for (let j = 0; j < this.rad; j++) { const a = j / this.rad * 2 * Math.PI, d = nrm.clone().multiplyScalar(Math.cos(a)).addScaledVector(B, Math.sin(a)), k = i * this.rad + j;
        P.setXYZ(k, pts[i].x + d.x * r, pts[i].y + d.y * r, pts[i].z + d.z * r); N.setXYZ(k, d.x, d.y, d.z); }
    }
    P.needsUpdate = N.needsUpdate = true;
  }
}

const bez = (a, b, c, d, f) => { const g = 1 - f; return a.clone().multiplyScalar(g * g * g).addScaledVector(b, 3 * g * g * f).addScaledVector(c, 3 * g * f * f).addScaledVector(d, f * f * f); };
// Ollie the Octopus. update(t, {raiseL, raiseR (0..1 lift a tentacle), happy (0..1), look:[x,y], glasses (0..1), helmet})
// Head radius ~1, centred on the origin; tentacles spread to about 2.0 and rest at y = -1.35.
export class Ollie {
  constructor() {
    const g = this.group = new THREE.Group(), body = this.body = mat('#9a50f5', { roughness: 0.34 }), dark = mat('#7d3fd6');
    const hg = new THREE.SphereGeometry(1, 56, 40), p = hg.attributes.position;
    for (let i = 0; i < p.count; i++) { const y = p.getY(i), k = y > 0 ? 1 + 0.07 * y : 1 - 0.16 * y * y; p.setXYZ(i, p.getX(i) * k, y * 1.14, p.getZ(i) * k); }
    hg.computeVertexNormals(); this.head = new THREE.Group(); g.add(this.head);
    const h = new THREE.Mesh(hg, body); h.castShadow = h.receiveShadow = true; this.head.add(h);
    const on = (x, y, out = 1) => { const yy = y / 1.14, k = y > 0 ? 1 + 0.07 * yy : 1 - 0.16 * yy * yy, r2 = 1 - yy * yy - (x / k) ** 2; return V(x, y, Math.sqrt(Math.max(0, r2)) * k * out); };
    for (const [x, y, r] of [[-0.5, 0.62, 0.13], [-0.28, 0.86, 0.08], [0.55, 0.55, 0.1], [0.38, 0.83, 0.065]]) { const s = ball(r, dark, 20), q = on(x, y); s.position.copy(q); s.scale.z = 0.25; s.lookAt(q.clone().multiplyScalar(3)); s.castShadow = false; this.head.add(s); }
    this.eyes = [];
    for (const sx of [-1, 1]) {
      const e = new THREE.Group(); e.position.copy(on(sx * 0.37, 0.06, 0.93)); const w = ball(0.29, mat('#ffffff', { roughness: 0.15 })); w.scale.z = 0.62; w.castShadow = false;
      const pu = new THREE.Group(), b = ball(0.17, mat('#1b1230', { roughness: 0.08 })); b.scale.z = 0.45; b.castShadow = false;
      const s1 = ball(0.055, glow('#ffffff'), 14), s2 = ball(0.028, glow('#ffffff'), 12); s1.position.set(-0.055, 0.065, 0.075); s2.position.set(0.055, -0.05, 0.075);
      pu.add(b, s1, s2); pu.position.z = 0.135; e.add(w, pu); this.head.add(e); this.eyes.push([e, pu]);
      const c = ball(0.13, mat('#ff7fb0', { roughness: 0.8 }), 20), q = on(sx * 0.68, -0.27, 0.99); c.position.copy(q); c.lookAt(q.clone().multiplyScalar(3)); c.scale.set(1.2, 0.75, 0.2); c.castShadow = false; this.head.add(c);
    }
    const mm = mat('#4a1440');
    this.smile = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.035, 12, 28, Math.PI * 0.8), mm); this.smile.rotation.z = Math.PI * 1.1; this.smile.position.copy(on(0, -0.24)).add(V(0, 0.03, 0.03)); this.head.add(this.smile);
    this.open = new THREE.Group(); const mo = ball(0.17, mm, 24); mo.scale.set(1.1, 0.95, 0.3); const to = ball(0.1, mat('#ff6b8f'), 20); to.position.set(0, -0.07, 0.035); to.scale.set(1.1, 0.6, 0.3); this.open.add(mo, to); this.open.position.copy(on(0, -0.36)); this.head.add(this.open);
    this.arms = []; const suck = mat('#ffc4ee');
    for (let i = 0; i < 8; i++) { const T = new Tube(body); g.add(T.mesh); const sk = []; for (let k = 0; k < 6; k++) { const s = ball(0.075 - k * 0.007, suck, 14); s.castShadow = false; g.add(s); sk.push(s); } this.arms.push({ T, sk, a: (i + 0.5) / 8 * 2 * Math.PI }); }
    // props
    this.gl = new THREE.Group(); const lens = mat('#15101f', { roughness: 0.08, envMapIntensity: 1.3 }), fr = mat('#ffcf33');
    for (const sx of [-1, 1]) { const l = ball(0.31, lens); l.scale.set(1.1, 0.95, 0.25); l.position.x = sx * 0.38; const r = new THREE.Mesh(new THREE.TorusGeometry(0.31, 0.045, 12, 36), fr); r.scale.set(1.1, 0.95, 1); r.position.x = sx * 0.38; this.gl.add(l, r); }
    const br = new THREE.Mesh(new THREE.CapsuleGeometry(0.04, 0.12, 6, 12), fr); br.rotation.z = Math.PI / 2; this.gl.add(br); this.head.add(this.gl);
    this.helmet = new THREE.Mesh(new THREE.SphereGeometry(1.5, 48, 32), new THREE.MeshStandardMaterial({ color: '#cfeaff', transparent: true, opacity: 0.2, roughness: 0.03, envMapIntensity: 2, depthWrite: false }));
    const rim = new THREE.Mesh(new THREE.TorusGeometry(1.12, 0.12, 16, 48), mat('#f4f6fa')); rim.rotation.x = Math.PI / 2; rim.position.y = -1.0; this.helmet.add(rim); this.head.add(this.helmet);
  }
  update(t, o = {}) {
    const br = 1 + 0.018 * Math.sin(t * 3); this.head.scale.set(1 / Math.sqrt(br), br, 1 / Math.sqrt(br)); this.head.rotation.z = (o.tilt ?? 0) + 0.035 * Math.sin(t * 1.7);
    const bl = (t % 3.3) < 0.13 ? 0.08 : 1, lk = o.look ?? [0, 0]; for (const [e, pu] of this.eyes) { e.scale.y = bl; pu.position.x = lk[0] * 0.09; pu.position.y = lk[1] * 0.09; }
    const talk = o.happy ?? 0; this.smile.visible = talk < 0.05; this.open.visible = talk >= 0.05; this.open.scale.set(1, 0.35 + 0.65 * talk, 1);
    const g = o.glasses ?? -1; this.gl.visible = g >= 0; this.gl.position.set(0, lerp(2.6, 0.08, clamp(g)), 1.12); this.helmet.visible = !!o.helmet;
    this.arms.forEach(({ T, sk, a }, i) => {
      const sx = Math.sin(a), cz = Math.cos(a), w = Math.sin(t * 2.2 + i * 1.3) * 0.12;
      const p0 = V(sx * 0.5, -0.66, cz * 0.5), p1 = V(sx * 1.35, -0.12 + w * 0.5, cz * 1.35), p2 = V(sx * 1.85, -0.75, cz * 1.85), p3 = V(sx * 2.0 + w * 0.6 * cz, -1.2 + w * 0.7, cz * 2.0 - w * 0.6 * sx);
      const up = i === 6 ? (o.raiseL ?? 0) : i === 1 ? (o.raiseR ?? 0) : 0, s = i === 6 ? -1 : 1;
      if (up) { const q = Math.sin(t * 9) * 0.1 * up; p0.lerp(V(s * 0.72, -0.6, 0.35), up); p1.lerp(V(s * 1.75, -0.9, 0.6), up); p2.lerp(V(s * 1.75, 0.4, 0.7), up); p3.lerp(V(s * (1.45 + q), 1.45, 0.8), up); if (i === 6) this.tipL = p3.clone(); }
      const fn = f => bez(p0, p1, p2, p3, f), rf = f => lerp(0.29, 0.1, Math.pow(f, 0.85)) * (f > 0.94 ? Math.sqrt(Math.max(0.02, 1 - ((f - 0.94) / 0.06) ** 2)) : 1);
      T.update(fn, rf);
      sk.forEach((m, k) => { const f = 0.42 + k * 0.095, c = fn(f), tan = fn(f + 0.02).sub(fn(f - 0.02)).normalize(), side = up > 0.5 ? V(0, 0, 1) : V(sx * 0.4, 1, cz * 0.4 + 0.5); side.addScaledVector(tan, -side.dot(tan)).normalize(); m.position.copy(c.addScaledVector(side, rf(f) * 0.88)); });
    });
  }
}

export function cloud(s = 1) {
  const g = new THREE.Group(), m = mat('#ffffff', { roughness: 0.95, emissive: '#cfe2ff', emissiveIntensity: 0.28 });
  for (const [x, y, z, r] of [[-1, 0, 0, 0.6], [-0.35, 0.35, 0.1, 0.8], [0.5, 0.25, -0.05, 0.72], [1.1, -0.02, 0.1, 0.5], [0.1, -0.12, 0.35, 0.7]]) { const b = ball(r, m, 26); b.position.set(x, y, z); b.castShadow = false; g.add(b); }
  g.scale.setScalar(s); g.material = m; return g;
}
export class Sea {
  constructor(color = '#1f86e8') { this.g = new THREE.PlaneGeometry(90, 90, 130, 130); this.g.rotateX(-Math.PI / 2); this.base = this.g.attributes.position.array.slice(); this.m = mat(color, { roughness: 0.22, envMapIntensity: 0.7 }); this.mesh = new THREE.Mesh(this.g, this.m); this.mesh.receiveShadow = true; }
  h(x, z, t) { return 0.1 * Math.sin(x * 0.9 + t * 1.6) + 0.08 * Math.sin(z * 1.1 - t * 1.3 + x * 0.4) + 0.04 * Math.sin((x + z) * 2.1 + t * 2.4); }
  update(t) { const p = this.g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, this.h(this.base[i * 3], this.base[i * 3 + 2], t)); p.needsUpdate = true; this.g.computeVertexNormals(); }
}
export function lifebuoy() { const g = new THREE.Group(), c = [mat('#ff4b55'), mat('#ffffff')]; for (let i = 0; i < 8; i++) { const m = new THREE.Mesh(new THREE.TorusGeometry(1.2, 0.33, 22, 16, Math.PI / 4), c[i % 2]); m.rotation.set(Math.PI / 2, 0, i * Math.PI / 4); m.castShadow = m.receiveShadow = true; g.add(m); } return g; }
export function sun(r = 0.8, color = '#ffd93b') { const g = new THREE.Group(), c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), gr = x.createRadialGradient(64, 64, 10, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,.9)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128);
  g.core = ball(r, glow(color, 0.75)); g.core.castShadow = false; g.halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), color, transparent: true, opacity: 0.6, depthWrite: false })); g.halo.scale.setScalar(r * 5); g.add(g.halo, g.core); return g; }
// Wiggly light wave on a polyline (array of Vector3) between arc lengths s0..s1.
export class LightWave {
  constructor(color, r = 0.06, seg = 150) { this.T = new Tube(glow(color, 0.55), seg, 8); this.mesh = this.T.mesh; this.r = r; }
  update(pts, s0, s1, period, amp) {
    const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + pts[i].distanceTo(pts[i - 1])); const tot = L[L.length - 1]; s0 = clamp(s0, 0, tot); s1 = clamp(s1, 0, tot);
    this.mesh.visible = s1 - s0 > 0.05; if (!this.mesh.visible) return;
    this.T.update(f => { const s = lerp(s0, s1, f); let i = 1; while (i < pts.length - 1 && s > L[i]) i++; const k = (s - L[i - 1]) / (L[i] - L[i - 1]), d = pts[i].clone().sub(pts[i - 1]).normalize(), n = V(-d.y, d.x, 0).normalize(); return pts[i - 1].clone().lerp(pts[i], k).addScaledVector(n, amp * Math.sin(2 * Math.PI * s / period)); }, () => this.r);
  }
}
