// Koala.app: roda o Dart que a pessoa escreve, num Web Worker com o motor em WebAssembly (js/motor/).
// Monta o programa (biblioteca de widgets + código da pessoa + testes), espera a resposta com tempo máximo
// e traduz os erros do compilador para algo que dê para agir.

let trabalhador = null, fila = 0;
const pendentes = new Map();
const BIBLIOTECA = { texto: null };

function novoTrabalhador() {
  trabalhador = new Worker(new URL('../motor/trabalhador.js', import.meta.url), { type: 'module' });
  trabalhador.onmessage = e => { const p = pendentes.get(e.data.id); if (p) { pendentes.delete(e.data.id); p(e.data); } };
  trabalhador.onerror = () => { for (const p of pendentes.values()) p({ falha: 'motor' }); pendentes.clear(); trabalhador = null; };
}

// carrega o motor cedo (a primeira compilação demora um pouco mais)
export function aquecer() { if (!trabalhador) { novoTrabalhador(); rodar('int main() => 0;', 'main').catch(() => {}); } }

export async function biblioteca() {
  if (BIBLIOTECA.texto == null) BIBLIOTECA.texto = await (await fetch(new URL('../motor/kora_ui.dart', import.meta.url))).text();
  return BIBLIOTECA.texto;
}

// Roda e devolve { ok, valor } ou { ok: false, fase: 'compilar' | 'rodar' | 'tempo' | 'motor', erro }
export function rodar(codigo, funcao, limite = 6000) {
  if (!trabalhador) novoTrabalhador();
  const id = ++fila;
  return new Promise(resolve => {
    const relogio = setTimeout(() => {
      pendentes.delete(id);
      trabalhador?.terminate(); trabalhador = null;   // laço infinito: o worker é descartado e nasce outro
      resolve({ ok: false, fase: 'tempo', erro: '' });
    }, limite);
    pendentes.set(id, d => {
      clearTimeout(relogio);
      if (d.falha) { trabalhador?.terminate(); trabalhador = null; return resolve({ ok: false, fase: 'motor', erro: d.falha }); }
      try { resolve(JSON.parse(d.resposta)); } catch { resolve({ ok: false, fase: 'motor', erro: String(d.resposta) }); }
    });
    trabalhador.postMessage({ id, codigo, funcao });
  });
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
