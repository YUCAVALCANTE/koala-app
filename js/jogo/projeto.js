// Koala.app: projeto final. A pessoa monta o app de serviços de Kora, tarefa por tarefa, escrevendo Dart e telas
// conferidos pelo motor (70 pontos), e defende três decisões (30 pontos). Aprova com a nota mínima E com o mínimo
// de pontos de código: não dá para passar só com as decisões. O código de cada tarefa fica salvo no aparelho.
// Aprovado, entra em missoes['projeto-final'] = { concluida, nota } (o banco confere no certificado).
import { t, tx, L } from './i18n.js';
import { h, rico, fala, anunciar, limpar } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { contexto, montarExercicio } from './exercicios.js';
import { koalaVivo as mascoteVivo } from './mascote.js';
import { som } from './sons.js';
import { ev } from './metricas.js';
import { totalFeitas } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';

export function pontosDeCodigo(P, reg) { return P.tarefas.reduce((s, tf, k) => s + (reg?.tarefas?.[k] ? tf.pontos : 0), 0); }

export function telaProjeto(C, raiz) {
  const P = C.projeto;
  if (totalFeitas(C) < C.ordem.length) { location.hash = '#/'; return; }
  const F = abrirFoco(raiz, { rotuloFechar: L('Fechar o projeto', 'Close the project') });
  const vivo = mascoteVivo({ classe: 'no-palco' });
  const balao = h('div', { class: 'balao', role: 'status' });
  F.lado.append(h('div', { class: 'lado-base' }, balao, vivo.el));
  const dizer = txt => limpar(balao).append(rico(txt));
  const reg = () => { const m = E.missao('projeto-final'); m.tarefas ||= {}; m.codigos ||= {}; return m; };
  const escolhas = [];
  const antes = idsGanhas(C, E.estado());
  const totalCod = P.tarefas.reduce((s, x) => s + x.pontos, 0);
  const etapas = P.tarefas.length + P.decisoes.length;

  function abertura() {
    F.progresso(0);
    const r = reg();
    limpar(F.corpo).append(h('div', { class: 'pj-capa', 'aria-hidden': 'true' },
        h('img', { class: 'pj-med', src: 'img/mundos/projeto.webp', alt: '', width: 150, height: 150 }),
        h('img', { class: 'pj-bicho', src: 'img/bichos/lurdes.webp', alt: '', width: 130, height: 130 }),
        h('img', { class: 'pj-bicho pj-pipo', src: 'img/bichos/pipo.webp', alt: '', width: 110, height: 110 })),
      h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, tx(P.titulo)),
      fala('koala', rico(P.cenario)), h('section', { class: 'ideia' }, h('h2', {}, L('Como funciona', 'How it works')), rico(P.como),
        h('p', {}, L(`Para aprovar: ${P.minimo} pontos no total e pelo menos ${P.minimoCodigo} dos ${totalCod} pontos de código.`, `To pass: ${P.minimo} points in total and at least ${P.minimoCodigo} of the ${totalCod} code points.`))),
      h('ol', { class: 'pj-tarefas' }, P.tarefas.map((tf, k) => h('li', { class: r.tarefas[k] ? 'feita' : '' },
        h('button', { type: 'button', class: 'pj-ir', onclick: () => tarefa(k) },
          h('span', { class: 'pj-tit' }, tx(tf.titulo)), h('span', { class: 'pj-pts' }, r.tarefas[k] ? L(`✓ ${tf.pontos} pontos`, `✓ ${tf.pontos} points`) : L(`${tf.pontos} pontos`, `${tf.pontos} points`)))))));
    const feitos = pontosDeCodigo(P, r);
    dizer(feitos ? L(`Você já tem ${feitos} de ${totalCod} pontos de código. Continue de onde parou.`, `You already have ${feitos} of ${totalCod} code points. Pick up where you left off.`)
      : L('Sem solução pronta aqui: as dicas existem, mas o código é seu.', 'No ready-made solution here: hints exist, but the code is yours.'));
    const prox = P.tarefas.findIndex((_, k) => !r.tarefas[k]);
    limpar(F.botoes).append(
      h('button', { type: 'button', class: 'btn ouro', onclick: () => (prox >= 0 ? tarefa(prox) : (escolhas.length = 0, decisao(0))) }, prox >= 0 ? L(prox ? 'Continuar a montagem' : 'Começar a montar', prox ? 'Keep building' : 'Start building') : L('Defender as decisões', 'Defend the decisions')));
    F.corpo.querySelector('h1').focus();
  }

  function tarefa(k) {
    F.progresso(k / etapas);
    const tf = P.tarefas[k], r = reg();
    const ex = { ...tf, inicial: r.codigos[k] ?? tf.inicial };
    const x = montarExercicio(ex);
    const retorno = h('div', { class: 'retorno', hidden: true });
    let pista = 0;
    limpar(F.corpo).append(h('p', { class: 'kicker' }, `${t('projeto')} · ${L('tarefa', 'task')} ${k + 1}/${P.tarefas.length} · ${tf.pontos} ${L('pontos', 'points')}`),
      h('h1', { tabindex: '-1' }, tx(tf.titulo)), rico(tf.enunciado, 'p', { class: 'sub' }), tf.apoio ? rico(tf.apoio, 'p', { class: 'apoio' }) : null,
      (tf.contexto || []).map(contexto), x.el, retorno);
    dizer(r.tarefas[k] ? L('Essa já passou. Pode melhorar o código e rodar de novo.', 'This one already passed. You can improve the code and run it again.') : L('Rode quantas vezes quiser. Os pontos entram quando tudo passar.', 'Run it as many times as you like. The points count when everything passes.'));
    const guardar = () => { if (x.codigo) { r.codigos[k] = x.codigo(); E.salvar(); } };
    const bDica = h('button', { type: 'button', class: 'btn couro', onclick: () => {
      if (pista < (tf.pistas || []).length) { dizer(tf.pistas[pista]); pista++; if (pista >= tf.pistas.length) bDica.disabled = true; anunciar(balao.textContent); }
    } }, t('pedirDica'));
    const bVer = h('button', { type: 'button', class: 'btn ouro', onclick: () => {
      guardar();
      const res = x.conferir();
      retorno.hidden = false;
      if (res.vazio) { retorno.className = 'retorno aviso'; limpar(retorno).append(h('p', { class: 'retorno-tit' }, res.vazio)); anunciar(res.vazio); return; }
      ev('resposta', { licao: 'projeto-final', exercicio: `projeto.${k + 1}`, acertou: !!res.ok, detalhe: res.detalhe });
      if (res.ok) {
        r.tarefas[k] = true; E.salvar();
        retorno.className = 'retorno ok'; retorno.setAttribute('role', 'status');
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, L(`Passou: +${tf.pontos} pontos`, `Passed: +${tf.pontos} points`)), rico(tf.explica));
        vivo.reagir('feliz'); som.certo();
        const prox = P.tarefas.findIndex((_, j) => !r.tarefas[j]);
        limpar(F.botoes).append(h('button', { type: 'button', class: 'btn couro', onclick: abertura }, L('Ver todas as tarefas', 'See all tasks')),
          h('button', { type: 'button', class: 'btn ouro', onclick: () => (prox >= 0 ? tarefa(prox) : (escolhas.length = 0, decisao(0))) }, prox >= 0 ? L('Próxima tarefa', 'Next task') : L('Defender as decisões', 'Defend the decisions')));
        F.botoes.querySelector('.ouro').focus();
      } else {
        retorno.className = 'retorno nao'; retorno.setAttribute('role', 'alert');
        limpar(retorno).append(h('p', { class: 'retorno-tit' }, t('ainda')), res.msg ? h('p', {}, res.msg) : null);
        vivo.reagir('pensa'); som.erro();
      }
      anunciar(retorno.textContent);
    } }, t('verificar'));
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn couro', onclick: () => { guardar(); abertura(); } }, L('Voltar às tarefas', 'Back to tasks')), bDica, bVer);
    F.corpo.querySelector('h1').focus();
  }

  function decisao(i) {
    F.progresso((P.tarefas.length + i) / etapas);
    const d = P.decisoes[i];
    const x = montarExercicio({ tipo: 'escolha', enunciado: d.enunciado, opcoes: d.opcoes });
    const aviso = h('p', { class: 'retorno aviso', hidden: true, role: 'status' });
    limpar(F.corpo).append(h('p', { class: 'kicker' }, `${t('projeto')} · ${L('decisão', 'decision')} ${i + 1}/${P.decisoes.length} · ${tx(d.tema)}`),
      rico(d.enunciado, 'h1', { tabindex: '-1' }), (d.contexto || []).map(contexto), x.el, aviso);
    dizer(d.fala || L('Aqui não há dica: defenda o que você montou.', 'No hints here: defend what you built.'));
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn ouro', onclick: () => {
      const marcada = [...F.corpo.querySelectorAll('input[type=radio]')].findIndex(r => r.checked);
      if (marcada < 0) { aviso.hidden = false; aviso.textContent = t('escolhaUma'); return; }
      escolhas[i] = marcada;
      i + 1 < P.decisoes.length ? decisao(i + 1) : parecer();
    } }, L('Registrar a decisão', 'Record the decision')));
    F.corpo.querySelector('h1').focus();
  }

  function parecer() {
    F.progresso(1);
    const r = reg();
    const cod = pontosDeCodigo(P, r);
    const dec = P.decisoes.reduce((s, d, k) => s + d.opcoes[escolhas[k]].pontos, 0);
    const nota = cod + dec;
    const aprovado = nota >= P.minimo && cod >= P.minimoCodigo;
    ev('resposta', { licao: 'projeto-final', acertou: aprovado, detalhe: `nota ${nota} codigo ${cod}` });
    if (aprovado) {
      r.nota = Math.max(r.nota || 0, nota);
      E.concluirMissao('projeto-final');
      E.registrarAtividade(); E.salvar();
      som.fim(); vivo.reagir('feliz');
    } else vivo.reagir('pensa');
    const novas = novasDesde(C, E.estado(), antes);
    const motivo = cod < P.minimoCodigo ? L(`Faltam pontos de código: ${cod} de ${P.minimoCodigo} necessários.`, `Code points missing: ${cod} of the ${P.minimoCodigo} needed.`) : null;
    limpar(F.corpo).append(h('p', { class: 'kicker' }, t('projeto')),
      h('h1', { tabindex: '-1' }, aprovado ? L('O app de Kora está de pé', 'The Kora app is up and running') : L('Ainda falta um pedaço', 'A piece is still missing')),
      h('p', { class: 'fim-xp' }, L(`Nota: ${nota} de 100 (código ${cod}/${totalCod}, decisões ${dec}/30; mínimo ${P.minimo})`, `Score: ${nota} out of 100 (code ${cod}/${totalCod}, decisions ${dec}/30; minimum ${P.minimo})`)),
      motivo ? h('p', { class: 'retorno aviso' }, motivo) : null,
      avisoNovas(novas),
      h('ol', { class: 'parecer' }, P.decisoes.map((d, k) => { const o = d.opcoes[escolhas[k]]; const max = Math.max(...d.opcoes.map(x => x.pontos)); return h('li', { class: o.pontos === max ? 'cheio' : 'parcial' },
        h('p', { class: 'par-tit' }, `${tx(d.tema)} · ${o.pontos}/${max}`), rico(o.porque)); })),
      P.bancada ? h('section', { class: 'ideia pj-bancada' }, h('h2', {}, L('Leve para o seu computador', 'Take it to your computer')), rico(P.bancada), passosBancada()) : null);
    dizer(aprovado ? L('Modelos, regras, estado, rede e tela, tudo testado. Agora roda no seu aparelho.', 'Models, rules, state, network and screen, all tested. Now run it on your device.')
      : L('Leia o parecer e volte às tarefas que faltam. A nota que vale é a melhor.', 'Read the feedback and go back to the missing tasks. Your best score is the one that counts.'));
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn couro', onclick: abertura }, L('Voltar às tarefas', 'Back to tasks')),
      aprovado ? h('a', { class: 'btn ouro', href: '#/certificado' }, t('certificado')) : null);
    F.corpo.querySelector('h1').focus();
    anunciar(F.corpo.querySelector('h1').textContent);
  }
  // a trilha da bancada acontece no computador da pessoa: o jogo não tem como conferir, então é uma lista que ela marca
  function passosBancada() {
    const r = reg(); r.bancada ||= {};
    if (!(P.bancada_passos || []).length) return null;
    return h('fieldset', { class: 'pj-passos' }, h('legend', {}, L('Trilha da bancada (marque o que já fez no seu computador)', 'Workbench trail (tick what you have done on your computer)')),
      P.bancada_passos.map((p, k) => { const id = `bp-${k}`; const cx = h('input', { type: 'checkbox', id, checked: !!r.bancada[k], onchange: () => { r.bancada[k] = cx.checked; E.salvar(); } });
        return h('div', { class: 'pj-passo' }, cx, h('label', { for: id }, h('span', { class: 'pj-mundo' }, L(`Mundo ${p.mundo}`, `World ${p.mundo}`)), ' ', rico(p.texto, 'span'))); }));
  }
  abertura();
}
