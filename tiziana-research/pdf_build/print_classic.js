// Print the classic-layout note in one of two passes that share a layout:
//   first: page 1 alone, with small margins and no running header or footer
//   rest:  pages 2 onwards, with the three-part running header and a page-number footer
// Fixed-height pages are checked for clipped content before printing.
// usage: node print_classic.js <in.html> <out.pdf> first|rest '<header json>'
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [, , input, output, mode, hjson = '{}'] = process.argv;
  if (!['first', 'rest'].includes(mode)) throw new Error('mode must be first or rest');
  const H = JSON.parse(hjson);
  const browser = await chromium.launch();
  // viewport = the printed content width (8.5in - 2 x 0.65in at 96 px/in), so the overflow check sees print widths
  const page = await browser.newPage({ viewport: { width: 691, height: 1000 } });
  await page.goto('file://' + path.resolve(input), { waitUntil: 'networkidle' });
  await page.emulateMedia({ media: 'print' });
  if (mode === 'first') await page.evaluate(() => document.documentElement.classList.add('first'));
  await page.evaluate(() => document.fonts.ready);

  const over = await page.evaluate((m) => {
    const out = [];
    for (const el of document.querySelectorAll(`[data-fixed="${m}"] [data-clip]`)) {
      if (el.scrollHeight > el.clientHeight + 1) out.push(`${el.className}: ${el.scrollHeight}px > ${el.clientHeight}px`);
    }
    return out;
  }, mode);
  if (over.length) {
    console.error('Content clipped on a fixed page:\n' + over.join('\n'));
    process.exit(2);
  }

  const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const headerTemplate = `<div style="width:100%; padding:0 0.65in; font-family: Inter, sans-serif; color:#191919;">
    <div style="display:flex; justify-content:space-between; align-items:flex-start; font-size:8.5px; line-height:1.4; padding-top:0.36in;">
      <div style="width:2.5in;"><div style="font-weight:600;">${esc(H.left1)}</div><div style="color:#666;">${esc(H.left2)}</div></div>
      <div style="width:2.3in;"><div style="font-weight:700; color:#0e3d7e;">${esc(H.mid1)}</div><div>${esc(H.mid2)}</div></div>
      <div style="width:2.4in; text-align:right; font-size:10.5px; font-weight:700; letter-spacing:0.16em; text-transform:uppercase; color:#0e3d7e; padding-top:1px;">${esc(H.brand)}</div>
    </div></div>`;
  const footerTemplate = `<div style="width:100%; padding:0 0.65in 0.06in; font-family: Inter, sans-serif; font-size:7.5px; color:#666; display:flex; justify-content:space-between; align-items:flex-end;">
    <span>${esc(H.foot)}</span><span class="pageNumber" style="font-size:9px; color:#191919;"></span></div>`;

  const side = { left: '0.65in', right: '0.65in' };
  const opts = mode === 'first'
    ? { pageRanges: '1', displayHeaderFooter: false, margin: { top: '0.42in', bottom: '0.45in', ...side } }
    : { pageRanges: '2-9999', displayHeaderFooter: true, headerTemplate, footerTemplate,
        margin: { top: '0.95in', bottom: '0.7in', ...side } };
  await page.pdf({ path: output, format: 'Letter', printBackground: true, ...opts });
  await browser.close();
  console.log('wrote', output, `(${mode})`);
})().catch((e) => { console.error(e); process.exit(1); });
