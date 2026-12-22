// How can a snail nap for months? — Ollie in a garden with a new 3D snail friend.
import { THREE, V, clamp, io, lerp, pop, rng, mat, glow, ball, makeStage, Tube, Ollie, cloud, sun } from 'kit3d';
export default (canvas, w, h) => {
  const S = makeStage(canvas, w, h), { scene } = S, O = new Ollie(), R = rng(42), sn = sun(0.7);
  scene.add(O.group, sn);
  // ground: big gentle hill, colour changes green -> dry -> sand
  const gm = mat('#5cc85a', { roughness: 0.9 }), ground = ball(40, gm, 160); ground.position.y = -41.35; ground.castShadow = false; scene.add(ground);
  const gy = (x, z) => -1.35 - (x * x + z * z) / 80;
  // garden: grass tufts, flowers, rocks
  const garden = new THREE.Group(), tuftM = mat('#3faa45');
  for (let i = 0; i < 40; i++) { const x = lerp(-8, 8, R()), z = lerp(-9, 3.5, R()); if (Math.abs(x) < 2.4 && z > -1.5) continue; const c = new THREE.Mesh(new THREE.ConeGeometry(0.09, 0.45, 6), tuftM); c.position.set(x, gy(x, z) + 0.2, z); c.rotation.z = lerp(-0.3, 0.3, R()); c.castShadow = true; garden.add(c); }
  const flowers = [], petalC = ['#ff6fae', '#ffd23e', '#ff8a3d', '#b26bff'];
  for (const [x, z, c] of [[-3.4, -1.2, 0], [-4.6, -3, 1], [3.9, -2.4, 2], [-2.6, -4.6, 3], [5.2, -5, 0], [2.7, -6, 1], [-5.6, -7, 2]]) {
    const f = new THREE.Group(), st = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.05, 1.3, 8), tuftM); st.position.y = 0.65; f.add(st);
    const head = new THREE.Group(); head.position.y = 1.35; for (let k = 0; k < 6; k++) { const p = ball(0.17, mat(petalC[c]), 16); p.scale.set(1, 0.55, 1); p.position.set(Math.cos(k * 1.047) * 0.2, 0, Math.sin(k * 1.047) * 0.2); head.add(p); } head.add(ball(0.13, mat('#ffe14d'), 16)); f.add(head); f.head = head;
    f.position.set(x, gy(x, z), z); f.c0 = new THREE.Color(petalC[c]); garden.add(f); flowers.push(f); }
  const rockM = mat('#9a96a8', { roughness: 0.95 });
  for (const [x, z, s] of [[-2.8, 0.8, 0.35], [4.4, 0.2, 0.5], [-6, -2, 0.7]]) { const r = ball(s, rockM, 20); r.scale.y = 0.55; r.position.set(x, gy(x, z), z); garden.add(r); }
  scene.add(garden);
  const clouds = [[-3.6, 5.2, -12, 1.1], [3.8, 6.6, -14, 1.3], [0, 8.4, -20, 1.6]].map(([x, y, z, s]) => { const c = cloud(s); c.position.set(x, y, z); c.x0 = x; scene.add(c); return c; });
  // desert props: cacti + a big rock the snail hides under
  const desert = new THREE.Group(), cm = mat('#3f9e55');
  for (const [x, z, s] of [[-3.6, -2.5, 1], [4.2, -4, 1.3], [-5.5, -7, 1.5], [2.6, -8, 1.1]]) { const c = new THREE.Group(); const tr = new THREE.Mesh(new THREE.CapsuleGeometry(0.28, 1.4, 8, 16), cm); tr.position.y = 0.9; c.add(tr); for (const sx of [-1, 1]) { const a = new THREE.Mesh(new THREE.CapsuleGeometry(0.16, 0.5, 6, 12), cm); a.position.set(sx * 0.48, 1.1 + sx * 0.15, 0); c.add(a); const j = new THREE.Mesh(new THREE.CapsuleGeometry(0.14, 0.25, 6, 12), cm); j.rotation.z = Math.PI / 2; j.position.set(sx * 0.3, 0.75 + sx * 0.15, 0); c.add(j); } c.traverse(m => m.castShadow = true); c.scale.setScalar(s); c.position.set(x, gy(x, z), z); desert.add(c); }
  scene.add(desert);

  // ---- the snail ----
  const snail = new THREE.Group(), shell = new THREE.Group(), bodyG = new THREE.Group(); snail.add(bodyG, shell); scene.add(snail);
  const skin = mat('#ffc874', { roughness: 0.5 }), shM = mat('#e7843a', { roughness: 0.35 }), stripeM = mat('#9c4a22', { roughness: 0.4 });
  const TH = 4 * Math.PI, sp = th => { const r = 0.055 * Math.exp(0.19 * th); return V(r * Math.cos(th), -r * Math.sin(th), -0.3 * (1 - th / TH)); };
  const coil = new Tube(shM, 120, 20); coil.update(f => sp(0.6 + f * (TH - 0.6)), f => 0.6 * 0.055 * Math.exp(0.19 * (0.6 + f * (TH - 0.6))) * Math.min(1, 0.4 + f * 3));
  const stripe = new Tube(stripeM, 120, 8); stripe.update(f => { const th = 0.6 + f * (TH - 0.8), p = sp(th), r = 0.6 * 0.055 * Math.exp(0.19 * th); return p.add(V(0, 0, r * 0.93)); }, () => 0.035);
  shell.add(coil.mesh, stripe.mesh);
  const end = sp(TH), endT = sp(TH).sub(sp(TH - 0.05)).normalize(), apR = 0.6 * 0.055 * Math.exp(0.19 * TH);
  const door = new THREE.Mesh(new THREE.CylinderGeometry(apR * 0.98, apR * 0.98, 0.05, 40), mat('#f3ecd8', { roughness: 0.8, emissive: '#fff6dc', emissiveIntensity: 0.15 }));
  door.position.copy(end); door.quaternion.setFromUnitVectors(V(0, 1, 0), endT); const hole = ball(0.05, mat('#3a2a20'), 12); hole.position.set(apR * 0.35, 0.03, 0.1); hole.scale.y = 0.3; door.add(hole); shell.add(door);
  shell.position.set(-0.05, 0.95, 0); shell.rotation.z = 0.25; // aperture faces down onto the body
  const foot = ball(1, skin, 40); foot.scale.set(1.25, 0.3, 0.42); foot.position.set(0.15, 0.25, 0); bodyG.add(foot);
  const neck = ball(1, skin, 32); neck.scale.set(0.32, 0.5, 0.3); neck.position.set(1.05, 0.55, 0); neck.rotation.z = -0.5; bodyG.add(neck);
  const headB = ball(0.3, skin, 32); headB.position.set(1.25, 0.88, 0); bodyG.add(headB);
  const stalks = [], eyeW = mat('#ffffff', { roughness: 0.15 }), pupM = mat('#1b1230', { roughness: 0.1 });
  for (const sz of [-1, 1]) { const g = new THREE.Group(); g.position.set(1.28, 1.05, sz * 0.12); const st = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.06, 0.55, 10).translate(0, 0.27, 0), skin); const e = ball(0.12, eyeW, 20); e.position.y = 0.6; const p = ball(0.065, pupM, 14); p.position.set(0.07, 0.62, sz * 0.03); g.add(st, e, p); g.rotation.z = -0.25; g.rotation.x = sz * 0.25; bodyG.add(g); stalks.push(g); }
  const sm = new THREE.Mesh(new THREE.TorusGeometry(0.09, 0.022, 8, 20, Math.PI * 0.8), mat('#7a3a2a')); sm.position.set(1.5, 0.82, 0.05); sm.rotation.set(0, Math.PI / 2, Math.PI * 1.1); bodyG.add(sm);
  snail.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
  // question mark (new: built from beads)
  const q = new THREE.Group(), qm = mat('#ffd22e', { emissive: '#ffb000', emissiveIntensity: 0.25 }), qc = new THREE.CatmullRomCurve3([V(-0.5, 0.6, 0), V(-0.3, 1.0, 0), V(0.1, 1.1, 0), V(0.45, 0.85, 0), V(0.42, 0.45, 0), V(0.05, 0.15, 0), V(0, -0.3, 0)]);
  for (let i = 0; i <= 14; i++) { const b = ball(0.15, qm, 16); b.position.copy(qc.getPoint(i / 14)); q.add(b); } const qd = ball(0.18, qm); qd.position.y = -0.75; q.add(qd); scene.add(q);
  // air bubbles from the tiny hole, heat wiggles, Zzz, falling leaves, rain
  const airs = []; for (let i = 0; i < 8; i++) { const b = ball(0.06, glow('#bfe8ff', 0.5), 12); b.o = i / 8; airs.push(b); scene.add(b); }
  const heat = [0, 1, 2].map(() => { const t = new Tube(glow('#ffb347', 0.5), 40, 8); scene.add(t.mesh); return t; });
  const zm = mat('#6a5cff', { emissive: '#3a2cff', emissiveIntensity: 0.3 }), zz = [0, 1, 2].map(() => { const t = new Tube(zm, 30, 8); scene.add(t.mesh); return t; });
  const zFn = f => { const a = [V(-0.5, 0.5, 0), V(0.5, 0.5, 0), V(-0.5, -0.5, 0), V(0.5, -0.5, 0)], s = f * 3, i = Math.min(2, Math.floor(s)); return a[i].clone().lerp(a[i + 1], s - i); };
  const leafC = ['#ff8a3d', '#ffc23e', '#e85a3a'], leaves = []; for (let i = 0; i < 16; i++) { const l = ball(0.16, mat(leafC[i % 3]), 12); l.scale.set(1, 0.15, 0.6); l.x = lerp(-4, 4, R()); l.z = lerp(-3, 2, R()); l.o = R(); leaves.push(l); scene.add(l); }
  const drops = []; for (let i = 0; i < 70; i++) { const d = ball(0.05, mat('#5fb6ff', { roughness: 0.1, emissive: '#2a7bff', emissiveIntensity: 0.25 }), 10); d.scale.y = 3; d.x = lerp(-6, 6, R()); d.z = lerp(-6, 4, R()); d.o = R(); drops.push(d); scene.add(d); }
  const puddle = new THREE.Mesh(new THREE.CircleGeometry(1, 40), mat('#4aa3ff', { roughness: 0.05, envMapIntensity: 1.2 })); puddle.rotation.x = -Math.PI / 2; puddle.position.set(-0.2, gy(-0.2, 2.2) + 0.02, 2.2); scene.add(puddle);
  const stars = []; for (let i = 0; i < 14; i++) { const s = ball(0.08, glow('#ffe14d'), 12); s.a = i / 14 * 6.283; stars.push(s); scene.add(s); }
  const talk = [[0.4, 1.85], [14.0, 15.25], [23.3, 24.7], [36.3, 38.65]], mouth = t => talk.some(([a, b]) => t > a && t < b) ? 0.35 + 0.65 * Math.abs(Math.sin(t * 11)) : 0;
  const DAY = ['#2f9bff', '#c9ecff'], HOT = ['#ff9a3c', '#ffe3a3'], NIGHT = ['#1a1850', '#4a3f8f'], DESERT = ['#3f8fe0', '#ffe0a8'], RAIN = ['#5d6f8f', '#b9c6d8'];
  const SX = -1.45, SZ = 1.7, OX = 0.6; // snail spot
  const setSnail = (out, look = 0) => { // out: 1 = body out, 0 = hidden in the shell
    const k = Math.max(0.001, out); bodyG.scale.set(k, Math.max(0.001, 0.4 + 0.6 * k), k); bodyG.position.x = (1 - k) * -0.05; stalks.forEach(s => s.scale.y = Math.max(0.001, io((out - 0.4) / 0.6))); shell.position.y = lerp(0.62, 0.95, k); stalks.forEach((s, i) => s.rotation.z = -0.25 + look * (i ? 0.2 : -0.1)); };
  return t => {
    [q, desert, puddle, ...airs, ...heat.map(x => x.mesh), ...zz.map(x => x.mesh), ...leaves, ...drops, ...stars].forEach(m => m.visible = false);
    garden.visible = true; sn.visible = true; door.visible = false; door.scale.setScalar(1); clouds.forEach((c, i) => { c.visible = true; c.position.x = c.x0 + 0.08 * t * (i % 2 ? 1 : -1); });
    S.hemi.intensity = 0.75; S.key.intensity = 1.6; S.key.color.set('#fff3dc'); S.key.position.set(4, 8, 7); gm.color.set('#5cc85a'); tuftM.color.set('#3faa45'); flowers.forEach(f => { f.head.children.forEach(p => p.material.color.copy(f.c0)); f.rotation.z = 0.05 * Math.sin(t * 1.5 + f.position.x); f.scale.y = 1; });
    sn.position.set(3.2, 6.2, -16); sn.scale.setScalar(1.6); sn.core.material.color.set('#ffd93b'); sn.core.material.emissive.set('#ffd93b');
    O.group.position.set(OX, 0, 0); O.group.rotation.set(0, -0.25, 0); O.group.scale.setScalar(1);
    snail.position.set(SX, gy(SX, SZ), SZ); snail.rotation.set(0, -0.35, 0); snail.scale.setScalar(0.85); shell.rotation.set(0, 0, 0.25); setSnail(1);
    const o = { happy: mouth(t) }, crawl = Math.sin(t * 2.4);
    if (t < 6.4) { // hook: meet the snail
      S.setSky(...DAY); const k = io(t / 2.6); S.look(lerp(3.2, 0.0, k), lerp(1.0, 1.8, k), lerp(6.5, 12.2, k), lerp(SX, -0.3, k), lerp(-0.3, 1.1, k), lerp(SZ, 0.4, k));
      snail.position.x = SX + 0.06 * crawl; bodyG.scale.x = 1 + 0.04 * crawl; o.look = [-0.6, -0.4]; o.raiseR = io((t - 2.2) / 0.4) * (1 - io((t - 3.9) / 0.4));
      if (t > 4.1) { q.visible = true; q.scale.setScalar(pop(t, 4.4) * 0.8); q.position.set(-0.6, 2.7 + 0.1 * Math.sin(t * 3), 0.4); q.rotation.y = 0.5 * Math.sin((t - 4.4) * 2.4); o.tilt = 0.12; o.look = [0.5, 1]; }
    } else if (t < 11.0) { // hot & dry: snail pulls inside
      const l = t - 6.4, k = io(l / 1.4); S.setSky(...DAY, ...HOT, k); sn.position.set(lerp(3.2, 1.6, k), lerp(6.2, 7.4, k), -14); sn.scale.setScalar(lerp(1.6, 2.4, k)); const c = new THREE.Color('#ffd93b').lerp(new THREE.Color('#ff8a1e'), k); sn.core.material.color.copy(c); sn.core.material.emissive.copy(c);
      gm.color.set('#5cc85a').lerp(new THREE.Color('#c9b15e'), k); tuftM.color.set('#3faa45').lerp(new THREE.Color('#a9963f'), k); S.key.color.set('#fff3dc').lerp(new THREE.Color('#ffc98a'), k); flowers.forEach(f => f.scale.y = lerp(1, 0.75, k));
      S.look(lerp(-0.2, 1.0, io(l / 4.6)), lerp(1.5, 0.9, io(l / 4.6)), lerp(11, 8, io(l / 4.6)), lerp(-0.3, SX + 0.2, io(l / 4.6)), lerp(1.0, 0.1, io(l / 4.6)), lerp(0.4, SZ, io(l / 4.6)));
      heat.forEach((hw, j) => { const x = SX - 0.6 + j * 0.6; hw.mesh.visible = l > 0.6 && l < 2.6; hw.update(f => V(x + 0.08 * Math.sin(f * 14 - t * 6), -0.2 + f * 1.6, SZ - 0.6), f => 0.035 * Math.sin(Math.PI * f) + 0.005); });
      setSnail(1 - io((l - 2.0) / 1.6), 0); o.happy = Math.max(o.happy, 0); o.look = [-0.8, -0.5]; if (l > 0.4) o.glasses = clamp((l - 0.4) / 0.5);
    } else if (t < 15.6) { // shuts the door with dried slime
      const l = t - 11.0; S.setSky(...HOT); gm.color.set('#c9b15e'); tuftM.color.set('#a9963f'); S.key.color.set('#ffc98a'); sn.position.set(1.6, 7.4, -14); sn.scale.setScalar(2.4); sn.core.material.color.set('#ff8a1e'); sn.core.material.emissive.set('#ff8a1e'); flowers.forEach(f => f.scale.y = 0.75);
      setSnail(0); const tip = io(l / 0.9); shell.rotation.set(-1.25 * tip, 0.5 * tip, 0.25); shell.position.y = lerp(0.62, 1.0, tip);
      door.visible = l > 0.9; door.scale.set(Math.max(0.001, io((l - 0.9) / 1.4)), 1, Math.max(0.001, io((l - 0.9) / 1.4)));
      S.look(lerp(SX + 1.4, SX + 0.6, io(l / 4)), 1.2, lerp(SZ + 6.2, SZ + 5.4, io(l / 4)), SX + 0.2, 0.4, SZ); O.group.position.x = 1.6; o.glasses = 1; o.look = [-1, -0.2];
      if (l > 3.0) { o.happy = Math.max(o.happy, 0.3); O.group.rotation.y = -0.25 + 0.15 * Math.sin(l * 6) * Math.exp(-(l - 3) * 1.5); }
    } else if (t < 18.0) { // a teeny hole lets in air
      const l = t - 15.6; S.setSky(...HOT); gm.color.set('#c9b15e'); tuftM.color.set('#a9963f'); S.key.color.set('#ffc98a'); sn.visible = false; setSnail(0); shell.rotation.set(-1.25, 0.5, 0.25); shell.position.y = 1.0; door.visible = true;
      const hp = V(); snail.updateMatrixWorld(true); hole.getWorldPosition(hp); S.look(hp.x + 0.4, hp.y + 0.3, hp.z + 4.2, hp.x, hp.y + 0.25, hp.z);
      airs.forEach(b => { const f = (l * 0.7 + b.o) % 1; b.visible = l > 0.3; b.position.copy(hp).add(V(0.15 * Math.sin(f * 9 + b.o * 6), -0.05 + f * 0.0, 0.1 + f * 1.4)); b.position.y += 0.25 * Math.sin(f * 3); b.scale.setScalar(Math.min(1, f * 5, (1 - f) * 5) + 0.001); });
    } else if (t < 20.6) { // waits for months: days and nights spin by, leaves fall
      const l = t - 18.0, d = (l * 0.9) % 1, night = 0.5 - 0.5 * Math.cos(d * 2 * Math.PI); S.setSky(...DAY, ...NIGHT, night); S.hemi.intensity = lerp(0.75, 0.35, night); S.key.intensity = lerp(1.6, 0.8, night); S.key.color.set('#fff3dc').lerp(new THREE.Color('#9fa8ff'), night);
      sn.position.set(lerp(-7, 7, d), 2 + 6 * Math.sin(d * Math.PI), -16); setSnail(0); door.visible = true; shell.rotation.set(-0.15, 0, 0.25); door.scale.setScalar(1);
      leaves.forEach(lf => { const f = (l * 0.4 + lf.o) % 1; lf.visible = true; lf.position.set(lf.x + 0.4 * Math.sin(f * 8), lerp(4.5, gy(lf.x, lf.z) + 0.05, f), lf.z); lf.rotation.set(f * 6, f * 3, 0); });
      S.look(lerp(-1.2, 0.4, io(l / 2.6)), 1.9, 12, -0.3, 1.2, 0.4); o.look = [0.5, 0.3];
    } else if (t < 23.2) { // desert snails: years
      const l = t - 20.6; S.setSky(...DESERT); garden.visible = false; desert.visible = true; clouds.forEach(c => c.visible = false); gm.color.set('#f0cf86'); sn.position.set(-2.5, 7, -16); sn.scale.setScalar(2);
      setSnail(0); door.visible = true; shell.rotation.set(-0.15, 0, 0.25); snail.position.set(SX, gy(SX, SZ), SZ); S.look(lerp(1.4, -0.9, io(l / 2.6)), 1.8, 12, -0.3, 1.2, 0.2); o.glasses = 1; o.look = [-0.6, -0.3];
      if (l > 1.2) { const k = io((l - 1.2) / 0.4); O.group.scale.set(1 + 0.1 * k * Math.sin((l - 1.2) * 18) * Math.exp(-(l - 1.2) * 3), 1, 1); o.happy = Math.max(o.happy, 0.6 * k); }
    } else if (t < 25.5) { // long nap: Ollie yawns, Zzz
      const l = t - 23.2; S.setSky(...DAY); setSnail(0); door.visible = true; shell.rotation.set(-0.15, 0, 0.25); S.look(-0.2, 1.6, lerp(11.5, 10.5, io(l / 2.3)), -0.3, 1.2, 0.3);
      O.group.rotation.z = 0.12 * io(l / 1.5); o.tilt = 0.15;
      zz.forEach((z, j) => { const f = ((l * 0.55) + j / 3) % 1; z.mesh.visible = l > 1.4; z.mesh.position.set(SX - 0.1 + f * 0.6, 1.3 + f * 1.6, SZ); z.mesh.scale.setScalar((0.12 + f * 0.12) * Math.min(1, (1 - f) * 4)); z.update(zFn, () => 0.12); });
    } else if (t < 33.2) { // quiz: shell sealed, sun or rain?
      const l = t - 25.5; S.setSky(...DAY); setSnail(0); door.visible = true; shell.rotation.set(-0.15, 0, 0.25); S.look(lerp(1.0, -0.4, io(l / 3)), 1.8, 12.4, -0.3, 1.2, 0.4);
      o.look = [-0.7, -0.2]; if (l > 2.7) { o.raiseR = io((l - 2.7) / 0.4); o.tilt = 0.12; } if (l > 3.5) { o.raiseL = io((l - 3.5) / 0.4); }
      snail.rotation.z = 0.04 * Math.sin(l * 2);
    } else if (t < 36.1) { // answer: RAIN! snail pops out
      const l = t - 33.2; S.setSky(...RAIN); sn.visible = false; clouds.forEach(c => c.position.y = 5); S.hemi.intensity = 0.8; S.key.intensity = 1.2; S.key.color.set('#e6eeff'); gm.color.set('#3fa64a');
      drops.forEach(d => { const f = (l * 1.3 + d.o) % 1; d.visible = true; d.position.set(d.x, lerp(7, gy(d.x, d.z), f), d.z); });
      puddle.visible = true; puddle.scale.setScalar(io(l / 1.2) * 1.1 + 0.001);
      door.visible = l < 1.0; door.scale.setScalar(Math.max(0.001, 1 - io(l / 1.0))); shell.rotation.set(-0.15 * (1 - io(l)), 0, 0.25); setSnail(io((l - 0.6) / 0.9), 1);
      S.look(lerp(SX + 1.4, -0.2, io(l / 2.9)), lerp(0.9, 1.6, io(l / 2.9)), lerp(7.2, 11.4, io(l / 2.9)), lerp(SX, -0.3, io(l / 2.9)), lerp(0.2, 1.0, io(l / 2.9)), lerp(SZ, 0.6, io(l / 2.9)));
      o.happy = Math.max(o.happy, l > 0.9 ? 0.7 : 0); o.raiseL = o.raiseR = io((l - 0.9) / 0.5) * 0.9; o.look = [0.6, 0.3];
    } else { // high five, back to the sunny garden
      const l = t - 36.1; S.setSky(...DAY); const k = io(l / 1.2), e = io((l - 2.4) / 0.7);
      S.look(lerp(lerp(-0.2, -0.2, k), 3.2, e), lerp(1.8, 1.0, e), lerp(lerp(11.4, 11.0, k), 6.5, e), lerp(-0.3, SX, e), lerp(1.1, -0.3, e), lerp(0.4, SZ, e));
      snail.position.x = SX + 0.06 * crawl; setSnail(1, Math.sin(l * 2)); o.raiseL = io((l - 1.1) / 0.3); if (l > 1) o.happy = Math.max(o.happy, 0.5); o.look = [0.4, 0.2];
      const d = l - 1.5; if (d > 0 && d < 0.9 && O.tipL) stars.forEach(s => { s.visible = true; const r = 0.3 + 1.1 * io(d / 0.6); s.position.set(OX - 1.45 + Math.cos(s.a) * r, 1.6 + Math.sin(s.a) * r, 1.0); s.scale.setScalar(Math.max(0.001, 1 - d / 0.9)); });
    }
    O.update(t, o); S.renderer.render(scene, S.camera);
  };
};
