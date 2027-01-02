// Koala.app: roda o Dart que a pessoa escreve, num Web Worker com o motor em WebAssembly (js/motor/).
// Monta o programa (biblioteca de widgets + código da pessoa + testes), espera a resposta com tempo máximo
// e traduz os erros do compilador para algo que dê para agir.
import { trabalhando } from './espera.js';

let trabalhador = null, fila = 0, pronto = false, vigia = null;
const pendentes = new Map(); // id -> { fim(resposta), rodando() }
const BIBLIOTECA = { texto: null };
const SEM_SINAL = 20000; // quanto esperar sem chegar nenhum pedaço do motor antes de dizer que a internet falhou

// Encerra o worker e responde a quem ainda esperava. O próximo pedido abre um novo.
function encerrar(resposta) {
  clearTimeout(vigia); trabalhador?.terminate(); trabalhador = null; pronto = false;
  const esperando = [...pendentes.values()]; pendentes.clear();
  esperando.forEach(p => p.fim(resposta));
}
// Quem sai da tela com um programa ainda rodando (um laço sem fim, por exemplo) não deixa o da próxima tela esperando.
let rodandoAgora = 0;
globalThis.addEventListener?.('hashchange', () => { if (rodandoAgora) encerrar({ falha: 'encerrado' }); });
function vigiar() { clearTimeout(vigia); vigia = setTimeout(() => encerrar({ falha: 'sem sinal', rede: true }), SEM_SINAL); }
function novoTrabalhador() {
  pronto = false;
  trabalhador = new Worker(new URL('../motor/trabalhador.js', import.meta.url), { type: 'module' });
  trabalhador.onmessage = ({ data: d }) => {
    if (d.baixou) return vigiar();
    if (d.pronto) { pronto = true; clearTimeout(vigia); return; }
    if (d.falha) return encerrar(d);
    const p = pendentes.get(d.id); if (!p) return;
    if (d.rodando) return p.rodando();
    pendentes.delete(d.id); p.fim(d);
  };
  // o arquivo do worker (ou o que ele importa) não chegou
  trabalhador.onerror = e => { e.preventDefault?.(); encerrar({ falha: 'motor', rede: !pronto }); };
  vigiar();
}

// carrega o motor cedo (a primeira compilação demora um pouco mais)
export function aquecer() { if (!trabalhador) { novoTrabalhador(); rodar('int main() => 0;', 'main').catch(() => {}); } }

export async function biblioteca() {
  if (BIBLIOTECA.texto == null) {
    const r = await fetch(new URL('../motor/kora_ui.dart', import.meta.url));
    if (!r.ok) throw new Error(`biblioteca ${r.status}`);
    BIBLIOTECA.texto = await r.text();
  }
  return BIBLIOTECA.texto;
}

// Roda e devolve { ok, valor } ou { ok: false, fase: 'compilar' | 'rodar' | 'tempo' | 'motor' | 'rede', erro }.
// O limite conta só depois que o programa começa a rodar: o download do motor não entra nele.
// aoFase('baixando' | 'rodando') avisa a tela do que está acontecendo.
export function rodar(codigo, funcao, limite = 6000, aoFase) {
  if (!trabalhador) novoTrabalhador();
  const id = ++fila, resposta = new Promise(resolve => {
    let relogio;
    pendentes.set(id, {
      rodando() {
        rodandoAgora = id;
        aoFase?.('rodando');
        relogio = setTimeout(() => {   // laço infinito: o worker é descartado e nasce outro
          pendentes.delete(id); resolve({ ok: false, fase: 'tempo', erro: '' });
          encerrar({ falha: 'encerrado', rede: true });
        }, limite);
      },
      fim(d) {
        if (rodandoAgora === id) rodandoAgora = 0;
        clearTimeout(relogio);
        if (d.falha) return resolve({ ok: false, fase: d.rede ? 'rede' : 'motor', erro: d.falha });
        try { resolve(JSON.parse(d.resposta)); } catch { resolve({ ok: false, fase: 'motor', erro: String(d.resposta) }); }
      },
    });
    if (!pronto) aoFase?.('baixando');
    trabalhador.postMessage({ id, codigo, funcao });
  });
  return aoFase ? trabalhando(resposta) : resposta; // sem tela esperando (aquecimento), o bicho fica quieto
}

const SEP = '‹koala·sep›', ERRO = '‹koala·erro›';
const linhas = s => s.split('\n').length;

// Programa de teste: cada teste é uma expressão Dart; o resultado vira texto e é comparado com o esperado.
// imports de pacotes (package:) são retirados (no jogo, a biblioteca já está lá dentro).
export function semImports(codigo) {
  // tira os imports (a linha fica vazia para não mudar a numeração): pacotes já estão na biblioteca e
  // dart:async, dart:math e dart:convert entram sempre no topo do programa (CABECA)
  return codigo.split('\n').map(l => (/^\s*import\s+['"](package|dart):/.test(l) ? '' : l)).join('\n');
}
const CABECA = "import 'dart:async';\nimport 'dart:math';\nimport 'dart:convert';\n";

export async function montarTeste(codigoAluno, testes, { comWidgets = false, preludio = '' } = {}) {
  const lib = (comWidgets ? await biblioteca() + '\n' : '') + (preludio ? semImports(preludio) + '\n' : '');
  const corpo = semImports(codigoAluno);
  const casos = testes.map(t => `  try { r.add('\${${t.expr}}'); } catch (e) { r.add('${ERRO}\$e'); }`).join('\n');
  const programa = `${CABECA}${lib}${corpo}\n\nFuture<String> _koalaTestes() async {\n  final r = <String>[];\n${casos}\n  return r.join('${SEP}');\n}\n`;
  return { programa, deslocamento: linhas(CABECA) - 1 + linhas(lib) - (lib ? 1 : 0) };
}

export async function montarTela(codigoAluno, widget, toques = null, preludio = '') {
  const lib = await biblioteca() + '\n' + (preludio ? semImports(preludio) + '\n' : '');
  const fim = toques && toques.length
    ? `Future<String> _koalaTela() async => _koalaJson(await _koalaTelaComToques(${widget}(), <String>[${toques.map(t => `'${String(t).replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/\$/g, '\\$')}'`).join(', ')}]));`
    : `String _koalaTela() => _koalaJson(_quadro(${widget}()));`;
  const programa = `${CABECA}${lib}${semImports(codigoAluno)}\n\n${fim}\n`;
  return { programa, deslocamento: linhas(CABECA) - 1 + linhas(lib) - 1 };
}

// Conferência do código-fonte: o que o enunciado exige ou proíbe (comentários não contam)
export function semComentarios(c) { return String(c).replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/[^\n]*/g, ''); }
export function conferirFonte(codigo, ex) {
  const limpo = semComentarios(codigo);
  const r = [];
  for (const x of ex.exige || []) r.push({ ok: new RegExp(x.re).test(limpo), pt: x.pt, en: x.en });
  for (const x of ex.proibe || []) r.push({ ok: !new RegExp(x.re).test(limpo), pt: x.pt, en: x.en });
  return r;
}

export function separarResultados(valor, n) {
  const partes = String(valor).split(SEP);
  return Array.from({ length: n }, (_, i) => {
    const v = partes[i] ?? '';
    return v.startsWith(ERRO) ? { erro: v.slice(ERRO.length) } : { valor: v };
  });
}

// Mensagem do compilador com a linha certa (descontando a biblioteca que vem antes do código da pessoa)
export function explicarErro(r, deslocamento) {
  let msg = String(r.erro || '').replace(/^CompileError:\s*/, '').replace(/\s+at unknown.*$/s, '').replace(/^dart_eval runtime exception:\s*/, '');
  let linha = null;
  msg = msg.replace(/package:default\/main\.dart:(\d+):(\d+)/, (_, l, c) => { linha = Number(l) - deslocamento; return `linha ${linha}, coluna ${c}`; });
  msg = msg.replace(/\s*\(file package:default\/main\.dart\)/, '').replace(/\s+at "[^"]*"/, m => m);
  if (/type 'Null' is not a subtype of type/.test(msg)) msg += ' (um valor nulo foi usado onde não podia: confira os ! e os ?)';
  return { fase: r.fase, msg: msg.trim(), linha };
}
