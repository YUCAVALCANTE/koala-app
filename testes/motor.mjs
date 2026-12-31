// O motor do Dart (cerca de 1 MB) pode demorar a chegar. O download não conta no limite de 6 segundos do programa:
// 1) com o motor 8 s atrasado, o código certo passa na primeira tentativa, com um download só, e a tela avisa que está baixando;
// 2) um laço que não termina continua sendo interrompido, e o programa seguinte roda;
// 3) se o motor não chega, a mensagem fala da internet, nada conta como erro da pessoa, e tentar de novo funciona.
// Uso: node testes/motor.mjs http://localhost:8765/   (servidor na raiz do repositório)
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
let falhas = 0, oks = 0;
const ok = (cond, msg) => { if (cond) oks++; else { falhas++; console.log('  FALHOU:', msg); } };

const b = await chromium.launch();
async function pagina(rota) {
  const ctx = await b.newContext({ locale: 'pt-BR', serviceWorkers: 'block' });
  const p = await ctx.newPage(), motor = { pedidos: 0 };
  p.on('pageerror', e => ok(false, `erro na página: ${e.message}`));
  await ctx.route('**/js/motor/motor.wasm', r => { motor.pedidos++; return rota(r, motor.pedidos); });
  await p.goto(`${BASE}testes/vazio.html`);
  await p.evaluate(async () => {
    const { montarExercicio } = await import('../js/jogo/exercicios.js');
    const ex = { tipo: 'dart', inicial: 'int dobro(int n) => n * 2;', testes: [{ expr: 'dobro(4)', espera: '8', rotulo: { pt: 'dobro de 4', en: 'double of 4' } }] };
    window.ex = montarExercicio(ex); document.body.append(window.ex.el);
  });
  return { p, motor, rodar: () => p.click('.ed-rodar'), saida: p.locator('.ed-saida') };
}
const espera = ms => new Promise(r => setTimeout(r, ms));

{ // 1 e 2
  const { p, motor, rodar, saida } = await pagina(async r => { await espera(8000); await r.continue(); });
  await rodar();
  ok(/Baixando o Dart/.test(await saida.innerText()), 'enquanto o motor chega, a tela avisa que está baixando');
  await p.waitForSelector('.ed-placar, .ed-erro', { timeout: 30000 });
  ok(/1 de 1 testes/.test(await saida.innerText()), `motor 8 s atrasado: o código certo passa (veio: ${await saida.innerText()})`);
  ok(motor.pedidos === 1, `um download só (foram ${motor.pedidos})`);
  ok((await p.evaluate(() => window.ex.conferir())).ok === true, 'a resposta certa é aceita');
  const r = await p.evaluate(async () => {
    const D = await import('../js/jogo/dart.js'), t0 = Date.now();
    const laco = await D.rodar('int main() { while (true) {} }', 'main', 1500), ms = Date.now() - t0;
    return { laco, ms, depois: await D.rodar('int main() => 7;', 'main') };
  });
  ok(r.laco.fase === 'tempo' && r.ms < 6000, `laço sem fim é interrompido (${JSON.stringify(r.laco)}, ${r.ms} ms)`);
  ok(r.depois.ok, `depois do laço, o próximo programa roda (${JSON.stringify(r.depois)})`);
}
{ // 3
  const { p, rodar, saida } = await pagina((r, n) => (n <= 2 ? r.abort() : r.continue()));
  await espera(500); // o primeiro pedido, que adianta o download, já falhou
  await rodar(); await p.waitForSelector('.ed-erro', { timeout: 30000 });
  ok(/não terminou de baixar/i.test(await saida.innerText()), `sem motor, a mensagem fala da internet (veio: ${await saida.innerText()})`);
  ok(!!(await p.evaluate(() => window.ex.conferir())).vazio, 'sem motor, não conta como resposta errada');
  await rodar(); await p.waitForSelector('.ed-placar', { timeout: 30000 });
  ok(/1 de 1 testes/.test(await saida.innerText()), 'tentar de novo funciona');
}
await b.close();
console.log(`${oks} conferências ok, ${falhas} falharam`);
process.exit(falhas ? 1 : 0);
