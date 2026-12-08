// Render brosur.html -> PDF cetak (2 sisi, 315x148 mm) + cek teks yang keluar panel
// Pemakaian: node build.js [input.html] [output.pdf]
const { chromium } = require('playwright');
const path = require('path');
const inp = process.argv[2] || 'brosur.html';
const out = process.argv[3] || 'out/Brosur_Finito_RC-001_Lite.pdf';
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.goto('file://' + path.resolve(__dirname, inp));
  await pg.waitForLoadState('networkidle');
  const over = await pg.$$eval('.panel', ps => ps.map((p, i) => {
    const r = p.getBoundingClientRect(); let max = 0;
    p.querySelectorAll('*').forEach(e => { const q = e.getBoundingClientRect(); if (q.height) max = Math.max(max, q.bottom - r.top); });
    const lim = r.height - 20; // ~5 mm bebas di atas pita bawah
    return max > lim ? `panel ${i + 1}: lebih ${(max - lim).toFixed(0)}px` : null;
  }).filter(Boolean));
  console.log(over.length ? over.join('\n') : 'semua panel muat');
  await pg.pdf({ path: path.resolve(__dirname, out), preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
