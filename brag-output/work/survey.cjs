const { open } = require('./lib.cjs');
(async () => {
  const { b, p } = await open({ dpr: 1 });
  await p.goto('http://localhost:8765/', { waitUntil: 'networkidle' });
  await p.waitForTimeout(2500);
  await p.screenshot({ path: __dirname + '/shots/s-overview-full.png', fullPage: true });
  for (const v of ['tree', 'flow', 'type', 'trends', 'taxes', 'exec']) {
    await p.click('#tab-' + v); await p.waitForTimeout(2500);
    await p.screenshot({ path: __dirname + '/shots/s-' + v + '.png', fullPage: true });
  }
  await b.close();
})();
