// Koala.app: abertura do jogo, rotas e telas (início, mapa da vila de Kora, mundo, diário, broches).
// Rotas: #/  #/mundo/N  #/missao/ID  #/revisao  #/diagnostico[/N]  #/projeto  #/diario  #/conquistas  #/certificado
import { aindaFechada } from './cuidados.js';
import { nomeDoMundo } from './nomes.js';
import { t, tx, L, getLang, setLang, idiomaInicial } from './i18n.js';
import { h, rico, anunciar, limpar, cliqueSeparado } from './ui.js';
import * as E from './estado.js';
import { koalaVivo } from './mascote.js';
import { icone } from './icones.js';
import { ligarSons, vozLigada, vozDoBicho } from './sons.js';
import { andarNoMapa } from './caminho.js';
import { telaMissao } from './missao.js';
import { telaRevisao, itensDevidos } from './revisao.js';
import { telaDiagnostico } from './diagnostico.js';
import { telaProjeto } from './projeto.js';
import { telaCertificado } from './certificado.js';
import { calcularConquistas, selo } from './conquistas.js';
import { fecharFoco } from './foco.js';
import { situacao, mundoLiberado, feitasNoMundo, proximaMissao, totalFeitas, dominio } from './progresso.js';
import { iniciarMetricas } from './metricas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';

const raiz = document.getElementById('app');
const topo = document.getElementById('topo');
let C = null;

// clicar no bicho, em qualquer tela: ele dá um pulinho e fala
document.addEventListener('click', e => {
  const b = e.target.closest?.('.bicho-koala, .marco-anda');
  if (!b) return;
  if (!document.documentElement.classList.contains('sem-movimento')) b.animate?.([{ transform: 'translateY(0)' }, { transform: 'translateY(-7%)' }, { transform: 'translateY(0)' }], { duration: 420, easing: 'ease-out', composite: 'add' });
  vozDoBicho();
});

const viajante = () => h('span', { class: 'marco-anda', 'aria-hidden': 'true' }, h('img', { src: 'img/bichos/koala.webp', alt: '', width: 480, height: 480 })); // quem anda pelo mapa até o mundo da vez
const mundoDaVez = () => { const p = proximaMissao(C); return p ? C.missoes[p].mundo : 0; };
// ---------- ajustes visuais ----------
function aplicarAjustes() {
  const a = E.estado().ajustes;
  ligarSons(a.sons !== false, a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('contraste', !!a.contraste);
  const reduz = a.animacoes === false || (a.animacoes == null && matchMedia('(prefers-reduced-motion: reduce)').matches);
  document.documentElement.classList.toggle('sem-movimento', reduz);
}

function abrirAjustes() {
  const voltar = document.activeElement;
  const a = E.estado().ajustes;
  const fechar = () => { dlg.close(); dlg.remove(); voltar?.focus?.(); };
  const alternar = (chave, rot, desc) => {
    const id = `aj-${chave}`;
    const c = h('input', { type: 'checkbox', id, role: 'switch', onchange: () => { if (chave === 'sons') E.ajustar('somBicho', vozLigada()); E.ajustar(chave, c.checked); aplicarAjustes(); if (chave === 'somBicho') vozDoBicho(); } });
    c.checked = chave === 'animacoes' ? !document.documentElement.classList.contains('sem-movimento') : chave === 'somBicho' ? vozLigada() : a[chave] !== false && !!a[chave];
    return h('div', { class: 'aj-linha' }, h('label', { for: id }, rot), c, desc ? h('p', { class: 'small' }, desc) : null);
  };
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { type: 'button', class: 'btn perigo', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); anunciar(t('apagado')); fechar(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagar'));
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('fechar'), onclick: fechar }, '✕')),
    h('div', { class: 'aj-linha' }, h('span', { id: 'aj-idioma' }, t('idioma')),
      h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'aj-idioma' }, ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => { trocarIdioma(l); fechar(); } }, l === 'pt' ? 'Português' : 'English')))),
    alternar('textoMaior', t('textoMaior')), alternar('contraste', t('contraste')), alternar('animacoes', t('animacoes')), alternar('sons', L('Sons do jogo', 'Game sounds')), alternar('somBicho', L('Som do bicho', 'Animal sounds')),
    alternar('metricas', t('metricas'), t('metricasTx')), h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

function trocarIdioma(l) {
  setLang(l, true);
  document.title = t('titulo');
  const u = new URL(location.href); u.searchParams.delete('lang'); history.replaceState(null, '', u);
  rota();
}

// ---------- topo ----------
function montarTopo() {
  limpar(topo).append(h('div', { class: 'topo-in' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': t('voltarCf') }, h('span', { 'aria-hidden': 'true' }, '‹'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/' }, 'Koala', h('b', {}, '.app')),
    h('nav', { class: 'topo-acoes', 'aria-label': L('Atalhos', 'Shortcuts') },
      h('button', { type: 'button', class: 'botao-icone idioma', 'aria-label': L('EN · mudar para inglês', 'PT · switch to Portuguese'), onclick: () => trocarIdioma(getLang() === 'pt' ? 'en' : 'pt') }, getLang() === 'pt' ? 'EN' : 'PT'),
      h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('ajustes'), onclick: abrirAjustes }, icone('engrenagem')),
      botaoConta())));
}

const rodape = () => h('footer', { class: 'rodape' },
  h('p', {}, t('rodape')),
  h('p', { class: 'links' }, h('a', { href: 'ementa/' }, t('ementa')), h('a', { href: '/code-fauna/privacidade/' }, t('privacidade')), h('a', { href: '/code-fauna/termos/' }, t('termosUso')), h('a', { href: 'https://github.com/YUCAVALCANTE/koala-app' }, t('codigo'))));

// ---------- início: a cena da vila, a entrada, o placar, a bancada e o mapa de Kora ----------
function telaInicio() {
  const st = E.estado();
  const prox = proximaMissao(C);
  const nv = E.nivel();
  const novo = !Object.keys(st.missoes).length;
  const cena = h('figure', { class: 'cena' }, h('div', { class: 'cena-in' },
    h('img', { class: 'cena-fundo', src: 'img/cena-kora.webp', width: 1440, height: 900, alt: L('A vila de Kora em feltro costurado: a coala Koala num galho de eucalipto, o petauro Pipo planando até a padaria, a Dona Lurdes (uma vombate de touca e avental) sentada na frente da vitrine com um pão, a farmácia, o posto de saúde, a faixa de pedestres e o ônibus 110 na rua.', 'The village of Kora in stitched felt: Koala the koala on a eucalyptus branch, Pipo the sugar glider gliding to the bakery, Dona Lurdes (a wombat in a chef hat and apron) sitting by the shop window with a loaf, the pharmacy, the health post, the crosswalk and bus 110 on the street.') })));
  const proxDef = prox && C.missoes[prox];
  const entrada = h('section', { class: 'entrada placa-feltro', 'aria-labelledby': 'titulo' },
    h('p', { class: 'kicker' }, L('Apps com Flutter e Dart, do zero à loja', 'Apps with Flutter and Dart, from zero to the store')),
    h('h1', { id: 'titulo', tabindex: '-1' }, 'Koala', h('span', {}, '.app')),
    h('p', { class: 'slogan' }, L('Monte o app da vila. Escreva Dart de verdade.', 'Build the village app. Write real Dart.')),
    h('p', { class: 'lead' }, t('lead')),
    proxDef && !novo ? h('p', { class: 'proxima-missao' }, h('span', {}, t('proximaMissao')), ' ', tx(proxDef.titulo)) : null,
    proxDef ? h('a', { class: 'btn ouro grande', href: `#/missao/${prox}` }, novo ? t('comecar') : t('continuar'))
      : C.projeto && !st.missoes[C.projeto.id]?.concluida ? h('a', { class: 'btn ouro grande', href: '#/projeto' }, t('projeto'))
        : h('a', { class: 'btn ouro grande', href: '#/certificado' }, t('certificado')),
    novo ? h('p', { class: 'small' }, t('primeiraVez'), ' ', h('a', { href: '#/diagnostico' }, t('jaSei'))) : null);
  const meta = st.meta?.porSemana || 0;
  const nivelFrac = nv.prox ? Math.max(0.06, Math.min(1, ((st.xp || 0) - nv.atual) / (nv.prox - nv.atual))) : 1;
  const barra = h('i');
  barra.style.width = `${(nivelFrac * 100).toFixed(0)}%`; // pelo CSSOM: a CSP não deixa atributo style
  const placar = h('section', { class: 'placar placa-feltro', 'aria-label': L('Seu placar', 'Your score') },
    h('div', { class: 'nivel-barra', 'aria-hidden': 'true' }, barra),
    h('dl', {},
      h('div', {}, h('dt', {}, t('xp')), h('dd', {}, String(st.xp || 0))),
      h('div', {}, h('dt', {}, t('nivel')), h('dd', {}, `${nv.n}`, h('small', {}, t(`nivelNome${nv.n}`)))),
      h('div', {}, h('dt', {}, t('sequencia')), h('dd', {}, String(E.sequencia())))),
    h('div', { class: 'meta' }, h('span', { id: 'meta-rot' }, t('meta')),
      h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'meta-rot' }, [2, 3, 5].map(n => h('button', { type: 'button', 'aria-pressed': String(meta === n), onclick: () => { E.definirMeta(meta === n ? 0 : n); rota(); } }, L(`${n} dias`, `${n} days`)))),
      meta ? h('p', { class: 'small' }, t('metaDias', { a: Math.min(E.diasNaSemana(), meta), b: meta })) : null));
  const dev = itensDevidos(C).length;
  const conq = calcularConquistas(C, st);
  // bancada: retalhos costurados, cada um um atalho
  const atalho = (href, cor, ic, rot, sub) => h('li', {}, h('a', { class: `atalho cor-${cor}`, href }, h('span', { class: 'atalho-ic', 'aria-hidden': 'true' }, icone(ic)), h('span', { class: 'atalho-tx' }, h('b', {}, rot), h('small', {}, sub))));
  const bancada = h('nav', { class: 'bancada', 'aria-label': t('gavetas') }, h('ul', {},
    atalho('#/revisao', 'salvia', 'relogio', t('revisao'), dev ? t('revisaoTx', { n: dev }) : t('revisaoNada')),
    atalho('#/diario', 'creme', 'pena', t('diario'), t('diarioTx', { n: totalFeitas(C) })),
    atalho('#/conquistas', 'coral', 'estrela', t('conquistas'), t('conquistasTx', { a: conq.filter(c => c.ganha).length, b: conq.length })),
    atalho('#/diagnostico', 'azul', 'alvo', t('jaSei'), t('jaSeiTx')),
    atalho('#/certificado', 'salvia', 'cracha', t('certificado'), t('certificadoTx', { a: totalFeitas(C), b: C.ordem.length }))));
  limpar(raiz).append(h('div', { class: 'casa' }, cena, h('div', { class: 'casa-faixa' }, entrada, placar), bancada, mapaKora(), rodape()));
  const vez = proximaMissao(C);
  andarNoMapa(raiz.querySelector('.marco-anda'), [...raiz.querySelectorAll('[data-mundo]')].map(el => ({ id: el.dataset.mundo, el })), String(vez ? C.missoes[vez].mundo : ''), { olha: 0 });
}

// ---------- o mapa: os 12 mundos são casas da vila de Kora, em 4 atos (galhos do eucalipto) ----------
// Pontos de encaixe para a arte: .mapa, .ato-N (galho), .mundo-N (casa), .mapa-projeto
function mapaKora() {
  const projetoFeito = C.projeto && E.estado().missoes[C.projeto.id]?.concluida;
  const tudo = totalFeitas(C) >= C.ordem.length;
  return h('section', { class: 'mapa', 'aria-labelledby': 'mapa-t' },
    h('h2', { id: 'mapa-t' }, t('estante')), h('p', { class: 'sub' }, t('estanteTx')),
    h('div', { class: 'mapa-atos' }, C.atos.map((a, ai) => h('section', { class: `mapa-ato ato-${ai + 1}`, 'aria-labelledby': `ato-${ai + 1}` },
      h('h3', { id: `ato-${ai + 1}`, class: 'placa-ato' }, h('span', {}, t('ato', { n: ai + 1 })), ' ', tx(a.nome)),
      h('ul', { class: 'casas' }, C.mundos.filter(m => m.ato === ai + 1).map(casaMundo),
        ai === C.atos.length - 1 && C.projeto ? h('li', { class: `casa-mundo mapa-projeto${tudo ? '' : ' travado'}${projetoFeito ? ' completo' : ''}` },
          tudo ? h('a', { href: '#/projeto' }, conteudoCasa('★', L('Projeto final', 'Final project'), tx(C.projeto.titulo), 'projeto', null, null))
            : h('span', { class: 'casa-in', 'aria-disabled': 'true' }, conteudoCasa('★', L('Projeto final', 'Final project'), tx(C.projeto.titulo), 'projeto', null, L('Abre quando todas as missões estiverem concluídas', 'Opens when every mission is complete')))) : null)))));
}

function conteudoCasa(num, nome, tema, ic, pontos, oculto) {
  return [
    h('span', { class: 'casa-tile', 'aria-hidden': 'true' }, h('img', { src: `img/mundos/${ic}.webp`, alt: '', width: 72, height: 72, loading: 'lazy', decoding: 'async' }), h('span', { class: 'casa-num' }, typeof num === 'number' ? String(num).padStart(2, '0') : num)),
    h('span', { class: 'casa-tx' }, h('span', { class: 'casa-nome' }, nome), h('span', { class: 'casa-tema' }, tema),
      pontos ? h('span', { class: 'casa-pontos', 'aria-hidden': 'true' }, pontos) : null),
    oculto ? h('span', { class: 'visualmente-oculto' }, `. ${oculto}`) : null];
}

function casaMundo(m) {
  const lib = mundoLiberado(C, m);
  const f = feitasNoMundo(m), n = m.missoes.length;
  const pontos = m.missoes.map(id => h('i', { class: situacao(C, id) === 'concluida' ? 'cheia' : '' }));
  const conteudo = conteudoCasa(m.numero, nomeDoMundo(m.nome), tx(m.tema), `mundo-${String(m.numero).padStart(2, '0')}`, pontos, lib ? t('missoesDe', { a: f, b: n }) : t('travado', { n: m.numero - 1 }));
  return h('li', { class: `casa-mundo mundo-${m.numero}${lib ? '' : ' travado'}${f === n ? ' completo' : f ? ' meio' : ''}`, 'data-mundo': m.numero },
    lib ? h('a', { href: `#/mundo/${m.numero}` }, conteudo) : h('span', { class: 'casa-in', 'aria-disabled': 'true' }, conteudo), m.numero === mundoDaVez() ? viajante() : null);
}

// ---------- um mundo: a casa aberta, com as missões costuradas em fila ----------
function telaMundo(n) {
  const m = C.mundos[n - 1];
  if (!m || !mundoLiberado(C, m)) { if (m) aindaFechada(); location.replace('#/'); return; }
  const ato = C.atos[m.ato - 1];
  const vivo = koalaVivo({ classe: 'no-mundo' });
  const tudo = m.missoes.every(id => situacao(C, id) === 'concluida');
  if (tudo) setTimeout(() => vivo.reagir('feliz'), 700);
  limpar(raiz).append(h('div', { class: 'volume' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('div', { class: `mundo-aberto ato-${m.ato} mundo-${m.numero}` },
      h('section', { class: 'mundo-cab' },
        h('img', { class: 'mundo-tile', src: `img/mundos/mundo-${String(m.numero).padStart(2, '0')}.webp`, alt: '', width: 150, height: 150 }),
        h('div', { class: 'mundo-tit' },
          h('p', { class: 'kicker' }, `${t('ato', { n: m.ato })} · ${tx(ato.nome)} · ${t('mundo', { n: m.numero })}`),
          h('h1', { tabindex: '-1' }, nomeDoMundo(m.nome), h('small', {}, tx(m.tema))),
          rico(m.missao, 'p', { class: 'lead' }))),
      h('section', { class: 'mundo-missoes', 'aria-labelledby': 'sum-t' },
        h('h2', { id: 'sum-t', class: 'visualmente-oculto' }, t('sumario')),
        h('ol', { class: 'sumario' }, m.missoes.map((id, i) => {
          const mi = C.missoes[id], sit = situacao(C, id);
          const d = dominio(C, id);
          return h('li', { class: `cap ${sit}` },
            h('span', { class: 'cap-botao', 'aria-hidden': 'true' }, h('b', {}, String(i + 1))),
            h('div', { class: 'cap-tx' },
              h('p', { class: 'cap-tit' }, tx(mi.titulo), mi.desafio ? h('span', { class: 'tag' }, t('desafioAto')) : null),
              h('p', { class: 'cap-sit' }, t(sit === 'travada' ? 'nova' : sit), d ? ` · ${t(`nivel${d}`)}` : '')),
            sit === 'travada' ? h('span', { class: 'cap-trava' }, L('Depois da anterior', 'After the previous one'))
              : h('a', { class: `btn ${sit === 'concluida' ? 'couro' : 'ouro'} mini`, href: `#/missao/${id}`, 'aria-label': `${t(sit === 'concluida' ? 'jogarDeNovo' : sit === 'emAndamento' ? 'retomar' : 'jogar')}: ${tx(mi.titulo)}` },
                t(sit === 'concluida' ? 'jogarDeNovo' : sit === 'emAndamento' ? 'retomar' : 'jogar')));
        }))),
      h('div', { class: 'mundo-chao' },
        h('section', { class: 'mundo-sabe placa-feltro' }, h('h2', {}, t('vaiSaber')), rico(m.sabe)),
        vivo.el)),
    rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- diário: as regras das missões concluídas, bordadas em etiquetas ----------
function telaDiario() {
  const feitas = C.ordem.filter(id => E.estado().missoes[id]?.concluida);
  limpar(raiz).append(h('div', { class: 'volume' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('article', { class: 'diario' }, h('h1', { tabindex: '-1' }, t('diario')),
      h('p', { class: 'sub' }, L('Cada missão concluída deixa aqui a sua regra, bordada na etiqueta do mundo.', 'Each mission you complete leaves its rule here, stitched on the world\'s label.')),
      feitas.length ? h('div', { class: 'placas' }, C.mundos.filter(m => m.missoes.some(id => feitas.includes(id))).map(m => h('section', { class: `placa placa-feltro ato-${m.ato}` },
        h('h2', {}, h('span', { class: 'placa-n' }, String(m.numero).padStart(2, '0')), ' ', nomeDoMundo(m.nome), h('small', {}, tx(m.tema))),
        h('ul', {}, m.missoes.filter(id => feitas.includes(id)).map(id => h('li', {}, h('b', {}, tx(C.missoes[id].titulo)), rico(C.missoes[id].regra, 'span')))))))
        : h('div', { class: 'vazio placa-feltro' }, h('img', { src: 'img/bichos/koala.webp', alt: '', width: 72, height: 72 }),
          h('p', {}, L('O diário ainda está vazio. Cada missão concluída deixa aqui a sua regra.', 'The journal is still empty. Each mission you complete leaves its rule here.')))),
    chaoComKoala(feitas.length ? 'feliz' : 'pensa'),
    rodape()));
  raiz.querySelector('h1').focus();
}

// a Koala no fim da página (diário e broches); reage quando você chega até ela
function chaoComKoala(estado) {
  const vivo = koalaVivo({ classe: 'no-chao' });
  if (estado && 'IntersectionObserver' in window) {
    const ob = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { ob.disconnect(); setTimeout(() => vivo.reagir(estado), 300); } }, { threshold: .6 });
    ob.observe(vivo.el);
  }
  return h('div', { class: 'chao-koala' }, vivo.el);
}

// ---------- conquistas: broches de feltro pregados num retalho ----------
function telaConquistas() {
  const lista = calcularConquistas(C, E.estado());
  const n = lista.filter(c => c.ganha).length;
  limpar(raiz).append(h('div', { class: 'volume' },
    h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('article', { class: 'selos-pag' }, h('h1', { tabindex: '-1' }, t('conquistas')),
      h('p', { class: 'sub' }, L(`Broches por coisas que o jogo consegue ver você fazer. Não liberam nada. ${n} de ${lista.length} ganhos.`, `Badges for things the game can see you do. They unlock nothing. ${n} of ${lista.length} earned.`)),
      h('ul', { class: 'selos' }, lista.map(c => h('li', { class: c.ganha ? 'ganho' : '' }, selo(c, c.ganha),
        h('p', { class: 'selo-nome' }, L(c.nome.pt, c.nome.en)), h('p', { class: 'small' }, L(c.desc.pt, c.desc.en)),
        h('p', { class: 'selo-prog' }, c.ganha ? L('Ganho', 'Earned') : `${c.a}/${c.b}`))))),
    chaoComKoala(n ? 'feliz' : null),
    rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- roteador ----------
function rota() {
  if (!C) return;
  document.querySelectorAll('dialog[open]').forEach(d => { if (!d.classList.contains('ajustes')) return; });
  const [, tela, arg] = (location.hash || '#/').replace(/^#/, '').split('/');
  fecharFoco();
  montarTopo();
  document.title = t('titulo');
  if (tela === 'missao') telaMissao(C, raiz, arg);
  else if (tela === 'mundo') telaMundo(+arg);
  else if (tela === 'revisao') telaRevisao(C, raiz);
  else if (tela === 'diagnostico') telaDiagnostico(C, raiz, arg ? +arg : null);
  else if (tela === 'projeto') telaProjeto(C, raiz);
  else if (tela === 'diario') telaDiario();
  else if (tela === 'conquistas') telaConquistas();
  else if (tela === 'certificado') { limpar(raiz); telaCertificado(C, raiz); raiz.querySelector('h1')?.focus(); }
  else { telaInicio(); if (rota.vezes++) raiz.querySelector('h1')?.focus(); else scrollTo(0, 0); }
}
rota.vezes = 0;

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial());
  aplicarAjustes();
  matchMedia('(prefers-reduced-motion: reduce)').addEventListener?.('change', aplicarAjustes);
  try {
    const r = await fetch('conteudo/jogo.json?v=1');
    C = await r.json();
  } catch {
    limpar(raiz).append(h('p', { class: 'erro-carga' }, t('erroCarregar')));
    return;
  }
  addEventListener('hashchange', rota);
  iniciarMetricas();
  rota();
  if (!E.armazenamentoOk()) anunciar(t('semArmazenamento'));
  const aoMudarConta = () => { if (!document.body.classList.contains('em-foco')) rota(); else montarTopo(); };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();
