const { chromium } = require('playwright');
(async () => {
  const [,, html, pdf, tocjson] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + html, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.querySelectorAll('table').forEach(t => { if (t.rows.length <= 10) t.style.breakInside = 'avoid'; }));
  if (tocjson) {
    const map = JSON.parse(require('fs').readFileSync(tocjson,'utf8'));
    await p.evaluate(m => { document.querySelectorAll('nav#TOC a').forEach(a => {
      const id = a.getAttribute('href').slice(1); if (m[id]) { const s=document.createElement('span'); s.className='pg'; s.textContent=m[id]; a.appendChild(s);} }); }, map);
  }
  await p.pdf({ path: pdf, format: 'Letter', printBackground: true, outline: true, tagged: true, preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7.5pt;width:100%;padding:0 0.75in;color:#5b6673;font-family:Inter,sans-serif;display:flex;justify-content:space-between"><span>GEN TURN 36CS (Mitsubishi) Operator Manual</span><span>Expand Machinery</span></div>',
    footerTemplate: '<div style="font-size:8pt;width:100%;text-align:center;color:#5b6673;font-family:Inter,sans-serif"><span class="pageNumber"></span></div>' });
  await b.close();
})();
