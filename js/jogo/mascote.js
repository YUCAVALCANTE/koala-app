// Koala.app: o bicho que acompanha cada tela (Koala, a guia; Pipo, o aprendiz; Dona Lurdes, da padaria).
// O desenho vem de img/bichos/<quem>.webp (feltro, gerado por ferramentas/arte); as reações são classes que o CSS anima:
// feliz (pulinho), pensa (inclina a cabeça; passa sozinho), murcha (encolhe os ombros). Com "reduzir movimento" só troca a pose.
import { h } from './ui.js';

const ESTADOS = ['feliz', 'pensa', 'murcha'];

export function bichoVivo({ quem = 'koala', classe = '' } = {}) {
  const el = h('div', { class: `bicho-vivo bicho-${quem} ${classe}`, 'aria-hidden': 'true' },
    h('div', { class: 'bicho-balanca' }, h('img', { class: 'bicho-img', src: `img/bichos/${quem}.webp`, alt: '', width: 240, height: 240, decoding: 'async' })));
  let tempo = null;
  return {
    el,
    reagir(tipo) {
      el.classList.remove(...ESTADOS);
      clearTimeout(tempo);
      if (!tipo) return;
      void el.offsetWidth;
      el.classList.add(tipo);
      // a alegria e a murcha ficam até a próxima resposta; o "pensando" passa sozinho
      if (tipo === 'pensa') tempo = setTimeout(() => el.classList.remove(tipo), 2200);
    },
  };
}
export const koalaVivo = (op = {}) => bichoVivo({ ...op, quem: 'koala' });
