// Koala.app: Web Worker que carrega o motor Dart (WebAssembly) e roda um programa por vez.
// Mensagem de entrada: { id, codigo, funcao }; de saída: { id, resposta } (texto JSON do motor) ou { id, falha }.
import { compileStreaming } from './motor.mjs';

const pronto = (async () => {
  const app = await compileStreaming(fetch(new URL('./motor.wasm', import.meta.url)));
  const inst = await app.instantiate({});
  inst.invokeMain();
})();

self.onmessage = async (e) => {
  const { id, codigo, funcao } = e.data;
  try {
    await pronto;
    const resposta = await self.koalaDart(codigo, funcao);
    self.postMessage({ id, resposta });
  } catch (err) {
    self.postMessage({ id, falha: String(err && err.message || err) });
  }
};
