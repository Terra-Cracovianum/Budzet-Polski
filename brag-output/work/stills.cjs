const { open } = require('./lib.cjs');
(async () => {
  const times = process.argv.slice(2).map(Number);
  const { b, p } = await open({ dpr: 1, viewport: { width: 1920, height: 1080 } });
  await p.goto('http://localhost:8765/brag-output/work/comp.html', { waitUntil: 'networkidle' });
  console.log('fonts ok:', await p.evaluate(() => window.ready()));
  require('fs').mkdirSync(__dirname + '/stills', { recursive: true });
  for (const t of times) {
    await p.evaluate((t) => window.render(t), t);
    await p.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {}))));
    await p.screenshot({ path: `${__dirname}/stills/t${t.toFixed(2)}.png` });
  }
  await b.close();
})();
