// Koala.app: Web Worker que carrega o motor Dart (WebAssembly) e roda um programa por vez.
// Mensagem de entrada: { id, codigo, funcao }.
// De saída: { baixou } enquanto o motor chega, { pronto } quando ele abre, { id, rodando } quando chega a vez do programa,
// e { id, resposta } (texto JSON do motor) ou { id, falha, rede }. rede: o motor não chegou, tentar de novo pode resolver.
import { compileStreaming } from './motor.mjs';

const pronto = (async () => {
  let faltaRede = true;
  try {
    const r = await fetch(new URL('./motor.wasm', import.meta.url));
    if (!r.ok) throw new Error(`motor ${r.status}`);
    let bytes = 0;
    const conta = new TransformStream({
      transform(pedaco, c) { bytes += pedaco.byteLength; self.postMessage({ baixou: bytes }); c.enqueue(pedaco); },
      flush() { faltaRede = false; },
    });
    const app = await compileStreaming(new Response(r.body.pipeThrough(conta), { headers: { 'content-type': 'application/wasm' } }));
    const inst = await app.instantiate({});
    inst.invokeMain();
    self.postMessage({ pronto: true });
  } catch (err) { throw Object.assign(new Error(String(err && err.message || err)), { rede: faltaRede && !(err instanceof WebAssembly.CompileError) }); }
})();
pronto.catch(() => {}); // quem pediu um programa recebe a falha; aqui só evita o aviso de promessa sem dono

self.onmessage = async (e) => {
  const { id, codigo, funcao } = e.data;
  try {
    await pronto;
    self.postMessage({ id, rodando: true });
    const resposta = await self.koalaDart(codigo, funcao);
    self.postMessage({ id, resposta });
  } catch (err) {
    self.postMessage({ id, falha: String(err && err.message || err), rede: !!(err && err.rede) });
  }
};
