// Fabrique les titres en images transparentes (1080 x 1920), dans le style des réels du salon.
// Usage : node textes.js <fichier.json> <dossier de sortie>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [, , specFile, outDir] = process.argv;
const spec = JSON.parse(fs.readFileSync(specFile, 'utf8'));
const fonts = path.resolve(__dirname, '../assets/fonts');
const logo = 'data:image/png;base64,' + fs.readFileSync(path.resolve(__dirname, '../assets/logo.png')).toString('base64');
const b64 = f => fs.readFileSync(path.join(fonts, f)).toString('base64');
const html = t => `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:A;font-weight:100 900;font-stretch:62% 125%;src:url(data:font/woff2;base64,${b64('Archivo-normal.woff2')}) format("woff2")}
html,body{margin:0;width:1080px;height:1920px;background:transparent}
.b{position:absolute;left:70px;right:70px;top:${t.y || 1270}px;text-align:center;color:#fff;font-family:A;transform:translateY(-50%)}
.t{font-weight:900;font-stretch:125%;font-size:${t.size || 58}px;line-height:1.08;letter-spacing:-.01em;text-transform:uppercase;text-shadow:0 2px 18px rgba(0,0,0,.55),0 0 2px rgba(0,0,0,.4)}
.s{margin-top:16px;font-weight:400;font-stretch:100%;font-size:30px;letter-spacing:.2em;text-transform:uppercase;opacity:.9;text-shadow:0 1px 10px rgba(0,0,0,.6)}
img{display:block;margin:0 auto 34px;width:${t.logoW || 420}px}
</style><div class="b">${t.logo ? `<img src="${logo}">` : ''}<div class="t">${t.title.replace(/\n/g, '<br>')}</div>${t.sub ? `<div class="s">${t.sub}</div>` : ''}</div>`;
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const t of spec.texts) {
    await p.setContent(html(t));
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(outDir, t.id + '.png'), omitBackground: true });
  }
  await b.close();
})();
