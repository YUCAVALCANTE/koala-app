# Arte de feltro do Koala.app

Toda a arte do jogo e da ementa é desenhada em código: formas simples (shapely) viram SVG com filtros de feltro
e pesponto tracejado, e o Chromium (Playwright) renderiza cada SVG em PNG, que vira WebP.

- `feltro.py`: paleta, filtros de textura, `peca()` (recorte de feltro com pesponto), sombras e bordado.
- `bichos.py`: Koala (coala), Pipo (petauro-do-açúcar) e Dona Lurdes (vombate sentado, com avental e touca).
- `cena.py`: a vila de Kora (eucalipto, padaria, rua, ônibus 110). `cena(ementa=True)` é a versão do topo da ementa.
- `arte_jogo.py`: bichos, cena, medalhões dos 12 mundos e do projeto, para `img/`.
- `arte_ementa.py`: mapas dos quatro eucaliptos (computador e celular) e fundos dos cartões dos personagens.
- `texturas.py`: ladrilhos de feltro usados no CSS.
- `render-lote.cjs`: renderiza os SVGs listados em `lista.txt` (`nome largura altura transparente`).

Exemplo:

```
pip install shapely pillow
python3 ferramentas/arte/arte_jogo.py /tmp/arte
node ferramentas/arte/render-lote.cjs /tmp/arte 2
```

Depois converta os PNGs para WebP (Pillow) e confira em captura no computador e no celular.
