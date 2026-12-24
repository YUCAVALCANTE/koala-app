// Ajudante dos testes: responde cada tipo de exercício pela interface, usando a resposta certa do conteúdo.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
export const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
export const C = JSON.parse(fs.readFileSync(path.join(RAIZ, 'conteudo/jogo.json'), 'utf8'));
const tx = (o, l = 'pt') => typeof o === 'string' ? o : o[l];
import { OFICINAS } from '../js/jogo/oficina.js';
import { execFileSync } from 'child_process';
export const CHAVE = 'koala-app:v1';
// as soluções do projeto final não vão no jogo.json: vêm de ferramentas/projeto_final.py
export const SOL_PROJETO = JSON.parse(execFileSync('python3', ['-c', 'import json,sys; sys.path.insert(0, "ferramentas"); from projeto_final import PROJETO; print(json.dumps([t["solucao"] for t in PROJETO["tarefas"]]))'], { cwd: RAIZ }).toString());
const limpa = s => s.replace(/\*\*|`/g, '').replace(/\s+/g, ' ').trim();

export async function responder(p, ex, certo = true) {
  const corpo = p.locator('.foco-corpo');
  if (ex.tipo === 'escolha') {
    const i = ex.opcoes.findIndex(o => o.certa === certo);
    await corpo.locator('.fichas label').nth(i).click();
  } else if (ex.tipo === 'multipla') {
    for (const [i, o] of ex.opcoes.entries()) if (o.certa) await corpo.locator('.fichas label').nth(i).click();
  } else if (ex.tipo === 'classificar') {
    for (const [i, it] of ex.itens.entries()) {
      let k = ex.categorias.findIndex(c => c.id === it.cat);
      if (!certo && i === 0) k = (k + 1) % ex.categorias.length; // erra de propósito o primeiro item
      await corpo.locator('fieldset.item-cl').nth(i).locator('.gaveta-op').nth(k).click();
    }
  } else if (ex.tipo === 'ordenar') {
    const certos = ex.itens.map(o => limpa(tx(o)));
    for (let pos = 0; pos < certos.length; pos++) {
      for (let g = 0; g < 20; g++) {
        const atuais = (await corpo.locator('.ord-item .ft').allTextContents()).map(limpa);
        const onde = atuais.indexOf(certos[pos]);
        if (onde < 0) throw new Error('item de ordenar não encontrado: ' + certos[pos]);
        if (onde === pos) break;
        await corpo.locator('.ord-item').nth(onde).locator('.ord-btn').first().click();
      }
    }
  } else if (ex.tipo === 'lab') {
    // oficina: aplica a solução nos ajustes, marca uma previsão e testa
    const cfg = { ...ex.inicial, ...ex.solucao };
    for (const [i, k] of ex.controles.entries()) {
      const vals = OFICINAS[ex.oficina].controles[k];
      await corpo.locator('.lab-campo').nth(i).locator('.gaveta-op').nth(vals.findIndex(v => String(v) === String(cfg[k]))).click();
    }
    await corpo.locator('.of-palpite input').first().check();
    await corpo.locator('.of-prever button').click();
    await corpo.locator('.of-placar', { hasText: /previsão|prediction/ }).waitFor({ timeout: 5000 });
  } else if (ex.tipo === 'linha') {
    await corpo.locator('.cd-alvo').nth(certo ? ex.certa - 1 : (ex.certa === 1 ? 1 : 0)).click();
  } else if (ex.tipo === 'dart' || ex.tipo === 'tela') {
    await escreverCodigo(p, certo ? ex.solucao : ex.inicial);
  } else if (ex.tipo === 'numero') {
    await corpo.locator('input.num-campo').fill(String(ex.resposta).replace('.', ','));
  } else throw new Error('tipo ' + ex.tipo);
}

// digita o código no editor, roda (testes ou montar a tela) e espera o resultado do motor
export async function escreverCodigo(p, codigo) {
  const corpo = p.locator('.foco-corpo');
  await corpo.locator('textarea.ed-texto').fill(codigo);
  await corpo.locator('.ed-rodar').click();
  await corpo.locator('.ed-saida .ed-placar, .ed-saida .ed-erro').first().waitFor({ timeout: 90000 });
}

export const botao = (p, nome) => p.locator('.piso-botoes .btn', { hasText: nome });

// Joga uma missão inteira; devolve a página na tela de fim
export async function jogarMissao(p, base, id, { aoExercicio } = {}) {
  const mi = C.missoes[id];
  // começa do início da missão (sem retomar de onde parou) e recarrega a página
  await p.evaluate(m => { try { const e = JSON.parse(localStorage.getItem('koala-app:v1')); if (e?.missoes?.[m]) { e.missoes[m].passo = 0; localStorage.setItem('koala-app:v1', JSON.stringify(e)); } } catch { /* nada */ } }, id).catch(() => {});
  await p.goto(`${base}?m=${id}#/missao/${id}`);
  await botao(p, 'Começar a missão').click();
  for (const [k, ex] of [...mi.etapas, mi.transf].entries()) {
    await p.locator('.foco-corpo h1').waitFor();
    if (aoExercicio) await aoExercicio(ex, k);
    await responder(p, ex);
    await botao(p, 'Verificar').click();
    await p.locator('.retorno.ok').waitFor({ timeout: 5000 }).catch(async () => {
      throw new Error(`${id} exercício ${k + 1} (${ex.tipo}) não ficou certo: ${await p.locator('.retorno').textContent().catch(() => '')}`);
    });
    await botao(p, 'Seguir').click();
  }
  await botao(p, 'Anotar e concluir').click();
  await p.locator('.fim').waitFor();
}

export async function fazerProjeto(p, base) {
  await p.goto(`${base}#/projeto`);
  await p.locator('.foco-corpo h1').waitFor();
  await p.locator('.piso-botoes .btn.ouro').click();
  for (const [k] of C.projeto.tarefas.entries()) {
    await p.locator('.foco-corpo textarea.ed-texto').waitFor();
    await escreverCodigo(p, SOL_PROJETO[k]);
    await botao(p, 'Verificar').click();
    await p.locator('.retorno.ok').waitFor({ timeout: 5000 }).catch(async () => {
      throw new Error(`projeto tarefa ${k + 1} não passou: ${await p.locator('.foco-corpo').textContent().catch(() => '')}`.slice(0, 600));
    });
    await p.locator('.piso-botoes .btn.ouro').click();
  }
  for (const d of C.projeto.decisoes) {
    const melhor = d.opcoes.reduce((m, o, i) => o.pontos > d.opcoes[m].pontos ? i : m, 0);
    await p.locator('.foco-corpo .fichas label').nth(melhor).click();
    await botao(p, 'Registrar a decisão').click();
  }
  await p.locator('.parecer').waitFor();
}
