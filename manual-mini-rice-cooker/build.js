// Render manual.html -> PDF (single pages) + check overflow + PNG previews
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ deviceScaleFactor: 2 });
  await pg.goto('file://' + path.resolve(__dirname, 'manual.html'));
  await pg.waitForLoadState('networkidle');
  const over = await pg.$$eval('.page', ps => ps.map((p, i) => {
    const r = p.getBoundingClientRect(); let max = 0;
    p.querySelectorAll('*').forEach(e => { if (e.closest('.folio,.foot-logo,.cut-v')) return; const q = e.getBoundingClientRect(); if (q.height) max = Math.max(max, q.bottom - r.top); });
    const lim = r.height - (p.classList.contains('cover') ? 0 : 30);  // keep clear of folio (~8mm)
    return max > lim ? `page ${i + 1}: overflow ${(max - lim).toFixed(0)}px` : null;
  }).filter(Boolean));
  console.log(over.length ? over.join('\n') : 'no overflow');
  await pg.pdf({ path: path.resolve(__dirname, process.argv[2] || 'out/pages.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
