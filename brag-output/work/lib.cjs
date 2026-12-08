const { chromium } = require('playwright');
const path = require('path');
const V = path.join(__dirname, 'vendor');
const MAP = [
  [/cdn\.jsdelivr\.net\/npm\/d3@7\/dist\/d3\.min\.js/, V + '/d3-7.9.2/package/dist/d3.min.js'],
  [/cdn\.jsdelivr\.net\/npm\/d3-sankey@0\.12\.3\/dist\/d3-sankey\.min\.js/, V + '/d3-sankey-0.12.3/package/dist/d3-sankey.min.js'],
];
async function open(opts = {}) {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY, bypass: 'localhost,127.0.0.1' } });
  const ctx = await b.newContext({ viewport: opts.viewport || { width: 1440, height: 900 }, deviceScaleFactor: opts.dpr || 2, colorScheme: opts.scheme || 'light', reducedMotion: opts.reduced ? 'reduce' : 'no-preference' });
  await ctx.route(/cdn\.jsdelivr\.net/, async (route) => {
    const u = route.request().url();
    for (const [re, f] of MAP) if (re.test(u)) return route.fulfill({ path: f });
    const m = u.match(/@tabler\/icons-webfont@3\.7\.0\/dist\/(.*?)(\?.*)?$/);
    if (m) return route.fulfill({ path: V + '/tabler-icons-webfont-3.7.0/package/dist/' + m[1] });
    return route.abort();
  });
  await ctx.route(/finwire|\/api\//, r => r.abort());
  const p = await ctx.newPage();
  p.on('console', m => { if (m.type() === 'error') console.log('ERR', m.text().slice(0, 160)); });
  return { b, ctx, p };
}
module.exports = { open };
