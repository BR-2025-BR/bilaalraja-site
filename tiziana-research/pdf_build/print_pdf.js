// Render the research-note HTML to a Letter PDF with running header/footer.
// usage: node print_pdf.js <input.html> <output.pdf> "<header left>" "<header right>" "<footer note>"
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [, , input, output, hLeft = '', hRight = '', fNote = ''] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(input), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);

  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const base = 'font-family: Inter, sans-serif; font-size: 7.5px; color: #666666; width: 100%; padding: 0 0.6in;';
  const headerTemplate = `<div style="${base} display:flex; justify-content:space-between; border-bottom: 0.5px solid #c2c2c2; padding-bottom: 4px; margin: 0 0.6in; width: calc(100% - 1.2in); padding-left:0; padding-right:0;">
      <span style="font-weight:600; color:#0e3d7e;">${esc(hLeft)}</span><span>${esc(hRight)}</span></div>`;
  const footerTemplate = `<div style="${base} display:flex; justify-content:space-between; margin: 0 0.6in; width: calc(100% - 1.2in); padding-left:0; padding-right:0;">
      <span>${esc(fNote)}</span><span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>`;

  await page.pdf({
    path: output,
    format: 'Letter',
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate,
    footerTemplate,
    margin: { top: '0.62in', bottom: '0.6in', left: '0.6in', right: '0.6in' },
  });
  await browser.close();
  console.log('wrote', output);
})().catch((e) => { console.error(e); process.exit(1); });
