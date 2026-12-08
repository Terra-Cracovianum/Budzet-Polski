const { open } = require('./lib.cjs');
(async () => {
  const { b, p } = await open({ dpr: 2, reduced: false });
  await p.goto('http://localhost:8765/', { waitUntil: 'networkidle' });
  await p.waitForFunction(() => document.body.classList.contains('is-loaded'));
  await p.waitForTimeout(3500);
  await p.mouse.move(5, 895);
  await p.screenshot({ path: __dirname + '/shots/c-overview.png' });
  await b.close();
})();
