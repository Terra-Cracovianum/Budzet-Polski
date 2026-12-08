const { open } = require('./lib.cjs');
const fs = require('fs');
(async () => {
  const FPS = 30, DUR = 22, NF = FPS * DUR;
  const { b, p } = await open({ dpr: 1, viewport: { width: 1920, height: 1080 } });
  await p.goto('http://localhost:8765/brag-output/work/comp.html', { waitUntil: 'networkidle' });
  if (!(await p.evaluate(() => window.ready()))) throw new Error('fonts not loaded');
  fs.mkdirSync(__dirname + '/frames', { recursive: true });
  for (let f = 0; f < NF; f++) {
    await p.evaluate((t) => window.render(t), f / FPS);
    await p.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {}))));
    await p.screenshot({ path: `${__dirname}/frames/f${String(f).padStart(4, '0')}.png` });
  }
  await b.close();
  console.log('frames', NF);
})();
