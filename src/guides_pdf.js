// Convertit src/guides_html/*.html en PDF dans site/guides/ (Chromium via Playwright).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const root = path.resolve(__dirname, '..');
  const src = path.join(root, 'src/guides_html'), out = path.join(root, 'site/guides');
  fs.mkdirSync(out, { recursive: true });
  const names = { pme: 'guide-ia-pme', ceo: 'guide-ia-dirigeants', finance: 'guide-ia-financiers', avocats: 'guide-ia-avocats' };
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [slug, file] of Object.entries(names)) {
    await p.goto('file://' + path.join(src, slug + '.html'));
    await p.pdf({ path: path.join(out, file + '.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log(file + '.pdf');
  }
  const fiches = ['audit-flash','audit-approfondi','formation-ia','accompagnement-ia','referent-ia','conferences'];
  const fo = path.join(root, 'site/fiches'); fs.mkdirSync(fo, { recursive: true });
  for (const f of fiches) {
    await p.goto('file://' + path.join(src, 'fiche-' + f + '.html'));
    await p.pdf({ path: path.join(fo, 'fiche-' + f + '.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log('fiche-' + f + '.pdf');
  }
  await b.close();
})();
