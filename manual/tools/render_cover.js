const { chromium } = require('playwright');
(async () => {
  const [,, html, pdf, png] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 2 });
  await p.goto('file://' + html, { waitUntil: 'networkidle' });
  await p.pdf({ path: pdf, format: 'Letter', printBackground: true, preferCSSPageSize: true });
  if (png) await p.screenshot({ path: png, fullPage: false });
  await b.close();
})();
