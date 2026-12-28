// Storybook people for the weekly KidsStories4u story. Feet at y = 0, facing +z. Everything is posed from numbers, so it is a pure function of time.
import { THREE, V, clamp, io, lerp, ball, Tube, paint, Eye, Mouth } from 'toon3d';
const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const mesh = (g, m) => { const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = true; return o; };
const LOOKS = {
  maya: { hr: .66, head: 2.28, sh: 1.6, hip: .86, sw: .36, hw: .38, arm: .5, leg: .46, th: .1, skin: '#d99a6c', nose: '#c98459', hair: '#3a2016', iris: ['#a8632c', '#5e2f14'], top: '#ffc93c', low: '#3f7fd6', shoe: '#ff6b6b', sleeve: .4, lash: 1 },
  mum: { hr: .64, head: 3.72, sh: 2.98, hip: 1.8, sw: .5, hw: .52, arm: .78, leg: .9, th: .12, skin: '#d99a6c', nose: '#c98459', hair: '#2c1712', iris: ['#a8632c', '#5e2f14'], top: '#22a69a', low: '#6b4a8c', shoe: '#8a4b3c', sleeve: .86, lash: 1 },
  grandpa: { hr: .68, head: 3.72, sh: 2.94, hip: 1.7, sw: .56, hw: .62, arm: .78, leg: .85, th: .135, skin: '#cf9067', nose: '#c27b54', hair: '#eceaf0', iris: ['#8a5a34', '#4a2a16'], top: '#6d9c4b', low: '#7a5b45', shoe: '#4a342a', sleeve: .86, lash: 0 },
};
const HAIR = { // height of the hairline for a point on the unit head; above it is hair
  maya: (x, y, z) => lerp(-.75, .64 - .2 * (x + .2) ** 2 - .6 * ss(.66, .98, Math.abs(x)), ss(-.2, .3, z)),
  mum: (x, y, z) => lerp(-.7, .68 - .55 * Math.abs(x) ** 1.4 - .3 * ss(.6, .95, Math.abs(x)), ss(-.2, .3, z)),
  grandpa: (x, y, z) => lerp(-.65, 2, ss(.0, .3, z)) + 3 * ss(.5, .58, y),
};
export class Person {
  constructor(who) {
    const L = this.L = LOOKS[who], g = this.g = new THREE.Group(), sk = this.sk = paint(L.skin, { shine: 0 }), hm = paint(L.hair, { shine: 0 }), top = paint(L.top, { shine: 0 }), low = paint(L.low, { shine: 0 }), shoe = paint(L.shoe), dk = new THREE.MeshBasicMaterial({ color: '#2a1210' }); this.who = who;
    const B = this.body = new THREE.Group(); g.add(B);
    const kk = y => 1 + .05 * Math.exp(-(((y + .3) / .35) ** 2)), sphere = (f) => { const G = new THREE.SphereGeometry(1, 300, 160), p = G.attributes.position; for (let i = 0; i < p.count; i++) { const q = f(p.getX(i), p.getY(i), p.getZ(i)); p.setXYZ(i, ...q); } G.computeVertexNormals(); return G; };
    const on = this.on = (x, y, o = 1) => { const yy = clamp(y, -.99, .99), k = kk(yy); return V(x, y, Math.sqrt(Math.max(1e-4, 1 - yy * yy - (x / k) ** 2)) * k * o + (o - 1) * .3); };
    const H = this.head = new THREE.Group(); H.scale.setScalar(L.hr); B.add(H); H.add(mesh(sphere((x, y, z) => [x * kk(y), y, z * kk(y)]), sk));
    H.add(mesh(sphere((x, y, z) => { const a = ss(-.05, .05, y - HAIR[who](x, y, z)), st = who === 'grandpa' ? 0 : .010 * Math.sin(Math.atan2(x + .12, z + .2) * 46 + 5 * Math.sin(y * 3)) + .008 * Math.sin(Math.atan2(x + .12, z + .2) * 91 + y * 7), r = lerp(.86, 1.1 + st * ss(.98, .7, y), a); return [x * r, y * r + .02, z * r - .03]; }), hm));
    for (const s of [-1, 1]) { const e = mesh(new THREE.SphereGeometry(.2, 24, 16), sk); e.scale.set(.5, 1, .75); e.position.set(s * 1.02, -.08, who === 'grandpa' ? .06 : .02); H.add(e); }
    const blob = (r, x, y, z, m, sx = 1, sy = 1, sz = 1) => { const b = mesh(new THREE.SphereGeometry(r, 32, 24), m); b.position.set(x, y, z); b.scale.set(sx, sy, sz); H.add(b); return b; };
    if (who === 'maya') { const tie = paint('#ff5d8f'); for (const s of [-1, 1]) { blob(.13, s * 1.05, .2, -.3, tie); blob(.36, s * 1.32, -.06, -.34, hm, .85, 1.15, .85); blob(.24, s * 1.4, -.45, -.34, hm, .8, 1.15, .8); } const c = blob(.13, -.6, .72, .58, paint('#ff5d8f'), 1.5, .7, .4); c.lookAt(c.position.clone().multiplyScalar(9)); }
    if (who === 'mum') { blob(.42, 0, .5, -1.12, hm); const ear = paint('#ffd447'); for (const s of [-1, 1]) blob(.065, s * 1.07, -.34, .06, ear); }
    if (who === 'grandpa') { for (const s of [-1, 1]) { const m = blob(.2, s * .15, -.36, on(s * .15, -.36).z + .02, hm, 1.15, .52, .5); m.rotation.z = -s * .32; }
      for (const s of [-1, 1]) for (const [a, b, c, q] of [[1.0, .3, -.1, .2], [1.02, .08, -.3, .22], [.9, .45, -.35, .2]]) blob(q, s * a, b, c, hm);
      const gm = paint('#5a3a2a'); for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(.31, .024, 12, 48), gm); r.position.set(s * .37, .05, 1.06); r.rotation.y = s * .22; H.add(r); } const br = new THREE.Mesh(new THREE.CapsuleGeometry(.022, .12, 6, 10).rotateZ(Math.PI / 2), gm); br.position.set(0, .09, 1.12); H.add(br); }
    const n = new THREE.Mesh(new THREE.SphereGeometry(who === 'grandpa' ? .15 : .1, 24, 18), paint(L.nose, { shine: .3 })); n.position.copy(on(0, -.17)); n.scale.set(1.1, .85, .8); n.layers.set(1); H.add(n);
    const lash = paint('#24100e', { shine: 0 }), lidM = paint(L.skin, { shine: 0 });
    this.eyes = [-1, 1].map(s => { const e = new Eye(.27, lidM, ...L.iris), q = on(s * .37, .03); e.g.position.copy(q).add(V(0, 0, -.13)); e.g.rotation.y = s * .2; if (L.lash) { e.u.children[1].material = lash; e.u.children[1].scale.setScalar(1.03); for (let i = 0; i < 6; i++) { const a = (i / 5 - .5) * 1.9 + s * .35, l = mesh(new THREE.ConeGeometry(.012, .085, 8), lash); l.position.set(Math.sin(a) * .295, .02, Math.cos(a) * .295); l.rotation.set(Math.PI / 2 - .55, 0, 0); l.rotation.order = 'YXZ'; l.rotation.y = a; e.u.add(l); } } H.add(e.g); return e; });
    this.brow = [-1, 1].map(() => { const b = new Tube(who === 'grandpa' ? hm : dk, 20, 12); b.mesh.castShadow = false; H.add(b.mesh); return b; });
    this.mouth = new Mouth(on, -.5, dk, .02); H.add(this.mouth.g);
    const ck = document.createElement('canvas'); ck.width = ck.height = 64; const cx = ck.getContext('2d'), gr = cx.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); cx.fillStyle = gr; cx.fillRect(0, 0, 64, 64); const ct = new THREE.CanvasTexture(ck);
    for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(.42, .3), new THREE.MeshBasicMaterial({ map: ct, color: '#ff5a5a', transparent: true, opacity: .26, depthWrite: false })), q = on(s * .62, -.3); m.position.copy(q).multiplyScalar(1.03); m.lookAt(q.multiplyScalar(5)); m.layers.set(1); H.add(m); }
    const tm = new THREE.MeshPhysicalMaterial({ color: '#cfeeff', roughness: .03, clearcoat: 1, emissive: '#6fc4ff', emissiveIntensity: .35 }); this.tears = [-1, 1].map(() => { const b = new THREE.Mesh(new THREE.SphereGeometry(.055, 20, 16), tm); b.layers.set(1); b.visible = false; H.add(b); return b; });
    // body
    const lathe = (pts, m) => { const o = mesh(new THREE.LatheGeometry(new THREE.CatmullRomCurve3(pts.map(p => V(p[0], p[1], 0))).getPoints(40).map(p => new THREE.Vector2(Math.max(.001, p.x), p.y)), 48), m); o.material.side = THREE.DoubleSide; o.scale.z = .78; B.add(o); return o; };
    const { sh, hip, sw, hw } = L; lathe([[hw * .98, hip - .12], [hw, hip + .08], [lerp(hw, sw, .5) * .97, (hip + sh) / 2], [sw, sh - .16], [sw * .72, sh + .01], [.17, sh + .08]], top); lathe([[.02, hip - .3], [hw * .7, hip - .26], [hw * .97, hip - .08], [hw * .97, hip + .02]], low);
    const nk = mesh(new THREE.CylinderGeometry(.15, .17, .5, 24), sk); nk.position.y = sh + .14; B.add(nk); const col = mesh(new THREE.TorusGeometry(.19, .055, 12, 32).rotateX(Math.PI / 2), paint(who === 'maya' ? '#ffffff' : who === 'mum' ? '#fff0dc' : '#fdf3e4', { shine: 0 })); col.position.y = sh + .06; B.add(col);
    if (who !== 'maya') { const bt = paint('#fff3df'); for (let i = 0; i < 4; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(.045, 16, 12), bt); b.position.set(0, sh - .28 - i * .25, (lerp(sw, hw, i / 4)) * .78 + .0); B.add(b); } }
    else { const f = new THREE.Group(), w = paint('#ffffff', { shine: 0 }); for (let i = 0; i < 6; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(.05, 16, 12), w); b.position.set(Math.cos(i * 1.047) * .075, Math.sin(i * 1.047) * .075, 0); b.scale.z = .3; f.add(b); } const c = new THREE.Mesh(new THREE.SphereGeometry(.045, 16, 12), paint('#ff8a3c')); c.scale.z = .6; f.add(c); f.position.set(0, sh - .3, sw * .78 + .0); f.traverse(o => o.layers.set(1)); B.add(f); }
    this.arms = [-1, 1].map(s => { const a = new Tube(sk, 40, 16), c = new Tube(top, 30, 16); B.add(a.mesh, c.mesh); const h = new THREE.Group(), r = L.th * 1.12, p = mesh(new THREE.SphereGeometry(r, 24, 18), sk); p.scale.set(1, 1.1, .62); h.add(p); for (let i = 0; i < 4; i++) { const f = mesh(new THREE.CapsuleGeometry(r * .29, r * .75, 6, 12), sk); f.position.set((i - 1.5) * r * .5, r * (1.32 - .12 * Math.abs(i - 1.4)), r * .12); f.rotation.x = .3; h.add(f); } const th = mesh(new THREE.CapsuleGeometry(r * .3, r * .55, 6, 12), sk); th.position.set(-s * r * .95, r * .45, r * .3); th.rotation.z = s * .7; h.add(th); B.add(h); return { s, a, c, h }; });
    for (const s of [-1, 1]) { const b = mesh(new THREE.SphereGeometry(L.th * 1.32, 24, 18), top); b.position.set(s * L.sw * .84, L.sh - .13, 0); B.add(b); }
    L.leg = (L.hip - .28) / 2; this.legs = [-1, 1].map(s => { const a = new Tube(low, 40, 16), f = mesh(new THREE.SphereGeometry(L.th * 1.5, 24, 18), shoe); f.scale.set(.85, .7, 1.45); B.add(a.mesh, f); return { s, a, f }; });
    this.pose();
  }
  limb(A, T, l1, l2, pole) { const d = T.clone().sub(A), D = Math.min(d.length(), (l1 + l2) * .995), u = d.normalize(), k = (l1 * l1 - l2 * l2 + D * D) / (2 * D), h = Math.sqrt(Math.max(0, l1 * l1 - k * k)), p = pole.clone().addScaledVector(u, -pole.dot(u)).normalize(), E = A.clone().addScaledVector(u, k).addScaledVector(p, h), W = A.clone().addScaledVector(u, D); return { E, W, at: f => { if (f < .4) return A.clone().lerp(E, f / .5); if (f > .6) return E.clone().lerp(W, (f - .5) / .5); const q = (f - .4) / .2, a = A.clone().lerp(E, .8), b = E.clone().lerp(W, .2); return a.multiplyScalar((1 - q) ** 2).addScaledVector(E, 2 * q * (1 - q)).addScaledVector(b, q * q); } }; }
  // o: hands [L,R] (x,y,z in body space; L is the viewer's left), palm [L,R] rotation, feet, knee, lean, nod, turn, tilt, drop (sit), face values
  pose(o = {}) {
    const L = this.L, y0 = -(o.drop ?? 0); this.body.position.y = 0; this.body.rotation.set(o.lean ?? 0, 0, o.sway ?? 0);
    this.body.position.y = y0; const H = this.head; H.position.set(0, L.head, .04); H.rotation.set(o.nod ?? 0, o.turn ?? 0, o.tilt ?? 0, 'YXZ');
    this.arms.forEach((A, i) => { const s = A.s, S = V(s * L.sw * .86, L.sh - .14, 0), T = o.hands?.[i] ? V(...o.hands[i]) : V(s * (L.sw + .16), L.sh - L.arm * 1.85, .1), I = this.limb(S, T, L.arm, L.arm, o.elbow?.[i] ? V(...o.elbow[i]) : V(s * .8, -.6, -.5)); A.a.update(I.at, f => L.th * lerp(1, .72, f)); A.c.update(f => I.at(f * L.sleeve), f => L.th * lerp(1.22, L.sleeve > .5 ? 1.02 : 1.3, f)); A.h.position.copy(I.W); const d = I.W.clone().sub(I.E).normalize(); A.h.quaternion.setFromUnitVectors(V(0, 1, 0), d); if (o.palm?.[i]) A.h.rotation.set(...o.palm[i]); });
    this.legs.forEach((G, i) => { const s = G.s, A = V(s * L.hw * .5, L.hip - .12, 0), T = o.feet?.[i] ? V(...o.feet[i]) : V(s * L.hw * .52, .16 - y0, 0), I = this.limb(A, T, L.leg * 1.02, L.leg * 1.02, o.knee?.[i] ? V(...o.knee[i]) : V(0, .1, 1)); G.a.update(I.at, f => L.th * lerp(1.7, 1.15, f)); G.f.position.copy(I.W).add(V(0, -.04, L.th * .7)); });
    const lk = o.look ?? [0, 0], w = o.worry ?? 0, an = o.angry ?? 0; this.eyes.forEach((e, i) => e.set(lk[0], lk[1], (o.open ?? .92) * (o.blink ?? 1), o.sq ?? 0, (i ? -1 : 1) * (w * .22 - an * .3)));
    this.brow.forEach((B, i) => { const s = i ? 1 : -1, y = .42 + .13 * (o.brow ?? 0); B.update(f => { const x = lerp(.15, .62, f); return this.on(s * x, y + .06 * Math.sin(Math.PI * f) + (w * .2 - an * .22) * (.5 - f), 1.035); }, f => (this.who === 'grandpa' ? .062 : this.who === 'mum' ? .03 : .036) * Math.pow(Math.sin(Math.PI * clamp(f * .92 + .04)), .5)); });
    this.mouth.set((o.mw ?? .3) * .62, o.mo ?? 0, o.ms ?? .5, o.skew ?? 0); const tr = o.tears ?? 0; this.tears.forEach((b, i) => { b.visible = tr > 0; const s = i ? 1 : -1, y = lerp(-.2, -.52, tr); b.position.copy(this.on(s * .47, y, 1.02)); b.scale.set(1, 1.5, .5); });
  }
}
export { ss, mesh };
