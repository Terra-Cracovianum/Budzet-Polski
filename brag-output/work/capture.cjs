const { open } = require('./lib.cjs');
const S = __dirname + '/shots/';
(async () => {
  const { b, p } = await open({ dpr: 2, reduced: true, viewport: { width: 1440, height: 900 } });
  await p.goto('http://localhost:8765/', { waitUntil: 'networkidle' });
  await p.waitForTimeout(3000);
  await p.screenshot({ path: S + 'c-overview.png' });                       // hero viewport
  await p.locator('#ticker').screenshot({ path: S + 'c-ticker.png' });
  // spending map
  await p.click('#tab-tree'); await p.waitForTimeout(2500);
  await p.mouse.move(5, 5);
  await p.screenshot({ path: S + 'c-tree-view.png' });
  await p.locator('#panel-tree .chart-card').screenshot({ path: S + 'c-tree.png' });
  const box = await p.locator('#panel-tree .chart-card').boundingBox();
  console.log('treebox', JSON.stringify(box));
  // click the biggest tile (top-left)
  await p.mouse.click(box.x + 120, box.y + 140); await p.waitForTimeout(2500);
  await p.mouse.move(5, 5);
  await p.locator('#panel-tree .chart-card').screenshot({ path: S + 'c-tree-drill.png' });
  await p.screenshot({ path: S + 'c-tree-drill-view.png' });
  const sheet = await p.evaluate(() => { const e=[...document.querySelectorAll('[class*=sheet]')].filter(x=>x.offsetWidth>300 && !x.className.includes('backdrop')); return e.map(x=>x.id+'|'+x.className); });
  console.log('sheet', JSON.stringify(sheet));
  await p.keyboard.press('Escape'); await p.waitForTimeout(1200);
  // flow
  await p.click('#tab-flow'); await p.waitForTimeout(3500);
  await p.screenshot({ path: S + 'c-flow-view.png', fullPage: true });
  await p.locator('#panel-flow .chart-card').screenshot({ path: S + 'c-flow.png' });
  await p.locator('#ins-flow').screenshot({ path: S + 'c-flow-ins.png' });
  // taxes typing states
  await p.click('#tab-taxes'); await p.waitForTimeout(2500);
  await p.screenshot({ path: S + 'c-taxes-view.png', fullPage: true });
  const card = p.locator('#tax-input').locator('xpath=ancestor::section[contains(@class,"card")]');
  for (const v of ['5', '50', '500', '5000', '8000']) {
    await p.fill('#tax-input', v); await p.dispatchEvent('#tax-input', 'input');
    await p.waitForTimeout(900); await p.mouse.move(5, 5);
    await card.screenshot({ path: S + 'c-tax-' + v + '.png' });
  }
  await p.fill('#tax-input', ''); await p.dispatchEvent('#tax-input', 'input'); await p.waitForTimeout(700);
  await card.screenshot({ path: S + 'c-tax-empty.png' });
  await p.locator('#tax-kpis').screenshot({ path: S + 'c-tax-kpis.png' });
  await b.close();
})();
