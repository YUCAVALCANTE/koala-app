# Koala.app

**Create for a mobile world.**

Um curso gratuito de desenvolvimento de apps com **Flutter e Dart**, em forma de jogo, em português e inglês. A vila de Kora precisa de aplicativos para o dia a dia: marcar consulta no posto de saúde, achar o ônibus 110, pedir o pão da Dona Lurdes. Com a coala Koala e o petauro Pipo, você sai de uma tela parada e chega a um app de verdade, com estado, dados, testes, acessível para todo mundo e pronto para a loja.

Jogar: https://yucavalcante.com/koala-app/ · Ementa: https://yucavalcante.com/koala-app/ementa/ · Aulas para ler: https://yucavalcante.com/koala-app/aulas/

## Como se joga

- **12 mundos em 4 atos, 37 missões e um projeto final.** Cada missão começa com um caso da vila, apresenta a ideia e as palavras novas e segue com exercícios; ao final, a regra vai para o diário.
- **Você escreve código de verdade.** Toda missão tem pelo menos um exercício em que a pessoa escreve Dart (`dart`) ou monta uma tela com widgets do Flutter (`tela`). O código roda no navegador e é conferido por comportamento, com testes que mostram o que passou e o que falhou.
- **Oficinas:** antes de testar um ajuste num pedaço de app simulado, você marca o que acha que vai falhar; depois compara a previsão com o resultado.
- Também há perguntas para ler, prever e decidir (escolha, múltipla, classificar, ordenar, apontar a linha, número), dicas em dois níveis, revisão espaçada, selos, o atalho "Já sei um pouco" e certificado.
- **Projeto final:** montar o app de serviços de Kora em sete tarefas de código e defender três decisões de arquitetura (nota mínima 70). Depois, a **bancada** leva o mesmo app para o Flutter completo no seu computador.
- Sem instalar nada e com a primeira missão sem conta. O progresso fica no navegador; a conta (Google, GitHub ou Microsoft) é opcional e serve para guardar o progresso na nuvem e emitir o certificado com código.

## Rodar localmente

O jogo é HTML, CSS e JavaScript sem etapa de build. Sirva a raiz do repositório:

```bash
mkdir -p code-fauna/js && printf '// vazio\n' > code-fauna/js/medicao.js   # contador do hub, só para os testes locais
python3 -m http.server 8765
# abra http://localhost:8765/
```

## Onde fica cada coisa

| Caminho | O que é |
|---|---|
| `ferramentas/ato*.py`, `ferramentas/projeto_final.py` | As missões e o projeto final, escritos numa DSL em Python (`ferramentas/conteudo.py`). Guia de escrita: `ferramentas/AUTORIA.md`. |
| `conteudo/jogo.json` | Gerado por `ferramentas/gerar_conteudo.py`. As soluções do projeto final não vão para ele. |
| `index.html`, `aulas/` | Gerados por `ferramentas/gerar_pagina.py` e `ferramentas/gerar_aulas.py` (texto para busca e leitura sem JavaScript). |
| `ementa/` | Site da ementa, gerado por `scripts/gerar.py` a partir de `conteudo/site.json`. |
| `js/jogo/` | O jogo (módulos ES, sem dependências). |
| `js/motor/` | O motor Dart em WebAssembly e `kora_ui.dart`, o pedaço da API do Flutter que as telas usam. |
| `ferramentas/motor_dart/` | Fonte do motor; como gerar o `motor.wasm` está no `LEIAME.md` da pasta. |
| `bancada/` | O app de serviços de Kora em Flutter completo, com a trilha `TRILHA.md`. |
| `supabase/esquema.sql` | Tabela do progresso, certificado e métricas no Supabase da Code Fauna. |

Nunca edite à mão `conteudo/jogo.json`, `index.html`, `aulas/` ou `ementa/index.html`: mude a fonte e rode o gerador.

## O motor Dart

O Dart que a pessoa escreve é compilado e executado no próprio navegador pelo [dart_eval](https://pub.dev/packages/dart_eval) (um compilador e interpretador de Dart escrito em Dart), compilado para WebAssembly com `dart compile wasm`. Ele roda num Web Worker (`js/motor/trabalhador.js`), então um laço infinito não trava a página. Por isso a CSP do jogo libera `'wasm-unsafe-eval'` e `worker-src 'self'`; continua sem script inline e sem `eval` de JavaScript.

As telas usam `js/motor/kora_ui.dart`: widgets com os mesmos nomes e parâmetros do Flutter (`Scaffold`, `Column`, `Row`, `Expanded`, `Text`, `ListTile`...), escritos em Dart puro. O Dart da pessoa devolve uma árvore de widgets, que o jogo desenha em várias larguras de celular (e com letra 200%) imitando as regras de layout do Flutter, inclusive as listras de estouro.

O dart_eval cobre a maior parte do Dart, mas não tudo. Os exercícios usam só o que ele roda bem; a bancada existe para o Flutter completo.

## A bancada

`bancada/kora_servicos` é o app de serviços de Kora em Flutter de verdade (padaria, farmácia, ônibus 110 e posto de saúde), com `http`, `go_router`, `shared_preferences`, `intl` e gen-l10n. `bancada/TRILHA.md` guia a troca de cada peça pela versão que a pessoa escreveu no jogo, com um teste que prova cada passo. O CI roda `flutter analyze` e `flutter test` nela com o Flutter 3.50.4.

## Testes

Os mesmos que o CI roda (`.github/workflows/testes.yml`), com o servidor local na porta 8765 e `npm install --no-save playwright axe-core`:

```bash
python3 ferramentas/gerar_conteudo.py --conferir && python3 ferramentas/conferir_respostas.py
python3 ferramentas/gerar_pagina.py --conferir && python3 ferramentas/gerar_aulas.py --conferir && python3 scripts/gerar.py --conferir
node testes/codigo.mjs http://localhost:8765/              # cada exercício de código: o inicial falha, a solução passa
node testes/jogo.mjs http://localhost:8765/                # joga as 37 missões, o projeto final e o certificado
KOALA_MISSOES=m03b,m05a node testes/jogo.mjs http://localhost:8765/   # modo rápido: só essas missões
node testes/conta.mjs http://localhost:8765/               # conta com o Supabase simulado
node testes/acessibilidade-jogo.mjs http://localhost:8765/ # axe, WCAG 2.2 AA, em todas as telas
node testes/acessibilidade.mjs http://localhost:8765/ementa/
cd bancada/kora_servicos && flutter analyze && flutter test
```

## Licenças

- Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). Nome e logo seguem a política de marca da Code Fauna.
- `ferramentas/motor_dart/terceiros/dart_eval`: cópia do dart_eval 1.0.2, licença BSD-3-Clause (arquivo `LICENSE` na pasta), com os remendos descritos em `ferramentas/motor_dart/LEIAME.md`. O `js/motor/motor.wasm` é compilado a partir dele.
- `js/vendor/supabase.js`: supabase-js 2.119.2, licença MIT (`js/vendor/LICENSE-supabase-js.txt`).
- Fontes Outfit, Nunito Sans e JetBrains Mono: SIL Open Font License 1.1 (`fontes/OFL-*.txt`).
