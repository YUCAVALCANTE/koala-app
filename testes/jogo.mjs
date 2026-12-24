// Joga o Koala.app inteiro pela interface, no Chromium: as 37 missões em ordem, com cada tipo de exercício
// (escolhas, linha, oficina com previsão, Dart e telas rodando no motor de verdade), erra de propósito para ver o retorno,
// usa as dicas, confere o mapa da vila, diário, revisão, "Já sei um pouco", projeto final (tarefas de código e decisões)
// e certificado; também PT/EN e celular.
// Uso: node testes/jogo.mjs http://localhost:8765/   (KOALA_MISSOES=m01a,m03b joga só essas, para testar rápido)
import { createRequire } from 'module';
import { C, CHAVE, jogarMissao, fazerProjeto, responder, botao } from './ajudante.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const SO = process.env.KOALA_MISSOES ? process.env.KOALA_MISSOES.split(',') : null;
const N = C.ordem.length;
let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };

const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR' });
const p = await ctx.newPage();
p.setDefaultTimeout(15000);
const erros = [];
p.on('pageerror', e => erros.push(e.message));
p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|ERR_/.test(m.text())) erros.push(m.text()); });

// início
await p.goto(BASE);
await p.locator('.entrada h1').waitFor();
ok(await p.locator('.casa-mundo[data-mundo]').count() === 12, 'mapa com 12 mundos');
ok(await p.locator('.casa-mundo.travado[data-mundo]').count() === 11, 'só o primeiro mundo aberto no começo');
ok(await p.locator('.mapa-projeto').count() === 1, 'projeto final no mapa');
ok(await p.locator('.voltar-cf[href="/code-fauna/"]').count() === 1, 'botão de voltar à Code Fauna no topo');
ok(await p.locator('a[href="/code-fauna/privacidade/"]').count() >= 1, 'link de privacidade no rodapé');

// primeira missão: errar, pedir dica, depois acertar
const m1 = C.missoes.m01a;
await p.goto(`${BASE}#/missao/m01a`);
await botao(p, 'Começar a missão').click();
await botao(p, 'Verificar').click();
ok(await p.locator('.retorno.aviso').count() === 1, 'verificar sem responder avisa');
await responder(p, m1.etapas[0], false);
await botao(p, 'Verificar').click();
ok(await p.locator('.retorno.nao').count() === 1, 'resposta errada mostra o retorno de erro');
ok((await p.locator('.balao').textContent()).length > 10, 'a Koala dá a primeira dica sozinha depois do erro');
await p.locator('.piso-botoes .btn').first().click();
await p.locator('.piso-botoes .btn').first().click();
ok(await p.locator('.balao .balao-tit').count() === 1, 'a última dica mostra o raciocínio');

// exercício de Dart: o código inicial falha nos testes e a solução só abre depois de 3 tentativas
const idDart = C.ordem.find(id => C.missoes[id].etapas.some(e => e.tipo === 'dart'));
const kDart = C.missoes[idDart].etapas.findIndex(e => e.tipo === 'dart');
await p.evaluate(([ch, m, k]) => { const e = JSON.parse(localStorage.getItem(ch) || '{}'); e.missoes ||= {}; e.missoes[m] = { ...(e.missoes[m] || {}), passo: k + 1 }; localStorage.setItem(ch, JSON.stringify(e)); }, [CHAVE, idDart, kDart]);
await p.goto(`${BASE}#/missao/${idDart}`); await p.reload();
const temDart = await p.locator('.foco-corpo textarea.ed-texto').waitFor({ timeout: 8000 }).then(() => true).catch(() => false);
if (temDart) {
  await responder(p, C.missoes[idDart].etapas[kDart], false);
  ok(await p.locator('.ed-testes .falhou').count() > 0, 'o código inicial falha em algum teste do motor');
  await botao(p, 'Verificar').click();
  for (let i = 0; i < 3; i++) await p.locator('.piso-botoes .btn').first().click();
  ok(/3 tentativas|3 attempts/.test(await p.locator('.balao').textContent()), 'a solução só abre depois de 3 tentativas');
} else console.log('  (aviso: não consegui abrir direto o passo de Dart; ele é jogado na rodada completa)');

// todas as missões, em ordem
const tipos = new Set();
for (const id of SO || C.ordem) {
  const t0 = Date.now();
  if (SO) { // modo rápido: as missões anteriores contam como feitas, para a missão pedida abrir
    const antes = C.ordem.slice(0, C.ordem.indexOf(id));
    await p.evaluate(([ch, ids]) => { const e = JSON.parse(localStorage.getItem(ch) || '{}'); e.missoes ||= {}; for (const m of ids) e.missoes[m] = { ...(e.missoes[m] || {}), concluida: true, concluidaEm: Date.now(), etapas: e.missoes[m]?.etapas || [] }; localStorage.setItem(ch, JSON.stringify(e)); }, [CHAVE, antes]);
  }
  await jogarMissao(p, BASE, id, { aoExercicio: ex => tipos.add(ex.tipo) });
  ok(await p.locator('.fim h1').textContent() === 'Missão concluída', `${id} concluída`);
  if (process.env.KOALA_VER) console.log(`  ${id} em ${((Date.now() - t0) / 1000).toFixed(1)} s`);
}
if (!SO) {
  ok(['escolha', 'multipla', 'classificar', 'ordenar', 'lab', 'linha', 'dart', 'tela'].every(t => tipos.has(t)), `todos os tipos jogados (${[...tipos].join(', ')})`);
  const st = await p.evaluate(ch => JSON.parse(localStorage.getItem(ch)), CHAVE);
  ok(C.ordem.every(id => st.missoes[id]?.concluida), `progresso salvo com as ${N} missões`);
  ok(st.xp > 1000, `XP acumulado (${st.xp})`);

  // mapa completo, mundo, diário
  await p.goto(BASE);
  await p.locator('.entrada h1').waitFor();
  ok(await p.locator('.casa-mundo.completo[data-mundo]').count() === 12, 'as 12 casas completas');
  await p.goto(`${BASE}#/mundo/5`);
  ok(await p.locator('.cap.concluida').count() === C.mundos[4].missoes.length, 'mundo 5 com todas as missões concluídas');
  await p.goto(`${BASE}#/diario`);
  ok(await p.locator('.diario li').count() === N, `diário com ${N} regras`);

  // projeto final e certificado
  await fazerProjeto(p, BASE);
  ok(/de pé|up and running/.test(await p.locator('.foco-corpo h1').textContent()), 'projeto final aprovado com as tarefas e as melhores decisões');
  ok(await p.locator('.pj-passos input[type=checkbox]').count() === (C.projeto.bancada_passos || []).length, 'trilha da bancada no fim do projeto');
  await p.goto(`${BASE}#/conquistas`);
  ok(await p.locator('.selos li.ganho').count() >= 6, 'selos ganhos');
  await p.goto(`${BASE}#/certificado`);
  await p.locator('.certificado').waitFor();
  ok((await p.locator('.cert-texto').textContent()).includes(`${N} missões`), `certificado com as ${N} missões`);

  // revisão (fichas vencidas: volta a data de conclusão em 2 dias)
  await p.evaluate(ch => { const e = JSON.parse(localStorage.getItem(ch)); for (const m of Object.values(e.missoes)) if (m.concluidaEm) m.concluidaEm -= 2 * 86400000; localStorage.setItem(ch, JSON.stringify(e)); }, CHAVE);
  await p.goto(`${BASE}#/revisao`); await p.reload();
  await p.locator('.foco-corpo h1').waitFor();
  ok(await p.locator('.foco-corpo .piso-botoes .btn, .piso-botoes .btn').count() >= 1, 'revisão mostra uma ficha');
}

// "Já sei um pouco" num navegador limpo libera o ato 2
const ctx2 = await b.newContext({ viewport: { width: 390, height: 844 }, locale: 'pt-BR', isMobile: true, hasTouch: true });
const q = await ctx2.newPage();
q.on('pageerror', e => erros.push(e.message));
await q.goto(`${BASE}#/diagnostico/2`);
const revs = C.ordem.flatMap(id => C.missoes[id].revisao.filter(r => r.tipo === 'escolha'));
const limpa = s => s.replace(/\*\*|`/g, '').replace(/\s+/g, ' ').trim();
for (let i = 0; i < 4; i++) {
  await q.locator('.foco-corpo h1').waitFor();
  const tit = limpa(await q.locator('.foco-corpo h1').textContent());
  const ex = revs.find(r => limpa(r.enunciado.pt) === tit);
  ok(!!ex, `ficha do diagnóstico reconhecida: ${tit.slice(0, 50)}`);
  await q.locator('.foco-corpo .fichas label').nth(ex ? ex.opcoes.findIndex(o => o.certa) : 0).click();
  await q.locator('.piso-botoes .btn').click();
}
await q.goto(BASE);
await q.locator('.entrada h1').waitFor();
ok(await q.locator('a[href="#/mundo/4"]').count() === 1, 'diagnóstico liberou o ato 2');
ok(await q.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'celular sem rolagem lateral');

// inglês
await q.goto(`${BASE}?lang=en`);
await q.locator('.entrada h1').waitFor();
ok(/Start|Continue/.test(await q.locator('.entrada .btn').first().textContent()), 'inglês pelo ?lang=en');
ok(await q.evaluate(() => document.documentElement.lang) === 'en', 'lang="en" no html');

ok(!erros.length, 'sem erros de JavaScript: ' + erros.join(' | '));
await b.close();
console.log(`jogo: ${oks} verificações certas, ${falhas} falhas`);
process.exit(falhas ? 1 : 0);
