// node render-lote.cjs <pasta> [escala]: renderiza cada <nome>.svg da lista.txt em <nome>.png (transparente se pedido)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [, , dir, esc] = process.argv; const b = await chromium.launch();
  const p = await b.newPage({ deviceScaleFactor: +(esc || 2) });
  for (const l of fs.readFileSync(path.join(dir, 'lista.txt'), 'utf8').trim().split('\n')) {
    const [nome, w, h, tr] = l.split(' ');
    await p.setViewportSize({ width: +w, height: +h });
    await p.setContent(`<html><body style="margin:0;background:transparent">${fs.readFileSync(path.join(dir, nome + '.svg'), 'utf8')}</body></html>`);
    await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(dir, nome + '.png'), omitBackground: tr === '1', clip: { x: 0, y: 0, width: +w, height: +h } });
  }
  await b.close();
})();
