// Koala.app: os sons do jogo, calculados na hora com Web Audio, sem nenhum arquivo. Cavaquinho e toque de celular.
// Dois controles nos ajustes: os sons do jogo e a voz do bicho. Nada toca antes do primeiro toque da pessoa.
let ligado = true, voz = true, a = null, ultimo = 0;
export const somLigado = () => ligado;
export const vozLigada = () => voz;
export function ligarSons(sons, bicho) { ligado = !!sons; voz = !!bicho; }

const mesa = (a, saida) => {
  const tom = (f, t, d, v, tipo = 'sine', { ate = f, ataque = 0.006, meio = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (meio) o.frequency.exponentialRampToValueAtTime(meio, t + d * 0.4);
    o.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g).connect(saida); o.start(t); o.stop(t + d + 0.03);
  };
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  const corda = (f, t, d, v, brilho = 0.5, perda = 0.996) => {
    const sr = a.sampleRate, n = Math.ceil(sr * d), p = Math.round(sr / f), b = a.createBuffer(1, n, sr), x = b.getChannelData(0);
    for (let i = 0; i < p; i++) x[i] = Math.random() * 2 - 1;
    for (let i = p; i < n; i++) x[i] = perda * (brilho * x[i - p] + (1 - brilho) * x[i - p + (i - p > 0 ? -1 : 0)]);
    for (let i = 0; i < n; i++) x[i] *= 1 - i / n;
    const s = a.createBufferSource(), g = a.createGain(); s.buffer = b; g.gain.value = v; s.connect(g).connect(saida); s.start(t); return s;
  };
  const batida = (f, t, d, v, tipo = 'triangle', cai = 0.55) => tom(f, t, d, v, tipo, { ate: f * cai, ataque: 0.003 });
  const voz = (t, d, v, alt, formas, { tremor = 0, q = 5, ataque = 0.04, solta = 0.35, tipo = 'sawtooth', ar = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(), linha = (p, L) => L.forEach((x, i) => i ? p.linearRampToValueAtTime(x, t + d * i / (L.length - 1)) : p.setValueAtTime(x, t));
    o.type = tipo; linha(o.frequency, alt.length > 1 ? alt : [alt[0], alt[0]]);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.setValueAtTime(v, t + Math.max(ataque, d * (1 - solta))); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    let fim = g; if (tremor) { const m = a.createGain(), l = a.createOscillator(), p = a.createGain(); m.gain.value = 0.55; p.gain.value = 0.45; l.frequency.value = tremor; l.connect(p).connect(m.gain); g.connect(m); fim = m; l.start(t); l.stop(t + d); }
    formas.forEach(([L, w]) => { const k = a.createBiquadFilter(), z = a.createGain(); k.type = 'bandpass'; k.Q.value = q; linha(k.frequency, L.length > 1 ? L : [L[0], L[0]]); z.gain.value = w; o.connect(k).connect(z).connect(g); if (ar) sopro(t, d, v * w * ar, L[0], { ate: L.at(-1), q, ataque }); });
    fim.connect(saida); o.start(t); o.stop(t + d + 0.05);
  };
  return { tom, sopro, corda, batida, voz, a, saida };
};
const VOLUME = {certo: 0.34, erro: 0.48, pagina: 0.59, fim: 0.39, bicho: 0.49};
const SONS = {
  pagina: ({ sopro, tom }, t) => { sopro(t, .13, .3, 1500, { ate: 4200, ataque: .06 }); tom(1100, t + .12, .04, .2); return .2; },
  certo: ({ corda }, t) => { [392, 523, 659, 880].forEach((f, i) => corda(f, t + i * .028, .8, .34, .6)); return .9; },
  erro: ({ corda, batida }, t) => { [392, 494, 622].forEach((f, i) => corda(f, t + i * .025, .14, .4, .6, .95)); batida(260, t + .22, .08, .5); return .4; },
  fim: ({ corda }, t) => { [[392, 523, 659], [440, 523, 698], [392, 587, 784], [523, 659, 784, 1047]].forEach((L, k) => L.forEach((f, i) => { corda(f, t + k * .27 + i * .022, k > 2 ? 1.4 : .4, .32, .6); if (k < 3) corda(f, t + k * .27 + .14 + i * .012, .18, .2, .6); })); return 2.3; },
  bicho: ({ voz }, t) => { [0, .75].forEach(d => { voz(t + d, .36, .55, [120, 150], [[[700, 1300], 1], [[2300], .5]], { q: 2, tremor: 34, ar: 1.2, ataque: .1 }); voz(t + d + .4, .3, .9, [95, 70], [[[420, 300], 1], [[1000], .5]], { q: 2.5, tremor: 26, ataque: .04, ar: .4 }); }); return 1.55; } 
};
function tocar(nome) {
  if (document.hidden || (navigator.userActivation && !navigator.userActivation.hasBeenActive)) return;
  try {
    a ||= new (window.AudioContext || window.webkitAudioContext)();
    if (a.state === 'suspended') a.resume();
    const g = a.createGain(); g.gain.value = VOLUME[nome]; g.connect(a.destination);
    SONS[nome](mesa(a, g), a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
// dois sons no mesmo instante viram um só
function efeito(nome) {
  if (!ligado || performance.now() - ultimo < 250) return;
  ultimo = performance.now(); tocar(nome);
}
export const som = { certo: () => efeito('certo'), erro: () => efeito('erro'), pagina: () => efeito('pagina'), fim: () => efeito('fim') };
let falou = 0;
export function vozDoBicho() {
  if (!voz || performance.now() - falou < 900) return;
  falou = performance.now(); tocar('bicho');
}
