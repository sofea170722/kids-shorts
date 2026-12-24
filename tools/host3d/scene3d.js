// Ollie hosts the weekly long video, widescreen. One timeline, cut into clips: 0-12 s talking, 12-18 s thinking, 18-26 s cheering.
// Render: W3D=1600 H3D=900 node tools/render3d.js tools/host3d video assets/host/talk.mp4 12   (think.mp4: 18 12, cheer.mp4: 26 18)
import { THREE, V, clamp, io, rng, lerp, toonStage, garden, patio, ToonOllie } from 'toon3d';
export default async (canvas, w, h) => {
  const S = toonStage(canvas, w, h), bg = garden(S); patio(S); const O = new ToonOllie(), R = rng(4); S.scene.add(O.g); O.g.position.set(-2.5, 0, 0.6);
  const conf = [...Array(60)].map((_, i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(0.13, 0.08, 0.02), new THREE.MeshBasicMaterial({ color: ['#ff4d5e', '#ffd22e', '#2f6bff', '#25b567', '#ff8ec4'][i % 5] })); m.layers.set(1); m.a = [lerp(-5, 4.5, R()), R(), lerp(-1.5, 1, R()), R() * 6]; S.scene.add(m); return m; });
  const blinks = [...Array(12)].map((_, i) => 1.9 + i * 2.31);
  return t => {
    bg(t); const think = t >= 12 && t < 18 ? 1 : 0, joy = t >= 18 ? 1 : 0, talk = !think && !joy ? 1 : 0, u = t - 18, hi = talk * io(t / 0.25) * (1 - io((t - 1.6) / 0.4));
    O.g.position.y = joy * 0.3 * Math.abs(Math.sin(u * 6)) * (1 - io((u - 1.8) / 0.6));
    O.update(t, { look: think ? [0.7 * Math.sin((t - 12) * 1.6), 0.8] : [0.35, 0.05], turn: 0.16 + 0.05 * Math.sin(t * 1.2), tilt: think * -0.13 + 0.04 * Math.sin(t * 1.9), nod: talk * 0.04 * Math.sin(t * 5), open: 0.92, squeeze: joy * (u < 2.4 ? 0.95 : 0), blink: joy && u < 2.4 ? 1 : blinks.reduce((m, a) => Math.min(m, Math.abs(t - a) < 0.09 ? Math.abs(t - a) / 0.09 : 1), 1), browD: think * 0.9, brow: joy * 0.8,
      mw: 0.32, mo: clamp(talk * 0.6 * Math.abs(Math.sin(t * 10.5)) * (0.65 + 0.35 * Math.sin(t * 2.3)) + joy * (u < 2.4 ? 0.7 : 0.55 * Math.abs(Math.sin(t * 10.5)))), ms: think ? 0.2 : 0.6, armL: Math.max(joy * (1 - io((u - 2.2) / 0.6)), hi), armR: joy * (1 - io((u - 2.2) / 0.6)) + think * 0.55, wave: 0.5 * (hi + joy) });
    conf.forEach((m, i) => { const q = u - m.a[1] * 0.8; m.visible = joy === 1 && q > 0 && q < 3.4; m.position.set(m.a[0] + 0.2 * Math.sin(q * 3 + i), 5 - 1.9 * q, m.a[2]); m.rotation.set(q * 4 + m.a[3], q * 3, i); });
    S.look(V(0.2, 2.5, 13), V(0, 1.75, 0), 27); S.render();
  };
};
