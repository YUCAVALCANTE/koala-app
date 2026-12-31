// Koala.app: os tipos de exercício. Cada um monta a sua área e sabe conferir a própria resposta.
//   escolha     uma opção certa entre três ou quatro (rádio nativo, com o porquê de cada opção)
//   multipla    marcar todas as opções que valem (caixas de marcar)
//   classificar pôr cada item num grupo (um grupo de rádios por item)
//   ordenar     pôr em ordem com Subir e Descer (etapas de um processo)
//   lab         oficina: um pedaço de app Flutter simulado (js/jogo/oficina.js), com código Dart gerado e prévia do celular
//   linha       ler código: apontar a linha que responde à pergunta
//   dart        escrever Dart de verdade; o motor em WebAssembly roda e os testes conferem o comportamento
//   tela        montar uma tela com widgets do Flutter; o jogo desenha em várias larguras e confere
//   numero      calcular um valor (forma de tensor, derivada, perda, parâmetros)
// Contextos (antes das opções): recibos, tabela, nota, ficha e fluxo.
import { t, tx, L } from './i18n.js';
import { h, s, rico, numeroBR } from './ui.js';
import { simular, cumpre, OFICINAS, ROTULOS, NOMES } from './oficina.js';
import { rodar, montarTeste, montarTela, separarResultados, explicarErro, aquecer, conferirFonte } from './dart.js';
import { desenhar, medir, conferir as conferirTela } from './tela.js';

let serie = 0;
const novoId = p => `${p}-${++serie}`;

// ---------- contextos ----------
export function contexto(c) {
  if (c.tipo === 'recibos') return h('div', { class: 'recibos' }, c.itens.map(r => h('div', { class: 'recibo' }, h('b', {}, tx(r.rot)), h('span', {}, tx(r.val)))));
  if (c.tipo === 'tabela') return tabela(c.colunas, c.linhas, c.legenda);
  if (c.tipo === 'nota') return h('div', { class: 'nota-papel' }, c.titulo ? h('p', { class: 'nota-tit' }, tx(c.titulo)) : null, rico(c.texto));
  if (c.tipo === 'ficha') return h('dl', { class: 'ficha-cat' }, c.titulo ? h('p', { class: 'nota-tit' }, tx(c.titulo)) : null,
    c.linhas.map(([k, v]) => h('div', {}, h('dt', {}, tx(k)), h('dd', {}, tx(v)))));
  if (c.tipo === 'fluxo') return fluxo(c);
  if (c.tipo === 'codigo') return blocoCodigo(tx(c.texto), c.titulo || c.arquivo);
  return null;
}

function tabela(colunas, linhas, legenda, marcar) {
  return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(legenda) || L('Tabela', 'Table') },
    h('table', { class: 'tab-papel' },
      legenda ? h('caption', {}, tx(legenda)) : null,
      h('thead', {}, h('tr', {}, colunas.map(c => h('th', { scope: 'col' }, tx(c))))),
      h('tbody', {}, linhas.map((l, i) => {
        const tr = h('tr', {}, l.map(v => v === '' || v == null
          ? h('td', { class: 'vazio' }, h('span', { 'aria-hidden': 'true' }, '—'), h('span', { class: 'visualmente-oculto' }, L('vazio', 'empty')))
          : h('td', { class: typeof v === 'number' ? 'num' : null }, typeof v === 'number' ? numeroBR(v) : tx(v))));
        if (marcar) marcar(tr, i);
        return tr;
      }))));
}

// Linhagem desenhada como papel preso: colunas de caixas ligadas da esquerda para a direita
function fluxo(c) {
  return h('figure', { class: 'fluxo' },
    h('ol', { class: 'fluxo-cols' }, c.colunas.map(col => h('li', {}, h('ul', {}, col.map(n => h('li', { class: `no${n.destaque ? ' destaque' : ''}` }, tx(n.t))))))),
    c.legenda ? h('figcaption', {}, tx(c.legenda)) : null);
}

// ---------- fichas (rádio e caixa) ----------
function fichas(tipo, opcoes, nome, rotulo) {
  const lista = h('div', { class: 'fichas', role: tipo === 'radio' ? 'radiogroup' : 'group', 'aria-label': rotulo });
  const inputs = opcoes.map((o, i) => {
    const id = novoId('op');
    const inp = h('input', { type: tipo, id, name: nome, value: String(i), class: 'visualmente-oculto' });
    lista.append(h('label', { class: `ficha ficha-${tipo}`, for: id }, inp, h('span', { class: 'l', 'aria-hidden': 'true' }, 'ABCDEFG'[i]), rico(o.texto, 'span', { class: 'ft' }), h('span', { class: 'marc', 'aria-hidden': 'true' })));
    return inp;
  });
  return { lista, inputs };
}

// ---------- tipos ----------
const TIPOS = {
  escolha(ex) {
    const { lista, inputs } = fichas('radio', ex.opcoes, novoId('esc'), tx(ex.enunciado));
    return {
      el: lista, focar: () => inputs[0],
      conferir() {
        const i = inputs.findIndex(x => x.checked);
        if (i < 0) return { vazio: t('escolhaUma') };
        const o = ex.opcoes[i];
        return { ok: !!o.certa, porque: o.porque, detalhe: `opcao ${'ABCDEFG'[i]}` };
      },
      travar() { inputs.forEach(x => { x.disabled = true; }); },
    };
  },
  multipla(ex) {
    const { lista, inputs } = fichas('checkbox', ex.opcoes, novoId('mul'), tx(ex.enunciado));
    return {
      el: h('div', {}, h('p', { class: 'instrucao' }, L('Marque todas as que valem.', 'Mark every one that applies.')), lista), focar: () => inputs[0],
      conferir() {
        const marc = inputs.map(x => x.checked);
        if (!marc.some(Boolean)) return { vazio: t('escolhaAlgo') };
        const faltam = ex.opcoes.filter((o, i) => o.certa && !marc[i]).length;
        const sobram = ex.opcoes.filter((o, i) => !o.certa && marc[i]).length;
        if (!faltam && !sobram) return { ok: true };
        const msg = [faltam ? L(`Falta marcar ${faltam}.`, `${faltam} still unmarked.`) : '', sobram ? L(`${sobram} marcada${sobram > 1 ? 's' : ''} não vale${sobram > 1 ? 'm' : ''}.`, `${sobram} marked one${sobram > 1 ? 's don\'t' : ' doesn\'t'} apply.`) : ''].join(' ').trim();
        return { ok: false, quase: faltam + sobram === 1, msg, detalhe: `faltam ${faltam} sobram ${sobram}` };
      },
      travar() { inputs.forEach(x => { x.disabled = true; }); },
    };
  },
  classificar(ex) {
    const grupos = ex.itens.map((it, i) => {
      const nome = novoId('cl');
      const radios = ex.categorias.map(c => {
        const id = novoId('cat');
        const r = h('input', { type: 'radio', name: nome, id, value: c.id, class: 'visualmente-oculto' });
        return { r, lab: h('label', { class: 'gaveta-op', for: id }, r, h('span', {}, tx(c.nome))) };
      });
      const fs = h('fieldset', { class: 'item-cl' }, h('legend', {}, rico(it.texto, 'span')), h('div', { class: 'gavetas-op' }, radios.map(x => x.lab)));
      return { fs, radios, it };
    });
    return {
      el: h('div', { class: 'classificar' }, grupos.map(g => g.fs)), focar: () => grupos[0].radios[0].r,
      conferir() {
        const esc = grupos.map(g => g.radios.find(x => x.r.checked)?.r.value);
        if (esc.some(v => !v)) return { vazio: t('classifiqueTodos') };
        const erradas = grupos.filter((g, i) => esc[i] !== g.it.cat);
        grupos.forEach((g, i) => g.fs.classList.toggle('errado', esc[i] !== g.it.cat));
        if (!erradas.length) return { ok: true };
        return { ok: false, quase: erradas.length === 1, msg: L(`${erradas.length} ${erradas.length > 1 ? 'itens estão na gaveta errada' : 'item está na gaveta errada'} (marcados em vermelho).`, `${erradas.length} item${erradas.length > 1 ? 's are' : ' is'} in the wrong drawer (marked in red).`), detalhe: `erradas ${erradas.length}` };
      },
      travar() { grupos.forEach(g => { g.fs.classList.remove('errado'); g.radios.forEach(x => { x.r.disabled = true; }); }); },
    };
  },
  ordenar(ex) {
    // embaralha de um jeito fixo (sempre o mesmo para a mesma missão) e nunca deixa já na ordem certa
    const n = ex.itens.length;
    let semente = JSON.stringify(ex.itens).length + n * 7919;
    const sorte = () => { semente = (semente * 1103515245 + 12345) % 2147483648; return semente / 2147483648; };
    const ordem = ex.itens.map((_, i) => i);
    for (let i = n - 1; i > 0; i--) { const j = Math.floor(sorte() * (i + 1)); [ordem[i], ordem[j]] = [ordem[j], ordem[i]]; }
    if (ordem.every((x, i) => x === i)) ordem.reverse();
    const lista = h('ol', { class: 'ordenar' });
    let travado = false;
    const pintar = (foco) => {
      lista.replaceChildren(...ordem.map((idx, pos) => {
        const cima = h('button', { type: 'button', class: 'ord-btn', disabled: pos === 0 || travado, 'aria-label': `${t('ordemCima')}: ${tx(ex.itens[idx])}`, onclick: () => mover(pos, -1) }, h('span', { 'aria-hidden': 'true' }, '▲'));
        const baixo = h('button', { type: 'button', class: 'ord-btn', disabled: pos === n - 1 || travado, 'aria-label': `${t('ordemBaixo')}: ${tx(ex.itens[idx])}`, onclick: () => mover(pos, 1) }, h('span', { 'aria-hidden': 'true' }, '▼'));
        return h('li', { class: 'ord-item' }, h('span', { class: 'ord-n', 'aria-hidden': 'true' }, String(pos + 1)), rico(ex.itens[idx], 'span', { class: 'ft' }), h('span', { class: 'ord-acoes' }, cima, baixo));
      }));
      if (foco) {
        const [pos, dir] = foco;
        const alvo = lista.children[pos]?.querySelectorAll('button')[dir < 0 ? 0 : 1];
        (alvo && !alvo.disabled ? alvo : lista.children[pos]?.querySelector('button:not([disabled])'))?.focus();
      }
    };
    const mover = (pos, d) => {
      const novo = pos + d;
      [ordem[pos], ordem[novo]] = [ordem[novo], ordem[pos]];
      pintar([novo, d]);
      const vivo = document.getElementById('anuncio');
      if (vivo) vivo.textContent = `${tx(ex.itens[ordem[novo]])}: ${t('posicao', { a: novo + 1, b: n })}`;
    };
    pintar();
    return {
      el: h('div', {}, h('p', { class: 'instrucao' }, L('Use Subir e Descer até a ordem fazer sentido.', 'Use Up and Down until the order makes sense.')), lista),
      focar: () => lista.querySelector('button:not([disabled])'),
      conferir() {
        const fora = ordem.filter((x, i) => x !== i).length;
        if (!fora) return { ok: true };
        return { ok: false, quase: fora === 2, msg: L(`${fora} etapas fora do lugar.`, `${fora} steps out of place.`), detalhe: `fora ${fora}` };
      },
      travar() { travado = true; pintar(); },
    };
  },
  lab(ex) { return oficina(ex); },
  linha(ex) { return lerLinha(ex); },
  dart(ex) { return escreverDart(ex); },
  tela(ex) { return montarTelaEx(ex); },
  numero(ex) {
    const id = novoId('num');
    const inp = h('input', { id, type: 'text', inputmode: 'decimal', autocomplete: 'off', class: 'num-campo' });
    return {
      el: h('p', { class: 'num-linha' }, h('label', { for: id }, tx(ex.rotulo) || L('Sua resposta', 'Your answer')), h('span', { class: 'num-caixa' }, inp, ex.unidade ? h('span', { class: 'num-un' }, tx(ex.unidade)) : null)),
      focar: () => inp,
      conferir() {
        let bruto = inp.value.replace(/\s/g, '').replace('%', '');
        if (/^-?\d{1,3}([.,]\d{3})+$/.test(bruto) && Math.abs(ex.resposta) >= 1000) bruto = bruto.replace(/[.,]/g, ''); // 25.088 ou 25,088 = vinte e cinco mil
        const v = parseFloat(bruto.replace(',', '.'));
        if (!isFinite(v)) return { vazio: t('digiteNumero') };
        const ok = Math.abs(v - ex.resposta) <= (ex.tolerancia ?? 0.05);
        if (ok) return { ok: true };
        return { ok: false, porque: ex.dicaErro, detalhe: 'numero' };
      },
      travar() { inp.disabled = true; },
    };
  },
};

export function montarExercicio(ex) {
  const tipo = TIPOS[ex.tipo];
  if (!tipo) throw new Error(`tipo de exercício desconhecido: ${ex.tipo}`);
  return tipo(ex);
}

// ---------- código ----------
const PALAVRAS = /\b(import|class|extends|implements|with|mixin|sealed|abstract|final|const|var|late|required|return|if|else|for|while|switch|case|default|break|continue|try|on|catch|finally|throw|async|await|yield|new|this|super|null|true|false|void|static|enum|extension|typedef|in|is|as|get|set|factory|override)\b/g;
function linhaColorida(txt) {
  // só destaca strings, comentários e palavras-chave, sem innerHTML (o texto entra por nós de texto)
  const frag = document.createDocumentFragment();
  const re = /(\/\/.*$)|('(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*")|(@\w+)|(\b\d+(?:\.\d+)?\b)/g;
  let pos = 0, m;
  const comPalavras = (t) => { let p = 0, k; PALAVRAS.lastIndex = 0; while ((k = PALAVRAS.exec(t))) { if (k.index > p) frag.append(t.slice(p, k.index)); frag.append(h('span', { class: 'cd-k' }, k[0])); p = k.index + k[0].length; } if (p < t.length) frag.append(t.slice(p)); };
  while ((m = re.exec(txt))) {
    if (m.index > pos) comPalavras(txt.slice(pos, m.index));
    frag.append(h('span', { class: m[1] ? 'cd-c' : m[2] ? 'cd-s' : m[3] ? 'cd-a' : 'cd-num' }, m[0]));
    pos = m.index + m[0].length;
  }
  if (pos < txt.length) comPalavras(txt.slice(pos));
  return frag;
}
// quando a linha quebra (celular), a continuação fica recuada além do nível da própria linha
function recuo(el, linha) {
  const n = (/^ */.exec(linha || '') || [''])[0].length;
  el.style.setProperty('--recuo', `${n + 2}ch`);
  return el;
}

export function blocoCodigo(texto, titulo, marcar) {
  const ls = String(texto).split('\n');
  return h('figure', { class: 'codigo' }, titulo ? h('figcaption', {}, tx(titulo)) : null,
    h('div', { class: 'cd-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(titulo) || L('Código', 'Code') },
      h('pre', {}, h('code', {}, ls.map((l, i) => { const li = h('span', { class: 'cd-l' }, h('span', { class: 'cd-n', 'aria-hidden': 'true' }, String(i + 1)), recuo(h('span', { class: 'cd-t' }, linhaColorida(l || ' ')), l)); if (marcar) marcar(li, i); return li; })))));
}

// ---------- apontar a linha ----------
function lerLinha(ex) {
  const ls = ex.codigo.split('\n');
  const nome = novoId('ln');
  const inputs = [];
  const lista = h('div', { class: 'cd-escolha', role: 'radiogroup', 'aria-label': tx(ex.enunciado) },
    h('pre', {}, h('code', {}, ls.map((l, i) => {
      const id = novoId('lin');
      const r = h('input', { type: 'radio', name: nome, id, value: String(i + 1), class: 'visualmente-oculto' });
      inputs.push(r);
      return h('label', { class: 'cd-l cd-alvo', for: id }, r, h('span', { class: 'cd-n' }, String(i + 1)), recuo(h('span', { class: 'cd-t' }, linhaColorida(l || ' ')), l), h('span', { class: 'visualmente-oculto' }, L(`, linha ${i + 1}`, `, line ${i + 1}`)));
    }))));
  return {
    el: h('div', {}, h('p', { class: 'instrucao' }, L('Toque na linha (ou use as setas do teclado).', 'Tap the line (or use the arrow keys).')), h('div', { class: 'codigo' }, h('div', { class: 'cd-rolagem' }, lista))),
    focar: () => inputs[0],
    conferir() {
      const i = inputs.findIndex(x => x.checked);
      if (i < 0) return { vazio: L('Escolha uma linha antes de verificar.', 'Pick a line before checking.') };
      const n = i + 1;
      if (n === ex.certa) return { ok: true, detalhe: `linha ${n}` };
      return { ok: false, porque: ex.porques?.[String(n)], detalhe: `linha ${n}` };
    },
    travar() { inputs.forEach(x => { x.disabled = true; }); },
  };
}

// ---------- editor de Dart (área de texto com números de linha) ----------
function editor(inicial, rotulo) {
  const id = novoId('ed');
  const area = h('textarea', { id, class: 'ed-texto', spellcheck: 'false', autocapitalize: 'off', autocomplete: 'off', autocorrect: 'off', wrap: 'off', 'aria-describedby': `${id}-ajuda` });
  area.value = inicial;
  const numeros = h('pre', { class: 'ed-numeros', 'aria-hidden': 'true' });
  const pintar = () => { const n = area.value.split('\n').length; numeros.textContent = Array.from({ length: n }, (_, i) => i + 1).join('\n'); area.rows = Math.max(6, Math.min(26, n + 1)); };
  pintar();
  area.addEventListener('input', pintar);
  area.addEventListener('scroll', () => { numeros.scrollTop = area.scrollTop; });
  area.addEventListener('keydown', e => {
    // Tab escreve dois espaços; Esc e depois Tab saem do editor (para quem usa só o teclado)
    if (e.key === 'Escape') { area.dataset.sair = '1'; return; }
    if (e.key === 'Tab' && !e.shiftKey && area.dataset.sair !== '1') {
      e.preventDefault();
      const { selectionStart: a, selectionEnd: b, value: v } = area;
      area.value = v.slice(0, a) + '  ' + v.slice(b); area.selectionStart = area.selectionEnd = a + 2; pintar();
    }
    if (e.key === 'Enter') { // mantém o recuo da linha de cima
      e.preventDefault();
      const { selectionStart: a, selectionEnd: b, value: v } = area;
      const ini = v.lastIndexOf('\n', a - 1) + 1; const recuo = v.slice(ini).match(/^ */)[0] + (/[{(\[]\s*$/.test(v.slice(ini, a)) ? '  ' : '');
      area.value = v.slice(0, a) + '\n' + recuo + v.slice(b); area.selectionStart = area.selectionEnd = a + 1 + recuo.length; pintar();
    }
    if (e.key !== 'Escape' && e.key !== 'Tab') delete area.dataset.sair;
  });
  const el = h('div', { class: 'ed' },
    h('label', { for: id, class: 'ed-rot' }, rotulo),
    h('div', { class: 'ed-caixa' }, numeros, area),
    h('p', { id: `${id}-ajuda`, class: 'ed-ajuda' }, L('Tab escreve dois espaços. Para sair do editor com o teclado: Esc e depois Tab.', 'Tab types two spaces. To leave the editor with the keyboard: Esc, then Tab.')));
  return { el, area, valor: () => area.value };
}

function painelErro(r, desloc) {
  const e = explicarErro(r, desloc);
  const titulo = e.fase === 'compilar' ? L('O Dart não compilou', 'The Dart did not compile') : e.fase === 'tempo' ? L('Demorou demais', 'It took too long') : e.fase === 'rede' ? L('O Dart não terminou de baixar', 'Dart did not finish downloading') : e.fase === 'motor' ? L('O motor de Dart não carregou', 'The Dart engine did not load') : L('Deu erro ao rodar', 'It failed while running');
  const msg = e.fase === 'tempo' ? L('Passou de 6 segundos: provavelmente um laço que não termina.', 'Over 6 seconds: probably a loop that never ends.')
    : e.fase === 'rede' ? L('Seu código não foi conferido. Veja a internet e aperte o botão de novo.', 'Your code was not checked. Check your connection and press the button again.')
    : e.fase === 'motor' ? L('Recarregue a página. Se continuar, seu navegador pode não ter WebAssembly com coleta de lixo (Chrome 119+, Firefox 120+, Safari 18.2+).', 'Reload the page. If it persists, your browser may lack WebAssembly garbage collection (Chrome 119+, Firefox 120+, Safari 18.2+).') : e.msg;
  return h('div', { class: 'ed-erro', role: 'alert' }, h('p', { class: 'nota-tit' }, titulo, e.linha ? L(` · linha ${e.linha}`, ` · line ${e.linha}`) : ''), h('pre', {}, msg));
}

// O que mostrar enquanto espera: na primeira vez o motor ainda está chegando.
const esperaDart = (saida, texto) => fase => limpar(saida, h('p', { class: 'ed-rodando' }, fase === 'baixando'
  ? L('Baixando o Dart, só na primeira vez. Com internet lenta pode levar um minuto…', 'Downloading Dart, only the first time. On a slow connection it may take a minute…') : texto));
// Monta o programa e roda. Se a biblioteca de widgets não chegar, é falha de internet, não do código.
async function montarERodar(montar, funcao, aoFase) {
  try { const { programa, deslocamento } = await montar(); return { r: await rodar(programa, funcao, undefined, aoFase), deslocamento }; }
  catch (e) { return { r: { ok: false, fase: 'rede', erro: String(e?.message || e) }, deslocamento: 0 }; }
}

// O Dart nem chegou a rodar: não é erro da pessoa, então não conta como tentativa.
const naoConferiu = r => r.fase === 'rede' || r.fase === 'motor';

// ---------- escrever Dart (conferido por testes) ----------
function escreverDart(ex) {
  aquecer();
  const ed = editor(ex.inicial, L('Seu código Dart', 'Your Dart code'));
  const saida = h('div', { class: 'ed-saida', 'aria-live': 'polite' });
  let ultimo = null, codigoTestado = null, ocupado = false, travado = false;
  const botao = h('button', { type: 'button', class: 'btn couro ed-rodar', onclick: testar }, L('Rodar os testes', 'Run the tests'));
  async function testar() {
    if (ocupado || travado) return;
    ocupado = true; botao.disabled = true; limpar(saida, h('p', { class: 'ed-rodando' }, L('Compilando e rodando…', 'Compiling and running…')));
    const codigo = ed.valor();
    const { r, deslocamento } = await montarERodar(() => montarTeste(codigo, ex.testes, { comWidgets: !!ex.widgets, preludio: ex.preludio || '' }), '_koalaTestes',
      esperaDart(saida, L('Compilando e rodando…', 'Compiling and running…')));
    ocupado = false; botao.disabled = travado;
    codigoTestado = codigo;
    if (naoConferiu(r)) { ultimo = null; limpar(saida, painelErro(r, 0)); return; }
    if (!r.ok) { ultimo = { ok: false }; limpar(saida, painelErro(r, deslocamento)); area.dispatchEvent(new CustomEvent('lab-treinou', { bubbles: true, detail: { ok: false } })); return; }
    const res = separarResultados(r.valor, ex.testes.length);
    const oks = res.map((x, i) => !x.erro && x.valor === ex.testes[i].espera);
    const fonte = conferirFonte(codigo, ex);
    ultimo = { ok: oks.every(Boolean) && fonte.every(f => f.ok), passaram: oks.filter(Boolean).length, fonte: fonte.every(f => f.ok) };
    limpar(saida, h('p', { class: 'ed-placar' }, L(`${ultimo.passaram} de ${ex.testes.length} testes passaram`, `${ultimo.passaram} of ${ex.testes.length} tests passed`)),
      listaFonte(fonte),
      h('ul', { class: 'ed-testes' }, ex.testes.map((t, i) => h('li', { class: oks[i] ? 'passou' : 'falhou' },
        h('span', { class: 'ed-marca', 'aria-hidden': 'true' }, oks[i] ? '✓' : '✗'),
        h('span', { class: 'visualmente-oculto' }, oks[i] ? L('passou: ', 'passed: ') : L('falhou: ', 'failed: ')),
        h('span', { class: 'ed-t' }, tx(t.rotulo), h('code', {}, t.expr)),
        oks[i] ? null : h('span', { class: 'ed-det' }, res[i].erro ? L(`erro: ${res[i].erro}`, `error: ${res[i].erro}`) : L(`esperado ${t.espera}, veio ${res[i].valor}`, `expected ${t.espera}, got ${res[i].valor}`))))));
    area.dispatchEvent(new CustomEvent('lab-treinou', { bubbles: true, detail: { ok: ultimo.ok } }));
  }
  const area = h('div', { class: 'ed-ex' }, fixo(ex), ed.el, h('div', { class: 'ed-acoes' }, botao), saida);
  return {
    el: area, focar: () => ed.area,
    conferir() {
      if (!ultimo) return { vazio: L('Rode os testes antes de verificar.', 'Run the tests before checking.') };
      if (codigoTestado !== ed.valor()) return { vazio: L('Você mudou o código: rode os testes de novo.', 'You changed the code: run the tests again.') };
      if (ultimo.ok) return { ok: true, detalhe: 'dart ok' };
      if (ultimo.fonte === false && ultimo.passaram === ex.testes.length) return { ok: false, msg: L('Os testes passaram, mas o código ainda não segue o que o enunciado pede (veja a lista “No código”).', 'The tests pass, but the code still does not follow what the task asks (see the “In the code” list).'), detalhe: 'dart fonte' };
      return { ok: false, msg: L('Ainda há testes falhando. Leia o que cada um esperava.', 'Some tests still fail. Read what each one expected.'), detalhe: `dart ${ultimo.passaram ?? 0}` };
    },
    travar() { travado = true; botao.disabled = true; ed.area.readOnly = true; },
    codigo: () => ed.valor(),
  };
}

// código fixo do exercício (dublês, versões com defeito, apoio): a pessoa lê, mas não edita
function fixo(ex) {
  if (!ex.preludio) return null;
  const d = h('details', { class: 'ed-fixo' }, h('summary', {}, L('Código que já vem pronto (não muda) · ver', 'Code that comes ready (does not change) · show')), blocoCodigo(ex.preludio, L('Código fixo', 'Fixed code')));
  return d;
}

function listaFonte(fonte) {
  if (!fonte.length) return null;
  return h('div', { class: 'ed-fonte' }, h('p', { class: 'nota-tit' }, L('No código', 'In the code')),
    h('ul', { class: 'ed-testes' }, fonte.map(f => h('li', { class: f.ok ? 'passou' : 'falhou' }, h('span', { class: 'ed-marca', 'aria-hidden': 'true' }, f.ok ? '✓' : '✗'),
      h('span', { class: 'visualmente-oculto' }, f.ok ? L('ok: ', 'ok: ') : L('falta: ', 'missing: ')), h('span', { class: 'ed-t' }, tx(f))))));
}

// ---------- montar uma tela ----------
function vistas(ex) {
  const v = [];
  for (const c of ex.checagens) if (c.tipo === 'sem_estouro') for (const w of c.larguras || [320, 412]) {
    const esc = c.escala || 1;
    if (!v.some(x => x.w === w && x.escala === esc)) v.push({ w, escala: esc });
  }
  if (!v.length) v.push({ w: 360, escala: 1 });
  return v;
}
function montarTelaEx(ex) {
  aquecer();
  const ed = editor(ex.inicial, L('Seu código Flutter', 'Your Flutter code'));
  const previa = h('div', { class: 'tl-previa', tabindex: '0', role: 'region', 'aria-label': L('Prévia em cada largura', 'Preview at each width') });
  const saida = h('div', { class: 'ed-saida', 'aria-live': 'polite' });
  let ultimo = null, codigoTestado = null, ocupado = false, travado = false;
  const botao = h('button', { type: 'button', class: 'btn couro ed-rodar', onclick: montar }, L('Montar a tela', 'Build the screen'));
  async function montar() {
    if (ocupado || travado) return;
    ocupado = true; botao.disabled = true; limpar(saida, h('p', { class: 'ed-rodando' }, L('Compilando…', 'Compiling…')));
    const codigo = ed.valor();
    const { r, deslocamento } = await montarERodar(() => montarTela(codigo, ex.widget, ex.toques, ex.preludio || ''), '_koalaTela',
      esperaDart(saida, L('Compilando…', 'Compiling…')));
    ocupado = false; botao.disabled = travado; codigoTestado = codigo;
    if (naoConferiu(r)) { ultimo = null; limpar(saida, painelErro(r, 0)); return; }
    if (!r.ok) { ultimo = { ok: false }; limpar(previa); limpar(saida, painelErro(r, deslocamento)); area.dispatchEvent(new CustomEvent('lab-treinou', { bubbles: true, detail: { ok: false } })); return; }
    let arvore;
    try { arvore = JSON.parse(r.valor); } catch { ultimo = { ok: false }; limpar(saida, painelErro({ fase: 'rodar', erro: r.valor }, 0)); return; }
    limpar(previa);
    const medicoes = [];
    for (const v of vistas(ex)) {
      const tela = desenhar(arvore, v.w, { escala: v.escala });
      const rot = v.escala !== 1 ? `${v.w} px · ${L('letra', 'text')} ${v.escala * 100}%` : `${v.w} px`;
      const fig = h('figure', { class: 'tl-celular' }, h('div', { class: 'tl-moldura' }, tela), h('figcaption', {}, rot));
      previa.append(fig);
      const m = medir(tela);
      medicoes.push({ ...m, w: v.w, escala: v.escala, rot });
      tela.setAttribute('role', 'img');
      tela.setAttribute('aria-label', m.estouros.length ? L(`Prévia em ${rot}: a tela estoura ${m.estouros[0].px} px.`, `Preview at ${rot}: the screen overflows by ${m.estouros[0].px} px.`) : L(`Prévia em ${rot}: nada estoura.`, `Preview at ${rot}: nothing overflows.`));
    }
    const res = ex.checagens.map(c => conferirTela(arvore, c, c.tipo === 'sem_estouro' ? medicoes.filter(m => (c.larguras || [320, 412]).includes(m.w) && m.escala === (c.escala || 1)) : medicoes));
    const fonte = conferirFonte(codigo, ex);
    ultimo = { ok: res.every(x => x.ok) && fonte.every(f => f.ok), passaram: res.filter(x => x.ok).length, fonte: fonte.every(f => f.ok) };
    limpar(saida, h('p', { class: 'ed-placar' }, L(`${ultimo.passaram} de ${res.length} conferências ok`, `${ultimo.passaram} of ${res.length} checks ok`)),
      ex.toques?.length ? h('p', { class: 'ed-toques' }, L('Antes de conferir, o jogo tocou em: ', 'Before checking, the game tapped: '), ex.toques.map(t => h('code', {}, t.replace(/^campo:/, '✎ '))).reduce((a, b) => [...a, ' → ', b], []).slice(1)) : null,
      listaFonte(fonte),
      h('ul', { class: 'ed-testes' }, res.map(x => h('li', { class: x.ok ? 'passou' : 'falhou' }, h('span', { class: 'ed-marca', 'aria-hidden': 'true' }, x.ok ? '✓' : '✗'), h('span', { class: 'visualmente-oculto' }, x.ok ? L('ok: ', 'ok: ') : L('falta: ', 'missing: ')), h('span', { class: 'ed-t' }, tx(x))))));
    area.dispatchEvent(new CustomEvent('lab-treinou', { bubbles: true, detail: { ok: ultimo.ok } }));
  }
  const area = h('div', { class: 'ed-ex tl-ex' }, h('div', { class: 'tl-grade' }, h('div', {}, fixo(ex), ed.el, h('div', { class: 'ed-acoes' }, botao)), h('div', { class: 'tl-lado' }, previa, saida)));
  return {
    el: area, focar: () => ed.area,
    conferir() {
      if (!ultimo) return { vazio: L('Monte a tela antes de verificar.', 'Build the screen before checking.') };
      if (codigoTestado !== ed.valor()) return { vazio: L('Você mudou o código: monte de novo.', 'You changed the code: build it again.') };
      if (ultimo.ok) return { ok: true, detalhe: 'tela ok' };
      return { ok: false, msg: L('Ainda falta alguma conferência. Olhe a prévia em cada largura.', 'A check is still missing. Look at the preview at each width.'), detalhe: `tela ${ultimo.passaram ?? 0}` };
    },
    travar() { travado = true; botao.disabled = true; ed.area.readOnly = true; },
    codigo: () => ed.valor(),
  };
}

// ---------- oficina (laboratório de app simulado) ----------
// A pessoa mexe nos ajustes e vê o código; antes de ver a prévia, marca o que acha que vai passar (previsão).
function oficina(ex) {
  const def = OFICINAS[ex.oficina];
  const cfg = { ...def.padrao, ...ex.inicial };
  let resultado = null, testado = null, travado = false;
  const chave = () => JSON.stringify(cfg);
  const campos = ex.controles.map(k => {
    // cada ajuste é um grupo de botões de feltro (rádio), não um menu do sistema
    const nomeG = novoId('of');
    const radios = def.controles[k].map((v, i) => h('input', { type: 'radio', class: 'visualmente-oculto', name: nomeG, value: String(i), checked: String(v) === String(cfg[k]), onchange: () => { cfg[k] = def.controles[k][i]; mudou(); } }));
    const [nome, vals] = ROTULOS[k];
    const grupo = h('fieldset', { class: 'lab-campo' }, h('legend', {}, tx(nome)),
      h('div', { class: 'gavetas-op' }, def.controles[k].map((v, i) => h('label', { class: 'gaveta-op' }, radios[i], h('span', {}, tx(vals[String(v)] ?? String(v)))))));
    return { k, inp: { focus: () => (radios.find(r => r.checked) || radios[0]).focus(), set disabled(b) { radios.forEach(r => { r.disabled = b; }); } }, el: grupo };
  });
  const codigo = h('div', { class: 'of-codigo' });
  const previa = h('div', { class: 'of-previa', 'data-vazia': L('A prévia em cada largura aparece depois do teste.', 'The preview at each width appears after the test.') });
  const relatorio = h('ul', { class: 'of-relatorio', 'aria-live': 'polite' },
    ex.meta.map(n => h('li', { class: 'pendente' }, h('span', { class: 'ed-marca', 'aria-hidden': 'true' }, '○'),
      h('span', { class: 'visualmente-oculto' }, L('ainda não testado: ', 'not tested yet: ')), h('span', {}, tx(CHECAGENS_ROTULO(ex.oficina, n))))));
  const placar = h('p', { class: 'of-placar', 'aria-live': 'polite' });
  const nomeP = novoId('pv');
  const palpites = ex.meta.map(n => {
    const id = novoId('pp');
    const cx = h('input', { type: 'checkbox', id, name: nomeP, value: n });
    return { n, cx, el: h('label', { class: 'of-palpite', for: id }, cx, h('span', {}, tx(CHECAGENS_ROTULO(ex.oficina, n)))) };
  });
  const bTestar = h('button', { type: 'button', class: 'btn couro', onclick: testar }, L('Testar estes ajustes', 'Test these settings'));
  function mudou() {
    resultado = simular(ex.oficina, cfg);
    limpar(codigo, blocoCodigo(resultado.codigo.join('\n'), L('Código Dart que sai dos ajustes', 'Dart code produced by the settings')));
    if (testado !== chave()) { previa.classList.add('of-velha'); placar.textContent = testado ? L('Os ajustes mudaram: faça a previsão e teste de novo.', 'The settings changed: predict and test again.') : ''; }
  }
  function testar() {
    if (travado) return;
    resultado = simular(ex.oficina, cfg);
    testado = chave();
    previa.classList.remove('of-velha');
    limpar(previa, ...resultado.telas.map(desenharPrevia));
    let acertos = 0;
    limpar(relatorio, ...ex.meta.map(n => {
      const c = resultado.checagens[n];
      const previu = palpites.find(p => p.n === n).cx.checked; // marcado = "vai passar"
      const acertou = previu === c.ok; if (acertou) acertos++;
      return h('li', { class: c.ok ? 'passou' : 'falhou' }, h('span', { class: 'ed-marca', 'aria-hidden': 'true' }, c.ok ? '✓' : '✗'),
        h('span', { class: 'visualmente-oculto' }, c.ok ? L('ok: ', 'ok: ') : L('falta: ', 'missing: ')), h('span', {}, tx(c)),
        h('small', { class: acertou ? 'of-previu' : 'of-errou' }, acertou ? L(' · você previu certo', ' · you predicted it') : L(' · você não previu', ' · you did not predict it')));
    }));
    placar.textContent = L(`Sua previsão acertou ${acertos} de ${ex.meta.length}.`, `Your prediction got ${acertos} of ${ex.meta.length} right.`);
    palpites.forEach(p => { p.cx.checked = false; });
    area.dispatchEvent(new CustomEvent('lab-treinou', { bubbles: true, detail: { ok: cumpre(ex.meta, resultado), quieto: true } }));
  }
  const area = h('div', { class: 'lab oficina' },
    h('p', { class: 'lab-meta' }, h('b', {}, L('Oficina: ', 'Workshop: ')), tx(def.titulo)),
    h('div', { class: 'of-grade' },
      h('div', { class: 'lab-ajustes' }, h('fieldset', {}, h('legend', {}, L('Ajustes que você pode mexer', 'Settings you can change')), campos.map(c => c.el)), codigo),
      h('div', { class: 'of-lado' },
        h('fieldset', { class: 'of-prever' }, h('legend', {}, L('Sua previsão: o que vai passar?', 'Your prediction: what will pass?')), palpites.map(p => p.el), bTestar),
        placar, previa, h('p', { class: 'nota-tit' }, L('O que precisa passar', 'What has to pass')), relatorio)));
  queueMicrotask(mudou);
  return {
    el: area, focar: () => campos[0]?.inp,
    conferir() {
      if (testado !== chave()) return { vazio: L('Teste os ajustes atuais antes de verificar (faça a previsão e toque em “Testar estes ajustes”).', 'Test the current settings before checking (predict, then tap “Test these settings”).') };
      const ok = cumpre(ex.meta, resultado);
      if (ok) return { ok: true, detalhe: `lab ${chave()}` };
      return { ok: false, msg: L('Ainda há item marcado com ✗ no relatório. Mude um ajuste, preveja e teste de novo.', 'There is still an item marked ✗ in the report. Change a setting, predict and test again.'), detalhe: `lab ${chave()}` };
    },
    travar() { travado = true; bTestar.disabled = true; campos.forEach(c => { c.inp.disabled = true; }); palpites.forEach(p => { p.cx.disabled = true; }); },
  };
}
// nome curto da checagem, para a previsão (sem dizer se passa)
function CHECAGENS_ROTULO(oficina, n) {
  return NOMES[n] || { pt: n, en: n };
}

// prévia simplificada da oficina: um celular por situação
function desenharPrevia(t) {
  const itens = t.itens.map(it => {
    switch (it.t) {
      case 'barra': return h('div', { class: 'pv-barra' }, tx(it.texto));
      case 'linha': return h('div', { class: `pv-linha${it.estouro ? ' pv-estouro' : ''}`, 'data-estouro': it.estouro ? `overflowed by ${it.estouro} px` : null },
        h('span', { class: 'pv-av', 'aria-hidden': 'true' }), h('span', { class: `pv-nome${it.corte ? ' pv-corte' : ''}`, style: it.linhas > 1 ? `--linhas:${it.linhas}` : null }, it.texto), h('span', { class: 'pv-mais', 'aria-hidden': 'true' }, '+'));
      case 'lista': return h('div', { class: `pv-lista${it.estouro ? ' pv-estouro-baixo' : ''}`, 'data-estouro': it.estouro ? `overflowed by ${it.estouro} px` : null },
        ...(it.rotulos || Array.from({ length: Math.min(it.visiveis, 5) }, (_, i) => L(`Item ${i + 1}`, `Item ${i + 1}`))).map(r => h('span', { class: 'pv-item' }, tx(r))), it.rola ? h('span', { class: 'pv-rola' }, L('↕ rola', '↕ scrolls')) : null);
      case 'grade': return h('div', { class: `pv-grade${it.rail ? ' pv-rail' : ''}`, style: `--col:${it.colunas}` }, ...Array.from({ length: it.colunas * 2 }, () => h('span', { class: `pv-cartao${it.larg < 240 ? ' pv-apertado' : ''}` }, `${it.larg}px`)));
      case 'contador': return h('div', { class: 'pv-contador' }, L('Carrinho: ', 'Cart: '), h('b', {}, String(it.valor)));
      case 'campo': return h('div', { class: `pv-campo${it.erro ? ' pv-campo-erro' : ''}` }, h('span', { class: 'pv-rot' }, tx(it.rotulo)), h('span', { class: 'pv-caixa' }, it.valor || ' '), it.erro ? h('span', { class: 'pv-erro' }, tx(it.erro)) : null, h('span', { class: 'pv-teclado' }, it.teclado === 'phone' ? '1 2 3 · 4 5 6 · 7 8 9' : 'q w e r t y'));
      case 'aviso': return h('div', { class: `pv-aviso pv-${it.nivel}` }, tx(it.texto), it.botao ? h('span', { class: 'pv-botao' }, tx(it.botao)) : null);
      case 'carregando': return h('div', { class: 'pv-carregando' }, h('span', { class: 'pv-gira', 'aria-hidden': 'true' }), tx(it.texto));
      case 'botao': return h('div', { class: 'pv-btn-linha' }, h('span', { class: 'pv-btn', style: `--alvo:${it.alvo}px;--cor:${it.cor}` }, it.texto), h('small', {}, `${it.alvo}×${it.alvo}`));
      case 'texto': return h('p', { class: 'pv-texto', style: it.escala ? `--esc:${it.escala}` : null }, tx(it.texto));
      case 'log': return h('p', { class: `pv-log pv-${it.nivel || 'info'}` }, tx(it.texto));
      case 'grade-vazia': default: return null;
    }
  });
  return h('figure', { class: 'pv-celular', style: `--larg:${Math.min(t.largura, 360)}px` }, h('div', { class: 'pv-tela' }, itens), h('figcaption', {}, tx(t.rot)));
}

function limpar(el, ...k) { el.replaceChildren(...k.flat().filter(x => x != null && x !== '').map(x => (x instanceof Node ? x : document.createTextNode(String(x))))); return el; }
