// Confere cada exercício que roda código (Dart e telas) no motor de verdade, dentro do Chromium:
// o código inicial precisa FALHAR em algum teste (senão o exercício não ensina) e a solução precisa passar em todos.
// Também confere cada oficina: o ajuste inicial falha a meta e a solução cumpre.
// Uso: python3 -m http.server 8765 & node testes/codigo.mjs http://localhost:8765/
import fs from 'fs';
import { createRequire } from 'module';
import { simular, cumpre } from '../js/jogo/oficina.js';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const J = JSON.parse(fs.readFileSync(process.env.KOALA_JOGO || new URL('../conteudo/jogo.json', import.meta.url)));
// as soluções do projeto final não vão no jogo.json: vêm direto de ferramentas/projeto_final.py
if (J.projeto?.tarefas?.length && !J.projeto.tarefas[0].solucao) {
  const { execFileSync } = await import('child_process');
  const sol = JSON.parse(execFileSync('python3', ['-c', 'import json,sys; sys.path.insert(0, "ferramentas"); from projeto_final import PROJETO; print(json.dumps([t["solucao"] for t in PROJETO["tarefas"]]))'], { cwd: new URL('..', import.meta.url).pathname }).toString());
  J.projeto.tarefas.forEach((t, i) => { t.solucao = sol[i]; });
}
const lista = [];
const todas = [...Object.values(J.missoes).flatMap(m => [...m.etapas, m.transf, ...(m.revisao || [])].map((ex, i) => ({ ex, onde: `${m.id} #${i + 1}` }))),
  ...((J.projeto && J.projeto.tarefas) || []).map((ex, i) => ({ ex, onde: `projeto tarefa ${i + 1}` }))];
let falhas = 0, nLab = 0;
for (const { ex, onde } of todas) {
  if (!ex) continue;
  if (ex.tipo === 'lab') {
    nLab++;
    if (cumpre(ex.meta, simular(ex.oficina, ex.inicial))) { falhas++; console.log(`FALHA ${onde}: a oficina já começa cumprindo a meta`); }
    if (!cumpre(ex.meta, simular(ex.oficina, { ...ex.inicial, ...ex.solucao }))) { falhas++; console.log(`FALHA ${onde}: a solução da oficina não cumpre a meta`); }
  }
  if ((ex.tipo === 'dart' || ex.tipo === 'tela') && (!process.env.KOALA_SO || new RegExp(process.env.KOALA_SO).test(onde))) lista.push({ ex, onde });
}
const b = await chromium.launch();
const p = await b.newPage();
p.on('pageerror', e => console.log('erro na página:', e.message));
await p.goto(`${BASE}testes/vazio.html`);
const res = await p.evaluate(async (lista) => {
  const D = await import('../js/jogo/dart.js');
  const T = await import('../js/jogo/tela.js');
  async function provar(ex, codigo) {
    const fonte = D.conferirFonte(codigo, ex).filter(f => !f.ok).map(f => `código: ${f.pt}`);
    const r0 = await provar0(ex, codigo);
    return { ok: r0.ok && !fonte.length, motivo: [r0.motivo, ...fonte].filter(Boolean).join(' | ') };
  }
  async function provar0(ex, codigo) {
    if (ex.tipo === 'dart') {
      const { programa } = await D.montarTeste(codigo, ex.testes, { comWidgets: !!ex.widgets, preludio: ex.preludio || '' });
      const r = await D.rodar(programa, '_koalaTestes', 20000);
      if (!r.ok) return { ok: false, motivo: `${r.fase}: ${r.erro}` };
      const res = D.separarResultados(r.valor, ex.testes.length);
      const ruins = res.map((x, i) => (!x.erro && x.valor === ex.testes[i].espera ? null : `${ex.testes[i].expr} → ${x.erro ? 'erro ' + x.erro : x.valor} (esperado ${ex.testes[i].espera})`)).filter(Boolean);
      return { ok: !ruins.length, motivo: ruins.join(' | ') };
    }
    const { programa } = await D.montarTela(codigo, ex.widget, ex.toques, ex.preludio || '');
    const r = await D.rodar(programa, '_koalaTela', 20000);
    if (!r.ok) return { ok: false, motivo: `${r.fase}: ${r.erro}` };
    const arv = JSON.parse(r.valor);
    const medicoes = [];
    for (const c of ex.checagens) if (c.tipo === 'sem_estouro') for (const w of c.larguras || [320, 412]) {
      const tela = T.desenhar(arv, w, { escala: c.escala || 1 }); document.body.append(tela);
      medicoes.push({ ...T.medir(tela), w, escala: c.escala || 1, rot: `${w}` }); tela.remove();
    }
    const rs = ex.checagens.map(c => T.conferir(arv, c, c.tipo === 'sem_estouro' ? medicoes.filter(m => (c.larguras || [320, 412]).includes(m.w) && m.escala === (c.escala || 1)) : medicoes));
    return { ok: rs.every(x => x.ok), motivo: rs.filter(x => !x.ok).map(x => x.pt).join(' | ') };
  }
  const out = [];
  for (const { ex, onde } of lista) {
    const ini = await provar(ex, ex.inicial), sol = await provar(ex, ex.solucao);
    out.push({ onde, ini, sol });
  }
  return out;
}, lista);
for (const r of res) {
  if (process.env.KOALA_VER) console.log(`${r.onde} inicial: ${r.ini.motivo.slice(0, 160)}`);
  if (r.ini.ok) { falhas++; console.log(`FALHA ${r.onde}: o código inicial já passa em tudo`); }
  if (!r.sol.ok) { falhas++; console.log(`FALHA ${r.onde}: a solução não passa: ${r.sol.motivo}`); }
}
await b.close();
console.log(`código: ${res.length} exercícios de Dart e telas, ${nLab} oficinas, ${falhas} falhas`);
if (falhas) process.exit(1);
