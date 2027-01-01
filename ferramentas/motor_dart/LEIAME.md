# Motor Dart do Koala.app

Roda no navegador o Dart que a pessoa escreve nos exercícios. É o [dart_eval](https://pub.dev/packages/dart_eval) 1.0.2
(compilador e interpretador de Dart escrito em Dart) compilado para WebAssembly. O jogo usa três arquivos gerados,
todos em `js/motor/`: `motor.wasm`, `motor.mjs` e `motor.support.js`. Eles são carregados por `js/motor/trabalhador.js`,
um Web Worker; `js/jogo/dart.js` manda o programa, espera a resposta com tempo máximo e descarta o worker se o código
entrar em laço infinito.

`web/main.dart` expõe uma função `koalaDart(codigo, funcao)` que compila o programa, roda a função pedida e devolve um
texto JSON: `{"ok": true, "valor": "..."}` ou `{"ok": false, "fase": "compilar" | "rodar", "erro": "..."}`.

## Gerar o motor.wasm

Precisa do SDK do Dart 3.8 ou mais novo (o que vem com o Flutter serve).

```bash
cd ferramentas/motor_dart
dart pub get
dart compile wasm -O2 --no-source-maps -o ../../js/motor/motor.wasm web/main.dart
```

O comando grava `motor.wasm`, `motor.mjs` e `motor.support.js` em `js/motor/`. Depois de gerar, rode
`node testes/codigo.mjs http://localhost:8765/`: ele executa cada exercício de Dart e de tela no motor novo e confere que o
código inicial falha e a solução passa.

## A biblioteca de widgets

`js/motor/kora_ui.dart` é o pedaço da API do Flutter que os exercícios de tela usam, reescrito em Dart puro: cada widget
vira um mapa que `js/jogo/tela.js` desenha. O jogo baixa esse arquivo e o junta ao código da pessoa antes de compilar, então
mudar a biblioteca não exige gerar o motor de novo. `lib/kora_ui.dart.txt` é uma cópia para consulta; mantenha as duas
iguais (`cmp lib/kora_ui.dart.txt ../../js/motor/kora_ui.dart`).

## O que foi remendado no dart_eval (terceiros/dart_eval)

`pubspec.yaml` usa a cópia em `terceiros/dart_eval` no lugar do pacote do pub (`dependency_overrides`). Cada mudança está
marcada no código com um comentário `Koala.app:`. Licença do dart_eval: BSD-3-Clause (`terceiros/dart_eval/LICENSE`).
A página `benchmark/latency_chart.html` da cópia foi retirada: o jogo não usa, e ela carregava script de outro endereço.

1. **Conjuntos e mapas no WebAssembly** (`lib/src/eval/runtime/typed/typed_collections.dart`). O dart_eval guarda `Set` e
   `Map` em `LinkedHashSet`/`LinkedHashMap` com igualdade e hash próprios (para usar o `==` e o `hashCode` das classes do
   programa). No dart2wasm, chamar o `hashCode` por esse fecho cai numa instrução `unreachable` e o motor morre com
   "RuntimeError: unreachable". As classes `_Conjunto` e `_Mapa` trocam isso por uma tabela de baldes por hash, com a
   mesma igualdade e a mesma ordem de inserção. Sem isso, qualquer exercício com `Set` ou `Map` quebrava no navegador.
2. **`List.indexOf`, `lastIndexOf`, `remove` e `Iterable.contains` com o `==` do programa** (`core/list.dart`,
   `core/iterable.dart`, funções `iguais`, `indiceDe` e `ultimoIndiceDe` em `typed_collections.dart`). O original compara os
   valores embrulhados do interpretador, então `lista.contains(Produto('pão'))` dava `false` mesmo com o `==` sobrescrito.
   Os exercícios ensinam justamente a sobrescrever `==` e `hashCode`.
3. **`Map.forEach` com assinatura tipada** (`core/map.dart`). O parâmetro `action` era um `Function` sem tipos, e o fecho
   `(k, v) => ...` não inferia `K` e `V`: usar `v` como `int` dentro dele não compilava.
4. **`Completer.complete` com instância de classe do programa** (`async/completer.dart`). O original lia o valor do
   hospedeiro de qualquer `$Value`, o que lança `UnsupportedError` para objetos de classes escritas pela pessoa; agora eles
   seguem como estão. O `future` do `Completer` também não reembrulha um valor que já é do interpretador.

Ao atualizar o dart_eval, baixe a versão nova, reaplique esses quatro remendos (procure `Koala.app:` na cópia atual), gere o
motor e rode `testes/codigo.mjs` e `testes/jogo.mjs`.
