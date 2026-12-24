# Como escrever o conteúdo do Koala.app

O conteúdo fica em `ferramentas/ato*.py` (um arquivo por grupo de mundos) e `ferramentas/projeto_final.py`.
`python3 ferramentas/gerar_conteudo.py` junta tudo em `conteudo/jogo.json`. A DSL está em `ferramentas/conteudo.py`.

## Princípio

O curso leva quem tem lógica básica até o nível de quem trabalha com Flutter. **Ninguém sai só reconhecendo**:
toda missão tem pelo menos um exercício em que a pessoa **escreve código** (`dart` ou `tela`), conferido por
comportamento. Escolha e apontar linha servem para ler, prever e decidir; não são o centro.

## Tipos de exercício

| Tipo | Para quê |
|---|---|
| `dart` | Escrever Dart que roda no navegador (dart_eval em WebAssembly). Testes = expressões Dart com o resultado esperado em texto. |
| `tela` | Montar uma tela com widgets do Flutter. O jogo desenha em várias larguras e com letra 200%, e confere estouro, widgets, textos e rótulos. |
| `lab` | Oficina: mexer em ajustes de um pedaço de app simulado (`js/jogo/oficina.js`) e ver código e prévia. |
| `linha` | Apontar a linha de um trecho de código (o defeito, o que dispara o build...). |
| `escolha`, `multipla`, `classificar`, `ordenar`, `numero` | Ler, prever, decidir, calcular. |

### `dart`: o que o motor roda

Dart 3 completo no que importa ao curso: classes, construtores nomeados e `const`, `final`/`late`, null safety,
`==`/`hashCode`, enums com campos, extension, mixin, generics, `sealed` + `switch` com padrões (inclusive mapas e
records), records, exceções (`try`/`on`/`catch`/`finally`), coleções (List, Map, Set, `fold`, `where`, `map`,
`sort`, spread, collection-if/for), `async`/`await`, `Future.wait`, `.timeout`, `Completer`, `Stream`, `async*`,
`StreamController`, `Timer`, ordem do event loop (microtask antes de evento), `dart:math`, `dart:convert`
(`jsonDecode`/`jsonEncode`), `dart:async`. **Não há** `dart:io`, `dart:isolate`, Flutter de verdade nem pacotes:
para HTTP, banco, permissões etc., escreva uma interface (`abstract interface class Api`) e um falso no código
inicial. Testes: `teste(L(rótulo), "expressão Dart", "texto esperado")`; a expressão pode usar `await`; listas e
mapas comparam pelo `toString` (`[1, 2]`, `{a: 1}`). Cada teste roda isolado num `try`; erro conta como falha.
Bons testes pegam o defeito típico (o caso de borda), não só o caso feliz. Ideias fortes: escrever a função que
falta; corrigir um bug real; refatorar mantendo os testes; **escrever testes** (a pessoa escreve
`bool meusTestes(int Function(List<int>) total)` e os testes do jogo conferem que ele rejeita versões com defeito e
aceita a certa).

### `tela`: widgets disponíveis (`js/motor/kora_ui.dart`)

Scaffold, AppBar, SafeArea, Center, Padding, SizedBox, Container, Column, Row, Wrap, Expanded, Flexible, Spacer,
Text (maxLines, overflow, style: TextStyle(fontSize, fontWeight)), Icon (Icons: add, remove, delete, close,
check, shopping_cart, search, arrow_back, refresh, person, favorite, favorite_border, directions_bus,
local_pharmacy, bakery_dining, camera_alt, error_outline, calendar_today), IconButton (tooltip), FilledButton,
OutlinedButton, TextButton, FloatingActionButton, Card, Divider, CircleAvatar, ListTile, TextField
(InputDecoration), SingleChildScrollView, ListView, ListView.builder, GridView.count, Semantics, MergeSemantics,
ExcludeSemantics; EdgeInsets.all/symmetric/only/fromLTRB, MainAxisAlignment, CrossAxisAlignment, MainAxisSize,
TextOverflow, FontWeight, Color, Colors.white/black. A classe é um `StatelessWidget` com `build`. O layout segue o
Flutter: Row não quebra linha e dá ao texto a largura que ele pede; Expanded divide o que sobra; ListView dentro de
Column precisa de Expanded. Sem estado (`setState`) nas telas: estado se pratica em `dart`.
Checagens: `sem_estouro` (larguras, escala 1 ou 2), `existe`/`nao_existe` (filtro por campos do mapa do widget, ex.
`{"w": "ListView", "builder": True}`), `textos`, `rotulos` (botão só de ícone precisa de tooltip ou Semantics),
`construidos_max`, `rola`.

## O app da vila, construído por etapas

O mesmo domínio atravessa o curso, e o projeto final junta as peças. Use estes nomes (adapte só o necessário):

```dart
class Produto {            // padaria e farmácia
  final String id;
  final String nome;
  final int precoCentavos;  // dinheiro sempre em centavos int
  const Produto({required this.id, required this.nome, required this.precoCentavos});
}
class ItemCarrinho { final Produto produto; final int quantidade; const ItemCarrinho(this.produto, this.quantidade); }
class Horario { final String linha; final DateTime saida; const Horario(this.linha, this.saida); }  // ônibus 110
class Consulta { final String id; final DateTime quando; final String especialidade; ... }        // posto de saúde
sealed class Carga<T> {}   // estado de tela que vem da rede
class Carregando<T> extends Carga<T> {}
class Falhou<T> extends Carga<T> { final String mensagem; Falhou(this.mensagem); }
class Vazio<T> extends Carga<T> {}
class Pronto<T> extends Carga<T> { final T dados; Pronto(this.dados); }
abstract interface class ApiKora { Future<List<Horario>> horarios(String linha); Future<String> enviarPedido(Pedido p, {required String chave}); }
```

- Ato 1 (Pocket, Screens, Dart): requisitos, primeiras telas, modelos e regras de preço (Carrinho com total,
  desconto, `copyWith`, `sealed Carga`).
- Ato 2 (Widgets, State, Routes): telas da vila, ViewModel (`ChangeNotifier`) testável, navegação.
- Ato 3 (Forms, Storage, Network): validação (CPF, telefone), repositório offline com fila, API com retry,
  timeout e idempotência.
- Ato 4 (Permissions, Inclusive, Release): permissões e privacidade, acessibilidade, testes, publicação.
- A última missão de cada ato (`desafio=True`) é **integradora**: junta mundos (ex.: um bug que só aparece com
  rede lenta + estado + ciclo de vida) e pede explicar o raciocínio.
- Projeto final: tarefas `dart` e `tela` que montam o app de serviços (com pontos) + decisões defendidas.

## Regras de texto

- PT e EN sempre (`L(pt, en)`), EN britânico natural. Sem travessão.
- Uma certa por `escolha`; distratores plausíveis, específicos e do mesmo tamanho; a certa não pode ser a mais
  longa (>40%) nem a mais curta (>38%) com frequência (o CI confere). Sem distrator absurdo.
- Exatamente 2 pistas (leve, forte). Revisões são mini-casos novos, não definições.
- Código para Flutter 3.50 / Dart 3.14 (dez/2026): `import 'package:material_ui/material_ui.dart';`.
- Fontes da revisão de conteúdo (CKU, a cada 2 meses): docs.flutter.dev, dart.dev, developer.android.com,
  developer.apple.com, pub.dev, Lei 13.709/2018 (LGPD). Última consulta: 23/12/2026.

## Recursos novos do motor (23/12, depois da segunda revisão)

- **Telas com estado**: `StatefulWidget`, `State<T>` (`initState`, `didUpdateWidget`, `dispose`, `mounted`, `widget`), `setState`. O State fica preso ao caminho do widget na árvore e ao tipo (com `ValueKey` entra na chave), como o Element do Flutter. Novos widgets: `CircularProgressIndicator(semanticsLabel:)`, `Switch(value:, onChanged:)`, `Checkbox`, `SwitchListTile`; `TextField(onChanged:)`.
- **`tela(..., toques=[...])`**: antes de conferir, o jogo toca nos rótulos em ordem (texto do botão ou `tooltip`) e só reconstrói o que pediu `setState` (sem `setState`, a tela não muda: pega o bug clássico). `"campo:Rótulo=texto"` digita num `TextField` pelo `labelText`.
- **Testes de widget escritos pela pessoa**: `dart(..., widgets=True)` coloca a mini biblioteca antes do código. Existe um flutter_test em miniatura: `testWidgets`, `WidgetTester` (`pumpWidget`, `pump`, `pumpAndSettle`, `tap`, `enterText`), `find.text/textContaining/byTooltip/byIcon/byKey/byType/bySemanticsLabel`, `expect` com `findsOneWidget/findsNothing/findsWidgets/findsNWidgets(n)/findsAtLeastNWidgets(n)` ou igualdade, `TestFailure`. O teste do exercício usa `rodarTestesDeWidget(() => meusTestes(() => const MinhaTela()))`, que devolve `ok` ou `falhou: <teste>: <motivo>`. Padrão: a pessoa escreve `void meusTestes(Widget Function() criar)` e o exercício confere que dá `ok` com a versão certa e `falhou...` com 3 ou 4 versões com defeito (escreva cada versão com defeito como classe própria no `inicial`/`solucao`, ou num trecho fixo do enunciado que a pessoa não precisa mexer). Para checar só o começo: `'${(await rodarTestesDeWidget(...)).startsWith('falhou')}'` espera `true`.
- **Conferência do código-fonte**: `exige=[regra_codigo(r'async\*', L(...), ...)]` e `proibe=[regra_codigo(r'!\.', ...)]` em `dart` e `tela`. Regex do JavaScript (use só o comum a Python e JS), aplicada sem os comentários. Use sempre que o enunciado disser "sem usar X" ou "use Y": exigência sem conferência não vale.
- **Conferência `texto_sem_altura_fixa`** em `tela`: nenhum `SizedBox`/`Container` com `height` em volta de texto.
- **Revisões** aceitam `escolha`, `linha`, `dart`, `ordenar` e `classificar`. Cada missão precisa de pelo menos 1 revisão que peça código (`linha` ou `dart` curto); revisões nunca são definição, são mini-casos.
- **Pistas**: a 2ª pista é conceitual (aponta a ideia, a API ou o caso que falha), nunca o código pronto. A solução abre sozinha depois de 3 tentativas erradas e vale metade do XP.
- **Oficinas**: antes de ver a prévia a pessoa marca o que acha que vai falhar; o jogo mostra quanto da previsão acertou.
- Limites que continuam: sem `dart:io`, isolates, pacotes, Flutter real; `Duration` aparece como `0:00:03.000000`.
