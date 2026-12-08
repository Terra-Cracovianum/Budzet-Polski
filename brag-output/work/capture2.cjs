const { open } = require('./lib.cjs');
const S = __dirname + '/shots/';
(async () => {
  const { b, p } = await open({ dpr: 2, reduced: true });
  await p.goto('http://localhost:8765/', { waitUntil: 'networkidle' });
  await p.waitForTimeout(2500);
  await p.click('#tab-tree'); await p.waitForTimeout(2000);
  const box = await p.locator('#panel-tree .chart-card').boundingBox();
  await p.mouse.click(box.x + 120, box.y + 140); await p.waitForTimeout(2500);
  await p.locator('#dzial-detail').screenshot({ path: S + 'c-sheet.png' });
  await b.close();
})();
