// Koala.app: desenha no navegador a árvore de widgets que o Dart da pessoa devolveu (js/motor/kora_ui.dart),
// com as regras de layout do Flutter que mais pegam quem começa: Row e Column não quebram nem rolam,
// Expanded divide o que sobra, texto sem limite de largura não quebra linha, e o estouro aparece com as listras.
// Também confere a tela: estouro em cada largura, widgets que precisam estar lá, rótulos para leitor de tela.

const ICONES = {
  add: 'M12 5v14M5 12h14', remove: 'M5 12h14', delete: 'M6 7h12M9 7V5h6v2M8 7l1 12h6l1-12', close: 'M6 6l12 12M18 6L6 18', check: 'M5 12l5 5 9-10',
  shopping_cart: 'M3 4h3l2 11h10l2-8H7M9 20a1 1 0 1 0 0-.1M17 20a1 1 0 1 0 0-.1', search: 'M10 4a6 6 0 1 0 0 12 6 6 0 0 0 0-12zM15 15l5 5',
  arrow_back: 'M20 12H5M11 6l-6 6 6 6', refresh: 'M19 8a8 8 0 1 0 1 6M19 3v5h-5', person: 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c1-4 4-6 8-6s7 2 8 6',
  favorite: 'M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z', favorite_border: 'M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z',
  directions_bus: 'M6 4h12v12H6zM6 11h12M8 19v-3M16 19v-3', local_pharmacy: 'M5 5h14v14H5zM12 8v8M8 12h8', bakery_dining: 'M4 14c0-5 4-8 8-8s8 3 8 8l-3 3H7z',
  camera_alt: 'M4 8h4l2-3h4l2 3h4v11H4zM12 11a3 3 0 1 0 0 6 3 3 0 0 0 0-6z', error_outline: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v6M12 16v.5',
  calendar_today: 'M4 6h16v14H4zM4 10h16M8 3v4M16 3v4',
};

const el = (tag, cls, ...filhos) => { const e = document.createElement(tag); if (cls) e.className = cls; for (const f of filhos.flat()) if (f != null) e.append(f); return e; };
function icone(nome, tam = 24) {
  const ns = 'http://www.w3.org/2000/svg';
  const s = document.createElementNS(ns, 'svg'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('width', tam); s.setAttribute('height', tam); s.setAttribute('aria-hidden', 'true'); s.setAttribute('class', 'kw-ic');
  const p = document.createElementNS(ns, 'path'); p.setAttribute('d', ICONES[nome] || 'M5 5h14v14H5z'); s.append(p); return s;
}
const just = { start: 'flex-start', end: 'flex-end', center: 'center', spaceBetween: 'space-between', spaceAround: 'space-around', spaceEvenly: 'space-evenly' };
const alinh = { start: 'flex-start', end: 'flex-end', center: 'center', stretch: 'stretch' };
const pad = p => (p ? `${p[1]}px ${p[2]}px ${p[3]}px ${p[0]}px` : null);

// contexto de layout: 'row' = largura ilimitada para o filho (texto não quebra), 'col' = altura ilimitada
function montar(n, ctx = {}) {
  if (!n) return null;
  const w = n.w;
  let e;
  switch (w) {
    case 'Scaffold': {
      e = el('div', 'kw kw-scaffold', n.appBar ? montar(n.appBar) : null, el('div', 'kw-corpo', montar(n.body, { pai: 'corpo' })), n.bottom ? montar(n.bottom) : null);
      if (n.fab) e.append(el('div', 'kw-fab-lugar', montar(n.fab)));
      break;
    }
    case 'AppBar': e = el('div', 'kw kw-appbar', el('div', 'kw-titulo', montar(n.title, {})), ...(n.actions || []).map(a => montar(a))); break;
    case 'SafeArea': e = el('div', 'kw kw-safe', montar(n.child, ctx)); break;
    case 'Center': e = el('div', 'kw kw-center', montar(n.child, {})); break;
    case 'Padding': e = el('div', 'kw kw-pad', montar(n.child, ctx)); e.style.padding = pad(n.padding); break;
    case 'Container': e = el('div', 'kw kw-cont', montar(n.child, ctx)); if (n.padding) e.style.padding = pad(n.padding); if (n.margin) e.style.margin = pad(n.margin);
      if (n.color != null) e.style.background = `#${(n.color & 0xffffff).toString(16).padStart(6, '0')}`; if (n.width != null) e.style.width = `${n.width}px`; if (n.height != null) e.style.height = `${n.height}px`; break;
    case 'SizedBox': e = el('div', 'kw kw-sized', montar(n.child, {})); if (n.width != null) e.style.width = `${n.width}px`; if (n.height != null) e.style.height = `${n.height}px`; break;
    case 'Column': case 'Row': {
      const linha = w === 'Row';
      e = el('div', `kw kw-flex ${linha ? 'kw-row' : 'kw-col'}`, ...(n.children || []).map(c => montar(c, { pai: linha ? 'row' : 'col' })));
      e.style.justifyContent = just[n.main] || 'flex-start'; e.style.alignItems = alinh[n.cross] || 'center';
      if (n.size === 'min') e.classList.add('kw-min');
      e.dataset.flex = linha ? 'row' : 'col';
      break;
    }
    case 'Wrap': e = el('div', 'kw kw-wrap', ...(n.children || []).map(c => montar(c, {}))); e.style.gap = `${n.runSpacing || 0}px ${n.spacing || 0}px`; break;
    case 'Expanded': case 'Flexible': e = el('div', `kw kw-${w === 'Expanded' ? 'exp' : 'flexi'}`, montar(n.child, {})); e.style.flexGrow = String(n.flex || 1); break;
    case 'Spacer': e = el('div', 'kw kw-exp'); e.style.flexGrow = String(n.flex || 1); break;
    case 'Text': {
      e = el('span', 'kw kw-text', n.data);
      if (ctx.pai === 'row') e.classList.add('kw-sem-limite');
      if (n.maxLines) { e.classList.add('kw-max'); e.style.webkitLineClamp = String(n.maxLines); if (n.maxLines === 1) e.classList.add('kw-uma'); }
      if (n.overflow === 'ellipsis') e.classList.add('kw-retic');
      const st = n.style || {};
      if (st.fontSize) e.style.setProperty('--kw-fs', `${st.fontSize}px`);
      if (st.fontWeight) e.style.fontWeight = String(st.fontWeight);
      break;
    }
    case 'Icon': e = el('span', 'kw kw-icon', icone(n.icone, n.size || 24)); if (n.semanticLabel) { e.setAttribute('role', 'img'); e.setAttribute('aria-label', n.semanticLabel); } break;
    case 'IconButton': e = el('span', 'kw kw-iconbtn', montar(n.icon)); e.dataset.rotulo = n.tooltip || ''; e.title = n.tooltip || ''; break;
    case 'FilledButton': case 'OutlinedButton': case 'TextButton': e = el('span', `kw kw-btn kw-${w}`, montar(n.child, { pai: 'row' })); break;
    case 'FloatingActionButton': e = el('span', 'kw kw-fab', montar(n.child)); e.dataset.rotulo = n.tooltip || ''; break;
    case 'Card': e = el('div', 'kw kw-card', montar(n.child, ctx)); break;
    case 'Divider': e = el('hr', 'kw kw-div'); break;
    case 'CircleAvatar': e = el('span', 'kw kw-avatar', montar(n.child)); e.style.width = e.style.height = `${(n.radius || 20) * 2}px`; break;
    case 'ListTile': e = el('div', 'kw kw-tile', n.leading ? el('span', 'kw-tile-l', montar(n.leading)) : null,
      el('div', 'kw-tile-meio', montar(n.title, {}), n.subtitle ? el('div', 'kw-sub', montar(n.subtitle, {})) : null), n.trailing ? el('span', 'kw-tile-r', montar(n.trailing)) : null); break;
    case 'TextField': { const d = n.decoration || {}; e = el('div', 'kw kw-campo', el('span', 'kw-rot', d.labelText || ''), el('span', 'kw-caixa', d.hintText || ''), d.errorText ? el('span', 'kw-erro', d.errorText) : d.helperText ? el('span', 'kw-ajuda', d.helperText) : null); break; }
    case 'SingleChildScrollView': e = el('div', 'kw kw-scroll', montar(n.child, { pai: 'col' })); if (n.padding) e.style.padding = pad(n.padding); break;
    case 'ListView': {
      e = el('div', 'kw kw-lista', ...(n.children || []).map(c => montar(c, {})));
      if (n.padding) e.style.padding = pad(n.padding);
      if (ctx.pai === 'col') e.classList.add('kw-sem-altura');
      if (n.sliver) e.classList.add('kw-sliver');
      break;
    }
    case 'GridView': e = el('div', 'kw kw-grade', ...(n.children || []).map(c => montar(c, {}))); e.style.gridTemplateColumns = `repeat(${n.colunas}, minmax(0, 1fr))`; e.style.gap = `${n.gap || 0}px`; break;
    case 'CircularProgressIndicator': e = el('span', 'kw kw-gira'); e.setAttribute('role', 'progressbar'); if (n.semanticsLabel) e.setAttribute('aria-label', n.semanticsLabel); break;
    case 'Switch': e = el('span', `kw kw-switch${n.value ? ' kw-ligado' : ''}${n.ativo ? '' : ' kw-desligado'}`); break;
    case 'Checkbox': e = el('span', `kw kw-check${n.value ? ' kw-ligado' : ''}${n.ativo ? '' : ' kw-desligado'}`, n.value ? '✓' : ''); break;
    case 'CustomScrollView': e = el('div', 'kw kw-scroll kw-csv', ...(n.children || []).map(c => montar(c, { pai: 'sliver' }))); break;
    case 'SliverAppBar': e = el('div', `kw kw-appbar${n.pinned ? ' kw-fixa' : ''}`, el('div', 'kw-titulo', montar(n.title, {}))); if (n.expandedHeight) e.style.minHeight = `${n.expandedHeight}px`; break;
    case 'SliverToBoxAdapter': e = el('div', 'kw kw-pad', montar(n.child, {})); break;
    case 'IndexedStack': { const vis = (n.children || []).find(a => a && a.visivel); e = el('div', 'kw kw-pilha', vis ? montar(vis.child, ctx) : null); break; }
    case 'NavigationBar': e = el('div', 'kw kw-navbar', ...(n.children || []).map(d => el('span', `kw-navdest${d.sel ? ' kw-sel' : ''}`, el('span', 'kw-navic', montar(d.icon)), el('span', 'kw-navrot', d.label)))); break;
    case 'Opacity': e = el('div', 'kw kw-pad', montar(n.child, ctx)); e.style.opacity = String(n.opacity); break;
    case 'CupertinoButton': e = el('span', 'kw kw-btn kw-TextButton kw-cupertino', montar(n.child, { pai: 'row' })); break;
    case 'CupertinoSwitch': e = el('span', `kw kw-switch kw-cup${n.value ? ' kw-ligado' : ''}${n.ativo ? '' : ' kw-desligado'}`); break;
    case 'CupertinoActivityIndicator': e = el('span', 'kw kw-gira kw-cup'); e.setAttribute('role', 'progressbar'); break;
    case 'CustomPaint': {
      const ns = 'http://www.w3.org/2000/svg', sv = document.createElementNS(ns, 'svg');
      sv.setAttribute('width', n.width || 0); sv.setAttribute('height', n.height || 0); sv.setAttribute('viewBox', `0 0 ${n.width || 0} ${n.height || 0}`); sv.setAttribute('aria-hidden', 'true');
      for (const o of n.ops || []) {
        const f = o.op === 'linha' ? 'line' : o.op === 'ret' ? 'rect' : 'circle';
        const x = document.createElementNS(ns, f);
        const at = o.op === 'linha' ? { x1: o.x1, y1: o.y1, x2: o.x2, y2: o.y2 } : o.op === 'ret' ? { x: o.x, y: o.y, width: o.w, height: o.h } : { cx: o.x, cy: o.y, r: o.r };
        for (const [k, v] of Object.entries(at)) x.setAttribute(k, v);
        const traço = o.op === 'linha' || o.estilo === 'stroke';
        x.setAttribute('fill', traço ? 'none' : o.cor); if (traço) { x.setAttribute('stroke', o.cor); x.setAttribute('stroke-width', o.larg || 1); }
        sv.append(x);
      }
      e = el('div', 'kw kw-paint', sv, montar(n.child, {})); break;
    }
    case 'Semantics': e = el('div', 'kw kw-sem', montar(n.child, ctx)); if (n.label) e.dataset.rotulo = n.label; break;
    case 'MergeSemantics': case 'ExcludeSemantics': e = el('div', 'kw kw-sem', montar(n.child, ctx)); break;
    default: e = el('div', 'kw', `[${w}]`);
  }
  if (ctx.pai === 'row' && !['Expanded', 'Flexible', 'Spacer'].includes(w)) e.classList.add('kw-fixo');
  if (ctx.pai === 'col' && !['Expanded', 'Flexible', 'Spacer'].includes(w)) e.classList.add('kw-fixo');
  e.kw = n;
  return e;
}

// Desenha numa largura e devolve { el, estouros: [{dir, px}], semAltura } (medido no DOM, como o Flutter faria no layout)
export function desenhar(arvore, largura, { altura = 560, escala = 1 } = {}) {
  const tela = el('div', 'kw-tela'); tela.style.width = `${largura}px`; tela.style.height = `${altura}px`; tela.style.setProperty('--kw-escala', String(escala));
  tela.append(montar(arvore, { pai: 'tela' }));
  return tela;
}

export function medir(tela) {
  const estouros = [];
  for (const f of tela.querySelectorAll('.kw-flex')) {
    const linha = f.dataset.flex === 'row';
    const sobra = linha ? f.scrollWidth - f.clientWidth : f.scrollHeight - f.clientHeight;
    if (sobra > 1) {
      estouros.push({ dir: linha ? 'right' : 'bottom', px: Math.round(sobra) });
      f.classList.add(linha ? 'kw-estourou-dir' : 'kw-estourou-baixo');
      f.dataset.estouro = linha ? `A RenderFlex overflowed by ${Math.round(sobra)} pixels on the right.` : `A RenderFlex overflowed by ${Math.round(sobra)} pixels on the bottom.`;
    }
  }
  const semAltura = tela.querySelectorAll('.kw-sem-altura').length > 0;
  return { estouros, semAltura };
}

// ---------- conferências da tela ----------
function* nos(n) { if (!n || typeof n !== 'object') return; if (n.w === 'Aba' && n.visivel === false) return; if (n.w) yield n; for (const v of Object.values(n)) { if (Array.isArray(v)) for (const x of v) yield* nos(x); else if (v && typeof v === 'object') yield* nos(v); } }
const casa = (n, f) => Object.entries(f).every(([k, v]) => n[k] === v);
function textos(arv) { return [...nos(arv)].filter(n => n.w === 'Text').map(n => n.data); }
function botoesSemRotulo(arv, dentroRotulo = false) {
  let faltam = 0;
  const andar = (n, rot) => {
    if (!n || typeof n !== 'object') return;
    if (n.w === 'Semantics' && n.label) rot = true;
    if ((n.w === 'IconButton' || n.w === 'FloatingActionButton') && !n.tooltip && !rot) {
      const temTexto = [...nos(n)].some(x => x.w === 'Text' || (x.w === 'Icon' && x.semanticLabel));
      if (!temTexto) faltam++;
    }
    for (const v of Object.values(n)) { if (Array.isArray(v)) v.forEach(x => andar(x, rot)); else if (v && typeof v === 'object') andar(v, rot); }
  };
  andar(arv, dentroRotulo);
  return faltam;
}

// cada conferência: { tipo, ...params, rotulo? } -> { ok, pt, en }
export function conferir(arv, c, medicoes) {
  const L = (pt, en) => ({ pt, en });
  switch (c.tipo) {
    case 'sem_estouro': {
      const ruins = medicoes.filter(m => m.estouros.length);
      return ruins.length ? { ok: false, ...L(`Estoura em ${ruins.map(m => m.rot).join(', ')}: ${ruins[0].estouros[0].px} px.`, `Overflows at ${ruins.map(m => m.rot).join(', ')}: ${ruins[0].estouros[0].px} px.`) }
        : { ok: true, ...L(`Nada estoura em ${medicoes.map(m => m.rot).join(', ')}.`, `Nothing overflows at ${medicoes.map(m => m.rot).join(', ')}.`) };
    }
    case 'existe': {
      const n = [...nos(arv)].filter(x => casa(x, c.filtro)).length;
      const min = c.min ?? 1;
      return { ok: n >= min, ...(c.rotulo || L(`Tem ${c.filtro.w}${min > 1 ? ` (${min} ou mais)` : ''}.`, `Has ${c.filtro.w}${min > 1 ? ` (${min} or more)` : ''}.`)) };
    }
    case 'nao_existe': {
      const n = [...nos(arv)].filter(x => casa(x, c.filtro)).length;
      return { ok: n === 0, ...(c.rotulo || L(`Sem ${c.filtro.w}.`, `No ${c.filtro.w}.`)) };
    }
    case 'textos': {
      const t = textos(arv); const faltam = c.textos.filter(x => !t.some(y => y.includes(x)));
      return { ok: !faltam.length, ...(faltam.length ? L(`Falta o texto: "${faltam.join('", "')}".`, `Missing text: "${faltam.join('", "')}".`) : L('Os textos pedidos estão na tela.', 'The requested texts are on screen.')) };
    }
    case 'rotulos': {
      const f = botoesSemRotulo(arv);
      return { ok: f === 0, ...(f ? L(`${f} ${f > 1 ? 'botões' : 'botão'} só com ícone e sem rótulo: o leitor de tela diz só "botão".`, `${f} icon-only button${f > 1 ? 's' : ''} without a label: the screen reader just says "button".`) : L('Todo botão de ícone tem rótulo para o leitor de tela.', 'Every icon button has a label for the screen reader.')) };
    }
    case 'construidos_max': {
      const ls = [...nos(arv)].filter(x => x.w === 'ListView');
      const m = Math.max(0, ...ls.map(x => x.construidos || 0));
      return { ok: ls.length > 0 && m <= c.max, ...(m > c.max ? L(`A lista constrói ${m.toLocaleString('pt-BR')} itens de uma vez.`, `The list builds ${m.toLocaleString('en')} items at once.`) : L(`A lista constrói só ${m} itens no primeiro quadro.`, `The list builds only ${m} items in the first frame.`)) };
    }
    case 'rola': {
      const sem = medicoes.some(m => m.semAltura);
      return { ok: !sem, ...(sem ? L('Um ListView dentro de uma Column sem limite de altura: no Flutter isso dá "Vertical viewport was given unbounded height". Envolva em Expanded.', 'A ListView inside a Column with no height limit: in Flutter that gives "Vertical viewport was given unbounded height". Wrap it in Expanded.') : L('A lista tem altura definida e rola.', 'The list has a defined height and scrolls.')) };
    }
    case 'texto_sem_altura_fixa': {
      // altura fixa em volta de texto corta a letra grande (200%): o texto precisa poder crescer
      const presos = [...nos(arv)].filter(x => (x.w === 'SizedBox' || x.w === 'Container') && x.height != null && textos(x).length);
      return { ok: !presos.length, ...(presos.length ? L(`${presos[0].w}(height: ${presos[0].height}) prende um texto: com letra grande ele é cortado. Tire a altura fixa (use padding ou constraints mínimas).`, `${presos[0].w}(height: ${presos[0].height}) traps a text: with large text it gets cut. Drop the fixed height (use padding or minimum constraints).`) : L('Nenhum texto está preso numa altura fixa.', 'No text is trapped in a fixed height.')) };
    }
    default: return { ok: false, pt: `conferência desconhecida: ${c.tipo}`, en: `unknown check: ${c.tipo}` };
  }
}

export const larguras = cs => {
  const ws = new Set([360]);
  for (const c of cs) if (c.tipo === 'sem_estouro') { ws.clear(); for (const w of c.larguras || [320, 412]) ws.add(w); }
  return [...ws];
};
