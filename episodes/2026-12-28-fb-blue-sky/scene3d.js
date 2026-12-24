// Facebook version for parents: the scenes of 2026-12-21-blue-sky-3d re-timed to a new narration.
// MAP rows are [new time, old scene time]; T = real time (waves, breathing, mouth), t = old scene time (staging).
import { THREE, V, clamp, io, lerp, pop, rng, mat, glow, ball, makeStage, Tube, Ollie, cloud, Sea, lifebuoy, sun, LightWave } from 'kit3d';
const MAP = [[0, 4.2], [4.4, 6.39], [4.4, 6.45], [6.5, 8.0], [8.5, 10.19], [8.5, 10.2], [11.1, 12.8], [13.6, 16.1], [13.6, 17.4], [16.6, 20.29], [16.6, 20.3], [20.0, 23.0], [21.6, 24.1], [23.6, 26.59], [23.6, 26.6], [25.4, 27.4], [27.6, 29.0], [31.4, 33.09], [31.4, 33.1], [34.3, 35.99], [34.3, 4.2], [37.2, 5.6]];
const remap = T => { for (let i = MAP.length - 2; i >= 0; i--) if (T >= MAP[i][0] && MAP[i + 1][0] > MAP[i][0]) { const [a, b] = MAP[i], [c, d] = MAP[i + 1]; return b + (d - b) * Math.min(1, (T - a) / (c - a)); } return MAP[0][1]; };
export default (canvas, w, h) => {
  const S = makeStage(canvas, w, h), { scene } = S, O = new Ollie(), sea = new Sea(), ring = lifebuoy(), sn = sun(0.6), R = rng(21);
  const boat = new THREE.Group(); boat.add(O.group, ring); scene.add(boat, sea.mesh, sn); ring.position.y = -1.0;
  const cl = [[-3.4, 4.0, -9, 1.0], [3.6, 5.6, -11, 1.2], [-6, 7.6, -16, 1.6], [5.5, 2.6, -13, 1.0], [0.4, 3.0, -18, 1.3]].map(([x, y, z, s]) => { const c = cloud(s); c.position.set(x, y, z); c.x0 = x; scene.add(c); return c; });
  // question mark
  const q = new THREE.Group(), qm = mat('#ffd22e', { emissive: '#ffb000', emissiveIntensity: 0.25 }), qt = new Tube(qm, 60, 18);
  const qc = new THREE.CatmullRomCurve3([V(-0.55, 0.62, 0), V(-0.35, 1.02, 0), V(0.05, 1.15, 0), V(0.47, 0.92, 0), V(0.5, 0.5, 0), V(0.15, 0.15, 0), V(0, -0.15, 0), V(0, -0.35, 0)]);
  qt.update(f => qc.getPoint(f), f => 0.17 * Math.sqrt(Math.max(0.05, Math.min(1, f * 14, (1 - f) * 14)))); const qd = ball(0.2, qm); qd.position.y = -0.8; q.add(qt.mesh, qd); scene.add(q);
  // prism + beams
  const pr = new THREE.Group(), tri = new THREE.Shape(); tri.moveTo(-0.62, -0.5); tri.lineTo(0.62, -0.5); tri.lineTo(0, 0.6); tri.closePath();
  const pg = new THREE.ExtrudeGeometry(tri, { depth: 0.7, bevelEnabled: true, bevelSize: 0.06, bevelThickness: 0.06, bevelSegments: 4 }); pg.translate(0, 0, -0.35);
  const glass = new THREE.Mesh(pg, new THREE.MeshStandardMaterial({ color: '#7cc4f5', transparent: true, opacity: 0.55, roughness: 0.03, envMapIntensity: 2.4, depthWrite: false })); pr.add(glass); scene.add(pr);
  const beam = (c, r) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 1, 20).translate(0, 0.5, 0), glow(c, 0.6)); scene.add(m); return m; };
  const aim = (m, a, b, k) => { m.visible = k > 0.01; if (!m.visible) return; m.position.copy(a); const d = b.clone().sub(a); m.scale.set(1, d.length() * k, 1); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); };
  const white = beam('#ffffff', 0.1), bow = ['#ff3b3b', '#ff8a1e', '#ffd21e', '#3ccb4a', '#1e9bff', '#4a4be0', '#9b4dff'].map(c => beam(c, 0.075));
  // tiny bits of air
  const bm = mat('#8fbcf0', { roughness: 0.2 }), bits = [];
  for (let i = 0; i < 46; i++) { const b = ball(0.09, bm, 18); b.p = V(lerp(-2.5, 2.5, R()), lerp(1.5, 3.7, R()), lerp(-2.2, 1.2, R())); b.ph = R() * 6.28; bits.push(b); scene.add(b); }
  const hits = [V(-0.9, 2.6, 0), V(-1.7, 1.7, 0.2), V(0.2, 3.1, 0), V(1.7, 2.2, 0), V(0.5, 1.75, 0.3), V(-0.5, 3.2, 0), V(-1.8, 2.7, 0), V(-0.15, 1.42, 0.3), V(1.6, 2.9, 0), V(3.4, 3.6, 0)];
  const hb = hits.slice(0, 7).concat([hits[8]]).map(p => { const b = ball(0.16, mat('#a9cdf7', { roughness: 0.15 })); b.position.copy(p); b.p = p; scene.add(b); return b; });
  const bluePts = [V(-3.0, 3.4, 0), ...hits], red = new LightWave('#ff3b3b', 0.065), blue = new LightWave('#1259ff', 0.06, 200); scene.add(red.mesh, blue.mesh);
  const rain = []; for (let i = 0; i < 44; i++) { const b = ball(0.1, glow('#1f6bff', 0.5), 16); const a = R() * Math.PI, e = lerp(-0.7, 0.7, R()); b.d = V(Math.cos(a) * 1.0, Math.sin(a) * 1.15 + 0.08, e); b.o = R(); rain.push(b); scene.add(b); }
  const up = [0, 1, 2, 3].map(() => { const l = new LightWave('#2f7bff', 0.05, 90); scene.add(l.mesh); return l; });
  // moon in the sky, moon ground, earth
  const crater = (parent, pts, r, m) => pts.forEach(([x, y, z, s]) => { const n = V(x, y, z).normalize(), c = new THREE.Mesh(new THREE.TorusGeometry(s, s * 0.25, 10, 28), m); c.position.copy(n.clone().multiplyScalar(r * 0.995)); c.lookAt(n.clone().multiplyScalar(r * 3)); const d = ball(s, mat('#a9abb8', { roughness: 1 }), 20); d.scale.z = 0.12; d.position.copy(c.position); d.quaternion.copy(c.quaternion); parent.add(c, d); });
  const moon = new THREE.Group(), mg = mat('#d9dbe6', { roughness: 0.95 }); moon.add(ball(0.95, mg, 48)); crater(moon, [[-0.5, 0.45, 0.8, 0.2], [0.5, 0.1, 0.9, 0.15], [-0.1, -0.55, 0.8, 0.17], [0.45, 0.7, 0.6, 0.11], [-0.7, -0.15, 0.7, 0.1]], 0.95, mg); scene.add(moon);
  const land = new THREE.Group(), lg = mat('#8b8d9b', { roughness: 1 }), gr = ball(40, lg, 160); gr.position.y = -41.35; gr.castShadow = false; land.add(gr);
  for (const [x, z, s] of [[-2.1, 1.6, 0.5], [2.4, -1.5, 0.8], [-3, -5, 1.2], [1.6, 2.6, 0.35], [5, -8, 1.6]]) { const c = new THREE.Mesh(new THREE.TorusGeometry(s, s * 0.22, 12, 40), lg); c.rotation.x = Math.PI / 2; c.position.set(x, -1.35 - (x * x + z * z) / 80, z); c.scale.z = 0.6; c.castShadow = c.receiveShadow = true; const d = ball(s, mat('#686a78', { roughness: 1 }), 24); d.scale.y = 0.05; d.position.copy(c.position); land.add(c, d); }
  const earth = new THREE.Group(); earth.add(ball(0.62, mat('#2a7bff', { roughness: 0.3, emissive: '#1040a0', emissiveIntensity: 0.4 }), 40)); for (const [x, y, z, s] of [[-0.4, 0.35, 0.8, 0.27], [0.45, -0.2, 0.8, 0.24], [0.1, -0.7, 0.6, 0.16], [0.35, 0.65, 0.6, 0.15]]) { const n = V(x, y, z).normalize(), c = ball(s, mat('#3fc255'), 22); c.scale.z = 0.25; c.position.copy(n.clone().multiplyScalar(0.58)); c.lookAt(n.multiplyScalar(4)); earth.add(c); } land.add(earth); scene.add(land);
  const stars = []; for (let i = 0; i < 14; i++) { const s = ball(0.08, glow('#ffe14d'), 12); s.a = i / 14 * 6.283; stars.push(s); scene.add(s); }
  // mouth moves while the narrator speaks
  const talk = [[0.4, 1.7], [2.15, 4.0], [23.9, 25.0], [34.9, 36.6]], mouth = T => talk.some(([a, b]) => T > a && T < b) ? 0.35 + 0.65 * Math.abs(Math.sin(T * 11)) : 0;
  const DAY = ['#2f9bff', '#c9ecff'], PALE = ['#cfe4f8', '#f4faff'], SUNSET = ['#5a3aa6', '#ff9347'], DUSK = ['#22164f', '#7a4a8f'];
  return T => { const t = remap(T);
    [q, pr, white, ...bow, ...bits, ...hb, red.mesh, blue.mesh, ...rain, ...up.map(l => l.mesh), moon, land, ...stars].forEach(m => m.visible = false);
    boat.visible = sea.mesh.visible = sn.visible = ring.visible = true; cl.forEach((c, i) => { c.visible = true; c.position.x = c.x0 + 0.12 * T * (i % 2 ? 1 : -1) * 0.6; c.material.color.set('#ffffff'); c.material.emissive.set('#cfe2ff'); });
    S.hemi.intensity = 0.75; S.key.intensity = 1.65; sea.mesh.position.y = -1.2; S.key.color.set('#fff3dc'); S.key.position.set(4, 8, 7); sea.m.color.set('#1f86e8'); sn.position.set(2.6, 5.2, -14); sn.scale.setScalar(1.7); sn.core.material.color.set('#ffd93b'); sn.core.material.emissive.set('#ffd93b'); sn.halo.material.color.set('#fff0a0');
    boat.position.set(0, sea.h(0, 0, T) * 0.8, 0); boat.rotation.set(0.05 * Math.sin(T * 1.3), 0, 0.06 * Math.sin(T * 1.6)); boat.scale.setScalar(1); const o = { happy: mouth(T) };
    if (t < 6.4) { // hook + guess
      S.setSky(...DAY); const k = io(t / 2.4), k2 = io((t - 3.9) / 1.2); S.look(lerp(3.2, 0, k) - 1.2 * k2, lerp(2.6, 1.9, k), lerp(9, 12.6, k), 0, lerp(0.8, 1.55, k), 0);
      o.raiseL = io((t - 0.3) / 0.4) * (1 - io((t - 1.9) / 0.4)); boat.rotation.y = lerp(0.6, 0, k); o.look = t > 2.2 ? [0, 0.8] : [0, 0];
      if (t > 3.9) { q.visible = true; q.scale.setScalar(pop(t, 4.3) * 0.6); q.position.set(0, 2.3 + 0.12 * Math.sin(t * 3), 0.2); q.rotation.y = 0.55 * Math.sin((t - 4.3) * 2.6); o.raiseR = io((t - 4) / 0.4); o.tilt = 0.12; o.look = [0, 1]; }
    } else if (t < 10.2) { // sunlight hides all the colours
      const l = t - 6.4; S.setSky(...DAY, '#8fc4f2', '#e4f3ff', io(l / 0.6)); cl[4].visible = cl[3].visible = false; S.look(lerp(-1.6, 1.3, io(l / 3.8)), 1.9, 12.6, 0, 1.55, 0); sn.position.set(-2.35, 3.35, -0.6); sn.scale.setScalar(0.75);
      const c = V(-0.35, 2.3, 0.2); pr.visible = true; pr.position.copy(c); pr.scale.setScalar(pop(l, 0.1) * 0.95); pr.rotation.y = 0.35 * Math.sin(l * 1.4);
      aim(white, V(-2.1, 3.15, 0), c, io((l - 0.6) / 0.6)); bow.forEach((b, i) => aim(b, c.clone().add(V(0.15, 0, 0)), V(2.75, 3.15 - i * 0.29, 0.3), io((l - 1.7 - i * 0.09) / 0.6))); o.look = [0.2, 1]; if (l > 1.8) o.happy = 0.8;
    } else if (t < 17.4) { // tiny bits of air, blue bounces the most
      const l = t - 10.2, l2 = l - 2.6; S.setSky('#8fc4f2', '#e4f3ff'); cl.forEach((c, i) => { if (i !== 1) c.visible = false; }); const k = io(l / 2.4); S.look(lerp(-2.2, 0.9, io(l / 7.2)), 2.1, lerp(11, 12.6, k), 0, lerp(1.95, 1.55, k), 0); sn.position.set(-2.35, 3.4, -0.6); sn.scale.setScalar(0.7);
      bits.forEach((b, i) => { b.visible = true; b.scale.setScalar(pop(l, 0.1 + i * 0.03)); b.position.copy(b.p).add(V(0.07 * Math.sin(t * 1.7 + b.ph), 0.07 * Math.cos(t * 1.4 + b.ph), 0)); });
      const v = 4.3, head = v * l2; let acc = 0; const at = [0]; for (let i = 1; i < bluePts.length; i++) { acc += bluePts[i].distanceTo(bluePts[i - 1]); at.push(acc); }
      hb.forEach((b, i) => { b.visible = true; const hit = at[(i < 7 ? i : 8) + 1] / v, d = l2 - hit; b.scale.setScalar(pop(l, 0.3 + i * 0.06) * (d > 0 ? 1 + 0.8 * Math.exp(-d * 5) * Math.cos(d * 16) : 1)); b.material.emissive.set('#1259ff'); b.material.emissiveIntensity = d > 0 ? 0.25 + 0.6 * Math.exp(-d * 2) : 0; });
      if (l2 > 0) { red.update([V(-3.0, 3.1, -0.8), V(4.2, 1.7, -0.8)], 2.6 * l2 - 2.6, 2.6 * l2, 1.15, 0.17); blue.update(bluePts, head - 2.6, head, 0.3, 0.11); }
      const tip = at[8] / v, d = l2 - tip; o.look = [clamp(Math.sin(l2 * 2)), 0.9]; if (d > 0) { const s = 1 - 0.2 * Math.exp(-d * 4) * Math.cos(d * 15); O.group.scale.set(1 / Math.sqrt(s), s, 1 / Math.sqrt(s)); if (d < 1.4) o.happy = 1; } else O.group.scale.setScalar(1);
    } else if (t < 20.3) { // blue from all over the sky
      const l = t - 17.4; S.setSky('#8fc4f2', '#e4f3ff', ...DAY, io(l / 1.1)); const a = lerp(-0.45, 0.45, io(l / 2.9)); S.look(Math.sin(a) * 13.4, 2.4, Math.cos(a) * 13.4, 0, 1.55, 0); boat.rotation.y = a * 0.6;
      rain.forEach(b => { const f = (l * 0.55 + b.o) % 1, r = lerp(5.4, 1.25, f); b.visible = true; b.position.copy(b.d).multiplyScalar(r); b.scale.setScalar(Math.min(1, f * 6, (1 - f) * 8) + 0.001); }); o.raiseL = o.raiseR = io((l - 0.3) / 0.5); o.happy = 1; o.look = [0, 0.8];
    } else if (t < 26.6) { // sunset
      const l = t - 20.3, k = io((l - 0.3) / 2.6); S.setSky(...DAY, ...SUNSET, k); S.look(lerp(0, -1.0, io(l / 6)), 1.9, 12.6, 0, 1.55, 0); sn.position.set(1.7, lerp(6.4, 1.0, k), -14); sn.scale.setScalar(lerp(1.7, 2.6, k)); const c = new THREE.Color('#ffd93b').lerp(new THREE.Color('#ff5a2a'), k); sn.core.material.color.copy(c); sn.core.material.emissive.copy(c); sn.halo.material.color.set('#fff0a0').lerp(new THREE.Color('#ff9a4a'), k);
      S.key.color.set('#fff3dc').lerp(new THREE.Color('#ffab6b'), k); S.hemi.intensity = lerp(0.75, 0.5, k); sea.m.color.set('#1f86e8').lerp(new THREE.Color('#3f4fa8'), k); cl.forEach(c => { c.material.color.set('#ffffff').lerp(new THREE.Color('#ffb996'), k); c.material.emissive.set('#cfe2ff').lerp(new THREE.Color('#ff8a6a'), k); });
      bits.forEach((b, i) => { if (l < 0.6) return; b.visible = true; b.scale.setScalar(pop(l, 0.6 + i * 0.03) * 0.95); b.position.set((i / 45 - 0.5) * 5.6, 1.9 + 0.38 * Math.sin(i * 2.4 + t * 0.6), -1.5 + (i % 5) * 0.35); });
      up.forEach((u, j) => { const d = l - 2.9 - j * 0.45; if (d > 0) { const x = -1.8 + j * 1.2; u.update([V(x, 1.9, 0), V(x + (j % 2 ? 0.7 : -0.7), 7.5, -1)], d * 2.6 - 1.1, d * 2.6, 0.28, 0.1); } }); o.glasses = l > 3.9 ? clamp((l - 3.9) / 0.5) : -1; o.look = [0.5, 0.5]; if (l > 4.4) o.happy = 0.7;
    } else if (t < 33.1) { // quiz: the Moon in a dusky sky (answer not shown)
      const l = t - 26.6; S.setSky(...DUSK); S.key.color.set('#d9ccff'); S.key.intensity = 1.4; S.hemi.intensity = 0.5; sea.m.color.set('#2d3f8f'); sn.visible = false; cl.forEach(c => { c.material.color.set('#b49ad6'); c.material.emissive.set('#5a4590'); }); S.look(lerp(1.4, 0, io(l / 3)), 1.9, 12.6, 0, 1.55, 0);
      moon.visible = true; moon.scale.setScalar(pop(l, 0.9, 0.6)); moon.position.set(0, 2.35 + 0.05 * Math.sin(t * 2), 0); moon.rotation.y = -0.5 + 0.13 * l; o.look = [0, 1]; if (l > 2.4) { o.raiseR = io((l - 2.4) / 0.4); o.tilt = 0.12; }
    } else if (t < 36.0) { // on the Moon: black sky
      const l = t - 33.1; S.setSky('#000000', '#000000'); S.key.position.set(-6, 7, 6); S.key.color.set('#ffffff'); S.key.intensity = 1.7; S.hemi.intensity = 0.12; sea.mesh.visible = ring.visible = sn.visible = false; cl.forEach(c => c.visible = false); land.visible = true; earth.position.set(1.5, 2.45, -3); earth.rotation.y = 0.3 * l;
      const j = l * 0.85 % 1, hop = 4 * j * (1 - j) * 0.95; boat.position.set(0, 0.02 + hop, 0); boat.rotation.set(0, 0.35 * Math.sin(l * 1.5), 0.05 * Math.sin(l * 3)); boat.scale.setScalar(0.85); S.look(lerp(-2.4, 1.0, io(l / 2.9)), 1.7, 12.6, 0, 1.5, 0); o.helmet = true; o.happy = 0.8; o.raiseL = o.raiseR = 0.8; o.look = [0.4, 0.4];
    } else { // high five, back to the opening sky
      const l = t - 36.0; S.setSky(...DAY); const k = io(l / 1.4), e = io((l - 2.5) / 0.7); S.look(lerp(lerp(1.5, 0, k), 3.2, e), lerp(1.9, 2.6, e), lerp(lerp(12.6, 11.6, k), 9, e), 0, lerp(lerp(1.55, 1.35, k), 0.8, e), 0); boat.rotation.y = 0.6 * e;
      o.raiseL = io((l - 1.1) / 0.3); if (l > 1) o.happy = Math.max(o.happy, 0.5); const d = l - 1.5; if (d > 0 && d < 0.9 && O.tipL) stars.forEach(s => { s.visible = true; const r = 0.3 + 1.1 * io(d / 0.6); s.position.set(-1.45 + Math.cos(s.a) * r, 1.6 + Math.sin(s.a) * r, 1.0); s.scale.setScalar(Math.max(0.001, 1 - d / 0.9)); });
    }
    if (t < 10.2 || t >= 17.4) O.group.scale.setScalar(1);
    sea.update(T); O.update(T + 0.6, o); S.renderer.render(scene, S.camera);
  };
};
