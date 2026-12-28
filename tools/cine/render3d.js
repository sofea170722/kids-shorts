// Render an episode's scene3d.js. Usage:
//   node tools/render3d.js <episode dir> still out_prefix t1 t2 ...     -> out_prefix_<t>.jpg
//   node tools/render3d.js <episode dir> video out.mp4 DURATION [t0]    -> 3D layer without captions
// scene3d.js: export default (canvas, w, h) => update   where update(t) draws the frame at time t.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), os = require('os'), { spawn } = require('child_process');
const [ep, mode, out, ...rest] = process.argv.slice(2), W = +(process.env.W3D || 720), H = +(process.env.H3D || Math.round(W * 16 / 9)), FPS = 30;
const T3 = path.join(os.homedir(), '.kit3d/node_modules/three');
const srv = http.createServer((q, r) => {
  const u = q.url.split('?')[0];
  if (u === '/') { r.setHeader('content-type', 'text/html'); return r.end(`<body style="margin:0"><canvas id=c width=${W} height=${H}></canvas><script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/","kit3d":"/kit3d.js","toon3d":"/toon3d.js"}}</script><script type=module>import f from '/scene3d.js';window.upd=await f(document.getElementById('c'),${W},${H});window.shot=t=>{upd(t);return document.getElementById('c').toDataURL('image/jpeg',.95).slice(23)};window.ready=1</script>`); }
  const f = u.startsWith('/three/') ? path.join(T3, path.normalize(u.slice(7))) : u === '/pbr.js' || u === '/kit3d.js' || u === '/toon3d.js' ? path.join(__dirname, u.slice(1)) : /^\/[\w-]+\.js$/.test(u) ? path.join(ep, u.slice(1)) : null;
  if (!f || !fs.existsSync(f)) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', 'text/javascript'); fs.createReadStream(f).pipe(r);
});
(async () => {
  await new Promise(k => srv.listen(0, '127.0.0.1', k));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: W, height: H } });
  p.on('console', m => m.type() === 'error' && console.error(m.text())); p.on('pageerror', e => { console.error(e.message); process.exit(1); });
  await p.goto(`http://127.0.0.1:${srv.address().port}/`); await p.waitForFunction('window.ready', null, { timeout: 90000 });
  const shot = async t => Buffer.from(await p.evaluate(t => shot(t), t), 'base64'), T0 = Date.now();
  if (mode === 'still') for (const t of rest) fs.writeFileSync(`${out}_${t}.jpg`, await shot(+t));
  else {
    const t0 = +(rest[1] || 0), n = Math.round((+rest[0] - t0) * FPS), ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', '' + FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < n; i++) { if (!ff.stdin.write(await shot(t0 + i / FPS))) await new Promise(k => ff.stdin.once('drain', k)); if (i % 150 === 149) console.log(`${i + 1}/${n} frames, ${((Date.now() - T0) / (i + 1)).toFixed(0)} ms each`); }
    ff.stdin.end(); if (await new Promise(k => ff.on('close', k))) process.exit(1);
  }
  await b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
