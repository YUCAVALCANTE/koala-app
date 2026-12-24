"""Ato 2 · Fundamentar: mundos 4 (Widgets), 5 (State) e 6 (Routes).
Código para Flutter 3.50 / Dart 3.14 (dez/2026): Material vem de package:material_ui."""
from conteudo import *

M = []

# ======================= Mundo 4 · Widgets =======================
CARTAO = r"""import 'package:material_ui/material_ui.dart';

class CartaoProduto extends StatelessWidget {
  const CartaoProduto({super.key, required this.produto});
  final Produto produto;

  @override
  Widget build(BuildContext context) {
    final cor = Theme.of(context).colorScheme.primary;
    return Card(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(produto.nome),
          Text(formatarPreco(produto.precoCentavos)),
          Icon(Icons.bakery_dining, color: cor),
          Text('Assado hoje às 6h'),
        ],
      ),
    );
  }
}"""

TEMA = r"""class AppPadaria extends StatelessWidget {
  const AppPadaria({super.key});

  @override
  Widget build(BuildContext context) {
    final cor = Theme.of(context).colorScheme.primary;
    return MaterialApp(
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.deepOrange),
      ),
      home: Scaffold(
        body: Center(
          child: Text('Pão do dia', style: TextStyle(color: cor)),
        ),
      ),
    );
  }
}"""

M.append(missao("m04a", 4, L("O cartão de produto por dentro", "Inside the product card"), "koala",
  L("O Pipo montou o cartão do pão de queijo e jura que, quando o preço muda, o Flutter \"apaga o cartão e desenha tudo de novo\". A Koala abre o cartão como quem abre um relógio: por fora é uma peça só, por dentro são três árvores trabalhando juntas. Entender essas árvores é o que separa quem copia código de quem sabe por que a tela se comporta como se comporta.",
    "Pipo built the cheese bread card and swears that, when the price changes, Flutter \"wipes the card and draws everything again\". Koala opens the card the way you open a watch: outside it's one piece, inside there are three trees working together. Understanding those trees is what separates copying code from knowing why the screen behaves the way it does."),
  L("Um **widget** é só uma descrição imutável: \"aqui vai um texto com este valor\". Ele é barato, nasce e morre a cada build. Para cada widget montado na tela existe um **Element**, que guarda a posição na árvore, o State e a ligação com o pai, e vive enquanto o widget naquele lugar mantiver o mesmo **tipo** e a mesma **key**. Por baixo, o **RenderObject** mede, posiciona e pinta. Quando o preço muda, o build gera widgets novos, o Element compara com os antigos e só atualiza a propriedade que mudou no RenderObject. Um widget **const** é criado uma vez e reaproveitado: o Flutter vê que é o mesmo objeto e nem desce por ali. O **BuildContext** que o build recebe é o próprio Element, ou seja, a posição na árvore; por isso Theme.of(context) procura o tema **acima** daquele ponto.",
    "A **widget** is just an immutable description: \"a text with this value goes here\". It's cheap, born and discarded on every build. For each widget mounted on screen there's an **Element**, which keeps the position in the tree, the State and the link to its parent, and lives as long as the widget in that spot keeps the same **type** and the same **key**. Underneath, the **RenderObject** measures, positions and paints. When the price changes, build produces new widgets, the Element compares them with the old ones and only updates the property that changed on the RenderObject. A **const** widget is created once and reused: Flutter sees it's the very same object and doesn't even walk down there. The **BuildContext** that build receives is the Element itself, that is, the position in the tree; that's why Theme.of(context) looks for the theme **above** that point."),
  [termo(L("Element", "Element"), L("O objeto que ocupa um lugar na árvore, guarda o State e decide se reaproveita ou recria o que está embaixo.", "The object that holds a place in the tree, keeps the State and decides whether to reuse or rebuild what's below.")),
   termo(L("RenderObject", "RenderObject"), L("Quem faz layout e pintura; é caro, por isso é reaproveitado sempre que possível.", "What does layout and painting; it's expensive, so it's reused whenever possible.")),
   termo(L("const", "const"), L("Objeto criado em tempo de compilação e compartilhado; um widget const nunca precisa ser reconstruído.", "An object created at compile time and shared; a const widget never needs rebuilding."))],
  [escolha(L("O preço do pão de queijo muda de 450 para 500 centavos e o pai reconstrói. O que acontece com o objeto CartaoProduto que estava na tela?", "The cheese bread price changes from 450 to 500 cents and the parent rebuilds. What happens to the CartaoProduto object that was on screen?"),
     [(L("É descartado; um CartaoProduto novo traz o preço, e o Element o compara com o antigo", "It's discarded; a new CartaoProduto carries the price and the Element compares it"), True, L("Isso: widgets são imutáveis, então mudança é sempre um widget novo.", "Right: widgets are immutable, so a change is always a new widget.")),
      (L("Continua o mesmo objeto, e o campo produto recebe o preço novo direto dentro dele", "It stays the same object, and its produto field gets the new price directly inside it"), False, L("O campo é final: um widget nunca muda depois de criado.", "The field is final: a widget never changes after it's created.")),
      (L("É descartado junto com o Element e o RenderObject, e o cartão inteiro é refeito do zero", "It's discarded along with the Element and the RenderObject, and the whole card is redone from scratch"), False, L("Esse é o mito do Pipo: o Element e o RenderObject continuam, porque tipo e key não mudaram.", "That's Pipo's myth: the Element and RenderObject stay, because type and key didn't change."))],
     L("O widget velho vai embora e um novo descreve a tela. O **Element** do mesmo tipo fica e só repassa ao **RenderObject** o que mudou: o texto do preço.", "The old widget goes and a new one describes the screen. The **Element** of the same type stays and only passes on to the **RenderObject** what changed: the price text."),
     [L("Repare que produto é final.", "Notice that produto is final."), L("Tipo e key continuam iguais no mesmo lugar: quem fica?", "Type and key stay the same in that spot: who stays?")],
     contexto=codigo(CARTAO, L("cartao_produto.dart", "cartao_produto.dart"))),
   classificar(L("Cada frase descreve qual das três árvores?", "Which of the three trees does each sentence describe?"),
     [("w", L("Widget", "Widget")), ("e", L("Element", "Element")), ("r", L("RenderObject", "RenderObject"))],
     [(L("Text('Pão de queijo') com o estilo pedido, criado de novo a cada build", "Text('Cheese bread') with the requested style, created again on every build"), "w"),
      (L("Guarda o State de um StatefulWidget enquanto ele ficar no mesmo lugar", "Keeps a StatefulWidget's State while it stays in the same place"), "e"),
      (L("Recebe constraints do pai, escolhe o próprio tamanho e pinta pixels", "Receives constraints from its parent, picks its own size and paints pixels"), "r"),
      (L("É o objeto que o build recebe com o nome de BuildContext", "Is the object build receives under the name BuildContext"), "e"),
      (L("Configuração imutável, barata de criar e de jogar fora", "Immutable configuration, cheap to create and throw away"), "w"),
      (L("Refaz layout só quando é marcado como sujo", "Redoes layout only when marked dirty"), "r")],
     L("Widget descreve, **Element** mantém o lugar (e é o BuildContext), **RenderObject** mede e pinta.", "The widget describes, the **Element** holds the place (and is the BuildContext), the **RenderObject** measures and paints."),
     [L("Qual das três é jogada fora o tempo todo?", "Which of the three is thrown away all the time?"), L("BuildContext é uma interface que o Element implementa.", "BuildContext is an interface the Element implements.")]),
   linha(L("Só uma destas linhas pode ganhar const do jeito que está. Qual?", "Only one of these lines can take const as it is. Which one?"),
     CARTAO, 17,
     L("Text('Assado hoje às 6h') não depende de nada que muda: com **const**, ele é criado uma vez e o Flutter nem reconstrói essa parte. As outras usam produto ou a cor do tema, que só existem em tempo de execução.", "Text('Assado hoje às 6h') depends on nothing that changes: with **const**, it's created once and Flutter doesn't even rebuild that part. The others use produto or the theme colour, which only exist at runtime."),
     [L("const exige que tudo dentro seja conhecido na compilação.", "const requires everything inside to be known at compile time."), L("Procure o texto que é sempre igual.", "Look for the text that's always the same.")],
     porques={14: L("produto.nome muda de cartão para cartão: não é constante.", "produto.nome changes from card to card: not constant."),
              15: L("O preço vem de produto e de uma função: só existe em execução.", "The price comes from produto and a function: it only exists at runtime."),
              16: L("A cor vem de Theme.of(context), lida em execução.", "The colour comes from Theme.of(context), read at runtime.")}),
   escolha(L("O Pipo pôs o tema laranja no MaterialApp, mas o texto sai roxo, a cor padrão. Por quê?", "Pipo set the orange theme on MaterialApp, but the text comes out purple, the default colour. Why?"),
     [(L("O context de AppPadaria está acima do MaterialApp e só acha o tema padrão", "AppPadaria's context sits above MaterialApp and only finds the default"), True, L("Isso: o tema laranja só existe para quem está abaixo do MaterialApp.", "Right: the orange theme only exists for what's below MaterialApp.")),
      (L("ColorScheme.fromSeed gera roxo de propósito quando a semente é deepOrange", "ColorScheme.fromSeed deliberately produces purple when the seed is deepOrange"), False, L("A semente laranja gera tons de laranja; o problema é onde o tema foi lido.", "An orange seed produces orange tones; the problem is where the theme was read.")),
      (L("TextStyle ignora a cor quando o texto está dentro de um Center e de um Scaffold", "TextStyle ignores the colour when the text is inside a Center and a Scaffold"), False, L("A cor é aplicada; ela só foi calculada com o tema errado.", "The colour is applied; it was just computed with the wrong theme."))],
     L("**BuildContext é posição.** Theme.of sobe a árvore a partir dali; o context do AppPadaria está acima do MaterialApp que cria o tema. Leia o tema num widget de baixo (outro widget ou um Builder).", "**BuildContext is a position.** Theme.of walks up the tree from there; AppPadaria's context is above the MaterialApp that creates the theme. Read the theme in a widget further down (another widget or a Builder)."),
     [L("De onde Theme.of começa a procurar?", "Where does Theme.of start searching from?"), L("Quem cria o tema laranja: o pai ou o filho do context?", "Who creates the orange theme: the context's parent or its child?")],
     contexto=codigo(TEMA, L("app.dart", "app.dart"))),
   ordenar(L("O preço mudou e o pai pediu um build. Ponha em ordem o que o Flutter faz.", "The price changed and the parent asked for a build. Put in order what Flutter does."),
     [L("O build do pai devolve widgets novos, entre eles um CartaoProduto novo", "The parent's build returns new widgets, including a new CartaoProduto"),
      L("O Element do cartão vê que o tipo e a key são os mesmos e fica", "The card's Element sees the type and key are the same and stays"),
      L("Os filhos const são o mesmo objeto de antes e são pulados", "The const children are the same object as before and are skipped"),
      L("O Text do preço repassa o texto novo ao seu RenderObject, que é marcado como sujo", "The price Text passes the new text to its RenderObject, which is marked dirty"),
      L("No próximo quadro, só o que ficou sujo refaz layout e pintura", "On the next frame, only what got dirty redoes layout and painting")],
     L("Build gera a descrição, o **Element** reconcilia, o **const** é pulado e o **RenderObject** só refaz o que ficou sujo.", "Build produces the description, the **Element** reconciles, **const** is skipped and the **RenderObject** only redoes what got dirty."),
     [L("Começa pela descrição e termina nos pixels.", "It starts with the description and ends with pixels."), L("Layout e pintura acontecem no quadro seguinte, não durante o build.", "Layout and painting happen on the next frame, not during build.")]),
   multipla(L("Marque o que é verdade sobre widgets const.", "Mark what's true about const widgets."),
     [(L("Duas expressões const Text('Sonho') iguais viram o mesmo objeto na memória", "Two identical const Text('Sonho') expressions become the same object in memory"), True),
      (L("Quando o pai reconstrói, o Flutter pula a subárvore const porque o widget é idêntico", "When the parent rebuilds, Flutter skips the const subtree because the widget is identical"), True),
      (L("Um widget const pode mostrar o preço atual, desde que o preço seja final", "A const widget can show the current price, as long as the price is final"), False),
      (L("const também deixa o RenderObject mais rápido de pintar em cada quadro", "const also makes the RenderObject faster to paint on every frame"), False),
      (L("O lint prefer_const_constructors avisa onde dá para pôr const", "The prefer_const_constructors lint flags where const can be added"), True)],
     L("const canoniza o objeto e permite pular o rebuild. Não serve para valores que só existem em execução (final não é const) e não muda a pintura em si.", "const canonicalises the object and lets the rebuild be skipped. It doesn't work for values that only exist at runtime (final isn't const) and doesn't change painting itself."),
     [L("final quer dizer \"não muda depois\"; const quer dizer \"conhecido na compilação\".", "final means \"won't change later\"; const means \"known at compile time\"."), L("const age no build, não na pintura.", "const acts on build, not on painting.")])],
  escolha(L("No posto de saúde, a tela de triagem troca Padding(child: TextField()) por Center(child: TextField()) quando gira o tablet. O que acontece com o que a enfermeira já tinha digitado (sem controller próprio)?", "At the health post, the triage screen swaps Padding(child: TextField()) for Center(child: TextField()) when the tablet rotates. What happens to what the nurse had already typed (with no controller of its own)?"),
     [(L("Continua, porque o TextField é do mesmo tipo e o Flutter acha o Element dele mais abaixo", "It stays, because the TextField is the same type and Flutter finds its Element further down"), False, L("O Flutter compara lugar por lugar: o primeiro lugar mudou de tipo, e tudo abaixo dele é recriado.", "Flutter compares place by place: the first place changed type, and everything below it is recreated.")),
      (L("Some: o pai mudou de tipo naquele lugar, e a subárvore, com o State, é recriada", "It's lost: the parent changed type there, so the subtree and its State are recreated"), True, L("Isso: tipo diferente no mesmo lugar descarta o Element e tudo abaixo.", "Right: a different type in the same place discards the Element and everything below.")),
      (L("Some só no Android, porque no iOS o teclado guarda o texto digitado por conta própria", "It disappears only on Android, because on iOS the keyboard keeps the typed text by itself"), False, L("A regra de reconciliação é do Flutter e vale igual nas duas plataformas.", "The reconciliation rule is Flutter's and is the same on both platforms."))],
     L("O Element só é reaproveitado se **o mesmo lugar** tiver o mesmo tipo e key. Trocar Padding por Center muda o tipo ali, e o TextField de baixo nasce de novo, vazio. Mantenha a estrutura estável (troque só o padding) ou guarde o texto num TextEditingController que mora acima.", "An Element is only reused if **the same place** has the same type and key. Swapping Padding for Center changes the type there, and the TextField below is born again, empty. Keep the structure stable (change only the padding) or keep the text in a TextEditingController that lives above."),
     [L("A comparação é feita de cima para baixo, lugar por lugar.", "The comparison goes top to bottom, place by place."), L("O que muda no primeiro lugar: tipo ou só configuração?", "What changes in the first place: the type or only the configuration?")]),
  L("Widget é **receita imutável**; o **Element** guarda o lugar e o State; o **RenderObject** mede e pinta. O BuildContext é a posição, e **const** pula o que nunca muda.", "A widget is an **immutable recipe**; the **Element** keeps the place and the State; the **RenderObject** measures and paints. BuildContext is the position, and **const** skips what never changes."),
  [escolha(L("O que é o BuildContext que o build recebe?", "What is the BuildContext that build receives?"),
     [(L("O Element daquele widget, ou seja, o lugar exato dele na árvore", "That widget's Element, that is, its exact place in the tree"), True, L("Isso: por isso as buscas .of(context) partem dali para cima.", "Right: that's why .of(context) lookups start from there and go up.")),
      (L("Um objeto global com o tema e as rotas do aplicativo inteiro", "A global object with the theme and routes of the whole app"), False, L("Não é global: cada widget montado tem o seu.", "It isn't global: every mounted widget has its own.")),
      (L("A tela atual da pilha de navegação, a mesma para todos os widgets", "The current screen on the navigation stack, the same for all widgets"), False, L("Widgets da mesma tela têm contexts diferentes.", "Widgets on the same screen have different contexts."))],
     L("BuildContext = Element = posição na árvore.", "BuildContext = Element = position in the tree."),
     [L("Dois widgets na mesma tela têm o mesmo context?", "Do two widgets on the same screen have the same context?"), L("Pense em \"onde estou\".", "Think \"where am I\".")])],
  resumo=L("O Pipo acha que o cartão inteiro é refeito a cada preço novo, e o tema laranja não aparece.", "Pipo thinks the whole card is redone with every new price, and the orange theme doesn't show up.")))

RELOGIO = r"""class _PainelState extends State<Painel> {
  DateTime _agora = DateTime.now();
  late final Timer _timer;

  @override
  void initState() {
    super.initState();
    _timer = Timer.periodic(const Duration(seconds: 1), (_) {
      setState(() => _agora = DateTime.now());
    });
  }

  @override
  void dispose() {
    _timer.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Column(children: [
      Text(DateFormat.Hms().format(_agora)),
      Expanded(child: _lista(widget.pedidos)),
    ]);
  }
}"""

TAREFAS = r"""// Pedidos da padaria; cada linha guarda se já foi embalado.
ListView(
  children: [
    for (final p in pedidos)
      LinhaPedido(pedido: p), // StatefulWidget com bool _embalado
  ],
)"""

VISITAS = r"""class TelaInicio extends StatelessWidget {
  const TelaInicio({super.key, required this.api});
  final Api api;

  @override
  Widget build(BuildContext context) {
    api.registrarVisita();
    return const Cardapio();
  }
}"""

M.append(missao("m04b", 4, L("Por que a tela é redesenhada", "Why the screen gets redrawn"), "pipo",
  L("O painel da padaria do Pipo mostra um relógio no topo e os pedidos do dia embaixo. Três reclamações chegaram juntas: o celular velho da Dona Lurdes engasga a cada segundo, o contador de visitas marcou 37 visitas de uma pessoa só, e, quando um pedido é apagado, o \"embalado\" pula para o pedido de baixo. Os três defeitos têm a mesma raiz: não saber quando e quanto o Flutter reconstrói.",
    "Pipo's bakery dashboard shows a clock at the top and the day's orders below. Three complaints arrived together: Dona Lurdes's old phone stutters every second, the visit counter logged 37 visits from a single person, and, when an order is deleted, \"packed\" jumps to the order below. All three bugs share a root: not knowing when and how much Flutter rebuilds."),
  L("O build pode rodar **a qualquer momento**: o teclado abriu, o aparelho girou, o tema mudou, um ancestral chamou setState. Por isso o build tem que ser **puro e barato**: só transformar dados em widgets, sem requisição, sem gravação, sem criar Future. O setState reconstrói o State inteiro que o chamou; se o relógio e a lista moram no mesmo State, a lista é refeita a cada segundo. A saída é **quebrar em widgets menores**, cada um com o próprio estado (um método helper não isola nada, porque roda no mesmo build). Por fim, quando itens com estado mudam de posição, o Flutter casa os Elements por tipo e ordem; uma **Key** estável (ValueKey(pedido.id)) faz o casamento ser pela identidade.",
    "Build can run **at any moment**: the keyboard opened, the phone rotated, the theme changed, an ancestor called setState. So build must be **pure and cheap**: only turn data into widgets, no requests, no writes, no creating Futures. setState rebuilds the whole State that called it; if the clock and the list live in the same State, the list is redone every second. The way out is **splitting into smaller widgets**, each with its own state (a helper method isolates nothing, because it runs in the same build). Finally, when stateful items change position, Flutter matches Elements by type and order; a stable **Key** (ValueKey(order.id)) makes the match by identity."),
  [termo(L("Build puro", "Pure build"), L("Um build que só lê dados e devolve widgets, sem efeito colateral.", "A build that only reads data and returns widgets, with no side effects.")),
   termo(L("Key", "Key"), L("Identidade de um widget entre irmãos; decide qual Element (e State) fica com qual item.", "A widget's identity among siblings; decides which Element (and State) goes with which item.")),
   termo(L("Construção preguiçosa", "Lazy building"), L("Criar os itens da lista só quando eles vão aparecer na tela.", "Creating list items only when they're about to appear on screen."))],
  [escolha(L("Uma pessoa abriu o app uma vez e o painel registrou 37 visitas. O que explica isso?", "One person opened the app once and the dashboard logged 37 visits. What explains that?"),
     [(L("O build roda sempre que a tela é redesenhada, e cada build registra uma visita", "Build runs whenever Flutter needs to redraw, and every build logs a visit"), True, L("Isso: teclado, rotação e ancestrais disparam builds; efeito colateral no build se repete.", "Right: keyboard, rotation and ancestors trigger builds; a side effect in build repeats.")),
      (L("StatelessWidget não guarda nada, então a api é recriada e reenviada a cada toque", "StatelessWidget keeps nothing, so the api is recreated and resent on every tap"), False, L("A api vem pronta do pai; o problema é chamar o método dentro do build.", "The api comes ready from the parent; the problem is calling the method inside build.")),
      (L("O servidor duplica requisições quando a conexão 3G da vila oscila durante o envio", "The server duplicates requests when the village's 3G connection wobbles during sending"), False, L("Rede instável pode repetir um envio, mas não 37 vezes; o app é que chama 37 vezes.", "A flaky network can repeat a send, but not 37 times; the app itself calls 37 times."))],
     L("Nunca faça efeito colateral no build. Registrar a visita vai para o initState de um StatefulWidget (roda uma vez) ou para quem abre a tela.", "Never put side effects in build. Logging the visit belongs in a StatefulWidget's initState (runs once) or in whatever opens the screen."),
     [L("Quantas vezes você acha que o build roda?", "How many times do you think build runs?"), L("O que dispara um build além de abrir a tela?", "What triggers a build besides opening the screen?")],
     contexto=codigo(VISITAS, L("tela_inicio.dart", "tela_inicio.dart"))),
   linha(L("Qual linha faz a lista inteira de pedidos ser reconstruída a cada segundo?", "Which line makes the whole order list rebuild every second?"),
     RELOGIO, 9,
     L("O setState do Timer marca o **_PainelState inteiro** como sujo, e o build dele refaz o relógio e também _lista(widget.pedidos). O relógio muda; a lista não precisava.", "The Timer's setState marks the **whole _PainelState** dirty, and its build redoes the clock and also _lista(widget.pedidos). The clock changes; the list didn't need to."),
     [L("Quem marca o State como sujo?", "Who marks the State dirty?"), L("Procure o que roda a cada segundo.", "Look for what runs every second.")],
     porques={23: L("Essa linha só é cara porque o setState de cima refaz o build inteiro a cada segundo.", "That line is only costly because the setState above redoes the whole build every second."),
              22: L("O Text do relógio precisa mudar mesmo; o problema é o que vem junto.", "The clock Text really must change; the problem is what comes along with it.")}),
   escolha(L("Qual é a correção certa para o painel não engasgar?", "What's the right fix so the dashboard doesn't stutter?"),
     [(L("Extrair o relógio para um StatefulWidget próprio, com o Timer e o setState dentro", "Extract the clock into its own StatefulWidget, with the Timer and setState inside it"), True, L("Isso: o setState passa a reconstruir só o relógio.", "Right: setState now only rebuilds the clock.")),
      (L("Mover o relógio para um método _relogio() no mesmo State, separado do build principal", "Move the clock into a _relogio() method in the same State, apart from the main build"), False, L("Um método roda dentro do mesmo build: o setState ainda refaz tudo.", "A method runs inside the same build: setState still redoes everything.")),
      (L("Envolver a lista num RepaintBoundary para que ela nunca precise ser reconstruída", "Wrap the list in a RepaintBoundary so it never needs to be rebuilt"), False, L("RepaintBoundary separa pintura, não build: a lista continua sendo reconstruída.", "RepaintBoundary separates painting, not building: the list is still rebuilt."))],
     L("O setState reconstrói o State que o chamou. **Estado que muda muito vai para um widget pequeno**, e o resto da tela nem fica sabendo.", "setState rebuilds the State that called it. **Fast-changing state goes into a small widget**, and the rest of the screen never even hears about it."),
     [L("O que um método tem de diferente de um widget, para o Flutter?", "To Flutter, how is a method different from a widget?"), L("Só um widget tem Element e State próprios.", "Only a widget has its own Element and State.")]),
   escolha(L("Dona Lurdes apagou o primeiro pedido (já embalado). Agora o segundo pedido, que ninguém embalou, aparece como embalado. Qual mudança corrige?", "Dona Lurdes deleted the first order (already packed). Now the second order, which nobody packed, shows as packed. Which change fixes it?"),
     [(L("LinhaPedido(key: ValueKey(index), pedido: p), usando a posição de cada item na lista", "LinhaPedido(key: ValueKey(index), pedido: p), using each item's position in the list"), False, L("O índice muda quando um item sai: o problema continua igual.", "The index shifts when an item leaves: the problem stays the same.")),
      (L("LinhaPedido(key: UniqueKey(), pedido: p), para cada linha ter uma identidade diferente", "LinhaPedido(key: UniqueKey(), pedido: p), so every line has a different identity"), False, L("UniqueKey é nova a cada build: todo build joga fora o estado de todas as linhas.", "UniqueKey is new on every build: every build throws away every line's state.")),
      (L("LinhaPedido(key: ValueKey(p.id), pedido: p), usando o id que o pedido tem no banco", "LinhaPedido(key: ValueKey(p.id), pedido: p), using the order's database id"), True, L("Isso: o estado segue o pedido, não a posição.", "Right: the state follows the order, not the position."))],
     L("Sem key, o Flutter casa os Elements **pela ordem**: o State da primeira linha fica com quem virou o primeiro. Uma **ValueKey estável** faz o State seguir o item.", "Without a key, Flutter matches Elements **by order**: the first line's State goes to whoever became first. A **stable ValueKey** makes the State follow the item."),
     [L("Sem key, como o Flutter sabe qual State é de qual linha?", "Without a key, how does Flutter know which State belongs to which line?"), L("A key precisa ser igual para o mesmo pedido em todo build.", "The key must be the same for the same order on every build.")],
     contexto=codigo(TAREFAS, L("lista_pedidos.dart", "lista_pedidos.dart"))),
   lab(L("O cardápio completo da cooperativa tem 5.000 itens e trava o celular da Dona Lurdes. Faça a lista não estourar e construir só o necessário.", "The cooperative's full menu has 5,000 items and freezes Dona Lurdes's phone. Make the list not overflow and build only what's needed."),
     "rolagem", ["estrutura"], {"estrutura": "Column", "itens": 5000}, ["sem_estouro", "constroi_pouco"], {"estrutura": "ListViewBuilder"},
     L("Column não rola. SingleChildScrollView e ListView(children: ...) rolam, mas constroem os 5.000 itens de uma vez. **ListView.builder** chama o itemBuilder só para os itens visíveis e uma margem: os outros nascem quando a pessoa rola.", "Column doesn't scroll. SingleChildScrollView and ListView(children: ...) scroll, but build all 5,000 items at once. **ListView.builder** calls itemBuilder only for the visible items plus a margin: the rest are built as people scroll."),
     [L("Olhe quantos ProdutoTile cada estrutura constrói no primeiro quadro.", "Look at how many ProdutoTile each structure builds in the first frame."), L("Procure a estrutura que recebe uma função, e não uma lista pronta.", "Look for the structure that takes a function, not a ready-made list.")]),
   multipla(L("O que NÃO deve acontecer dentro de um build?", "What must NOT happen inside a build?"),
     [(L("Chamar api.buscarPedidos() para criar o Future do FutureBuilder", "Calling api.buscarPedidos() to create the FutureBuilder's Future"), True),
      (L("Ler Theme.of(context) para pegar a cor do texto", "Reading Theme.of(context) to get the text colour"), False),
      (L("Gravar a última tela vista no shared_preferences", "Saving the last viewed screen to shared_preferences"), True),
      (L("Montar uma lista de widgets a partir de widget.pedidos", "Building a list of widgets from widget.pedidos"), False),
      (L("Criar um AnimationController novo para o botão pulsar", "Creating a new AnimationController for the button to pulse"), True)],
     L("Build transforma dados em widgets e lê o que está acima (tema, MediaQuery). Futures, gravações e controllers nascem no **initState** e morrem no dispose; senão, cada build cria outro.", "Build turns data into widgets and reads what's above (theme, MediaQuery). Futures, writes and controllers are born in **initState** and die in dispose; otherwise every build creates another one."),
     [L("O que acontece se aquilo rodar 30 vezes seguidas?", "What happens if that runs 30 times in a row?"), L("Ler é inofensivo; criar e gravar não.", "Reading is harmless; creating and writing aren't.")])],
  escolha(L("O painel da sala de espera do posto usa ReorderableListView, que exige uma key por item. A lista vem da API a cada 30 s, como objetos novos, e há duas pacientes chamadas Maria Silva. Qual key usar?", "The health post waiting-room panel uses ReorderableListView, which requires a key per item. The list comes from the API every 30 s, as new objects, and there are two patients called Maria Silva. Which key should you use?"),
     [(L("ValueKey(paciente.nome), porque é o que aparece na tela e a enfermeira reconhece", "ValueKey(paciente.nome), because it's what shows on screen and the nurse recognises it"), False, L("Duas Marias Silva dão keys repetidas: erro de key duplicada e estados trocados.", "Two Maria Silvas give repeated keys: a duplicate key error and swapped states.")),
      (L("ObjectKey(paciente), porque cada paciente na lista é um objeto diferente dos outros", "ObjectKey(paciente), because every patient in the list is a different object from the others"), False, L("A cada 30 s chegam objetos novos: a identidade muda e todo estado se perde.", "Every 30 s new objects arrive: the identity changes and all state is lost.")),
      (L("ValueKey(paciente.id), o identificador do cadastro, que é único e nunca muda entre recargas", "ValueKey(paciente.id), the registry identifier, which is unique and never changes between reloads"), True, L("Isso: única entre irmãs e estável entre builds e recargas.", "Right: unique among siblings and stable across builds and reloads."))],
     L("Uma boa key é **única entre irmãos e estável no tempo**. Nome se repete; objeto recriado muda de identidade; o id do domínio resolve as duas coisas.", "A good key is **unique among siblings and stable over time**. Names repeat; a recreated object changes identity; the domain id solves both."),
     [L("A key precisa sobreviver à recarga da API.", "The key must survive the API reload."), L("E também não pode se repetir.", "And it also can't repeat.")]),
  L("Build é **puro e barato** e pode rodar a qualquer hora. Estado que muda muito vai para um **widget pequeno**; itens com estado em lista mudam de lugar com **ValueKey(id)**; lista grande é **ListView.builder**.", "Build is **pure and cheap** and can run at any time. Fast-changing state goes into a **small widget**; stateful items in a list move around with **ValueKey(id)**; a big list is **ListView.builder**."),
  [escolha(L("Por que extrair um widget isola o rebuild e um método helper não?", "Why does extracting a widget isolate the rebuild while a helper method doesn't?"),
     [(L("Porque o widget tem Element próprio; o método roda dentro do build de quem chama", "Because the widget has its own Element; the method runs in its caller's build"), True, L("Isso.", "Right.")),
      (L("Porque o compilador transforma métodos helper em código mais lento que classes de widget", "Because the compiler turns helper methods into slower code than widget classes"), False, L("A velocidade da chamada é igual; muda o que é reconstruído.", "The call speed is the same; what changes is what gets rebuilt.")),
      (L("Porque o método helper não pode receber o BuildContext como parâmetro de entrada", "Because a helper method can't take the BuildContext as an input parameter"), False, L("Pode receber; o ponto é que não tem Element próprio.", "It can; the point is it has no Element of its own."))],
     L("Widget = Element próprio = rebuild próprio.", "Widget = own Element = own rebuild."),
     [L("Quem tem lugar na árvore?", "What has a place in the tree?"), L("setState age sobre um State.", "setState acts on a State.")])],
  resumo=L("O painel do Pipo engasga a cada segundo, conta visitas demais e troca o \"embalado\" de pedido.", "Pipo's dashboard stutters every second, counts too many visits and moves \"packed\" to the wrong order.")))

# ======================= Mundo 5 · State =======================
ADD = r"""class _CarrinhoState extends State<Carrinho> {
  final List<Produto> _itens = [];

  void _adicionar(Produto p) {
    _itens.add(p);
    setState(() {});
  }
  // ...
}"""

IRMAOS = r"""// Na tela do produto:
AppBar(actions: [IconeCarrinho()]) // mostra um contador próprio
// ...
BotaoAdicionar(produto: p)          // StatefulWidget com int _qtd próprio"""

CALLBACK = r"""class BotaoAdicionar extends StatelessWidget {
  const BotaoAdicionar({
    super.key,
    required this.produto,
    required this.onAdicionar,
  });
  final Produto produto;
  final ValueChanged<Produto> onAdicionar;

  @override
  Widget build(BuildContext context) {
    return FilledButton(
      onPressed: onAdicionar(produto),
      child: const Text('Adicionar'),
    );
  }
}"""

M.append(missao("m05a", 5, L("O contador do carrinho", "The cart counter"), "lurdes",
  L("Dona Lurdes toca três vezes em \"Adicionar sonho\" e o carrinho continua dizendo zero. \"Se o botão não obedece, eu volto para o caderninho\", ela avisa. O Pipo jura que o número está aumentando \"lá dentro\". Os dois têm razão, e é aí que mora o problema.",
    "Dona Lurdes taps \"Add doughnut\" three times and the cart still says zero. \"If the button won't obey, I'm going back to my notebook\", she warns. Pipo swears the number is going up \"in there\". They're both right, and that's exactly where the problem lies."),
  L("**Estado** é qualquer dado que pode mudar enquanto a tela está aberta e que muda o que se vê. Num StatefulWidget, o estado mora no objeto **State**, que sobrevive aos builds. Mudar um campo não redesenha nada: é o **setState** que marca o State como sujo e agenda um build no próximo quadro. Estado **efêmero** (a aba aberta, um campo sendo digitado) fica no próprio widget; estado **de app** (carrinho, usuário logado) é usado por várias telas e precisa morar mais acima. Quando dois widgets irmãos precisam do mesmo dado, **eleve o estado** ao ancestral comum: o valor desce como parâmetro e os eventos sobem como **callbacks**.",
    "**State** is any data that can change while the screen is open and that changes what you see. In a StatefulWidget, state lives in the **State** object, which survives builds. Changing a field redraws nothing: it's **setState** that marks the State dirty and schedules a build for the next frame. **Ephemeral** state (the open tab, a field being typed) stays in the widget itself; **app** state (cart, logged-in user) is used by several screens and needs to live higher up. When two sibling widgets need the same data, **lift the state** to their common ancestor: the value goes down as a parameter and events go up as **callbacks**."),
  [termo(L("setState", "setState"), L("Avisa o Flutter que o State mudou e precisa de um build novo.", "Tells Flutter the State changed and needs a new build.")),
   termo(L("Elevar o estado", "Lifting state up"), L("Mover o dado para o ancestral comum dos widgets que o usam.", "Moving the data to the common ancestor of the widgets that use it.")),
   termo(L("Callback", "Callback"), L("Uma função passada para o filho, que ele chama para avisar o pai de um evento.", "A function passed to the child, which it calls to tell the parent about an event."))],
  [lab(L("Faça o contador mostrar 3 depois de três toques.", "Make the counter show 3 after three taps."),
     "estado", ["onde", "atualiza"], {"onde": "build", "atualiza": "nao"}, ["compila", "mostra_3"], {"onde": "state", "atualiza": "setState"},
     L("A variável dentro do build renasce a cada build; o campo de um StatelessWidget é final; e um campo do State sem setState muda por dentro mas não redesenha. Só **campo do State + setState** mostra 3.", "A variable inside build is reborn on every build; a StatelessWidget's field is final; and a State field without setState changes inside but doesn't redraw. Only **State field + setState** shows 3."),
     [L("Primeiro: onde o número sobrevive de um build para o outro?", "First: where does the number survive from one build to the next?"), L("Depois: quem avisa o Flutter que precisa redesenhar?", "Then: who tells Flutter it needs to redraw?")]),
   escolha(L("O Pipo mudou a lista fora do setState e chamou setState vazio logo depois. O carrinho atualiza?", "Pipo changed the list outside setState and called an empty setState right after. Does the cart update?"),
     [(L("Não: a mudança tem que acontecer dentro da função passada ao setState, senão é ignorada", "No: the change has to happen inside the function passed to setState, otherwise it's ignored"), False, L("setState não olha o que a função faz; só marca o State como sujo.", "setState doesn't look at what the function does; it only marks the State dirty.")),
      (L("Sim: setState só marca o State como sujo, e o build novo lê a lista já com o item", "Yes: setState only marks it dirty, and the new build reads the list with the item"), True, L("Isso: funciona. Pôr a mudança dentro do setState é convenção para deixar claro o que mudou.", "Right: it works. Putting the change inside setState is a convention to make clear what changed.")),
      (L("Só em modo debug; no modo release o setState vazio é removido pelo compilador", "Only in debug mode; in release mode the empty setState is removed by the compiler"), False, L("O compilador não remove setState; o comportamento é o mesmo nos dois modos.", "The compiler doesn't remove setState; behaviour is the same in both modes."))],
     L("O setState **só agenda** um build. Funciona, mas o costume é mudar dentro dele: quem lê o código vê o que disparou o redesenho, e o lint não reclama.", "setState **only schedules** a build. It works, but the custom is to change inside it: whoever reads the code sees what triggered the redraw."),
     [L("O que o setState faz com a função que recebe?", "What does setState do with the function it receives?"), L("Ele chama a função e depois marca o State como sujo.", "It calls the function and then marks the State dirty.")],
     contexto=codigo(ADD, L("carrinho.dart", "carrinho.dart"))),
   classificar(L("Cada dado é estado efêmero (fica no widget) ou de app (mora mais acima)?", "Is each piece of data ephemeral state (stays in the widget) or app state (lives higher up)?"),
     [("ef", L("Efêmero", "Ephemeral")), ("app", L("De app", "App"))],
     [(L("Qual aba do cardápio está aberta: pães ou doces", "Which menu tab is open: bread or cakes"), "ef"),
      (L("Os itens do carrinho, vistos na lista, no detalhe e no pagamento", "The cart items, seen in the list, the detail and the checkout"), "app"),
      (L("Se o card de um produto está expandido para mostrar ingredientes", "Whether a product card is expanded to show ingredients"), "ef"),
      (L("Quem está logado e o endereço de entrega dessa pessoa", "Who is logged in and their delivery address"), "app"),
      (L("O progresso da animação do botão de favorito", "The progress of the favourite button's animation"), "ef"),
      (L("A lista de favoritos que precisa voltar quando o app reabre", "The favourites list that must come back when the app reopens"), "app")],
     L("Pergunte: **quem mais precisa disso?** Se só aquele widget, é efêmero. Se outras telas leem ou o dado tem que sobreviver, é de app.", "Ask: **who else needs this?** If only that widget, it's ephemeral. If other screens read it or the data must survive, it's app state."),
     [L("Quantas telas usam o dado?", "How many screens use the data?"), L("Se o widget sumir, alguém sente falta do dado?", "If the widget disappears, does anyone miss the data?")]),
   escolha(L("O botão Adicionar conta certo, mas o ícone do carrinho na AppBar continua em 0. O que corrige?", "The Add button counts correctly, but the cart icon in the AppBar stays at 0. What fixes it?"),
     [(L("Dar uma GlobalKey ao IconeCarrinho para o botão mudar o número dele direto, sem passar pelo pai", "Give IconeCarrinho a GlobalKey so the button changes its number directly, bypassing the parent"), False, L("Funciona por acaso, mas acopla irmãos e esconde de onde vem o dado.", "It works by accident, but couples siblings and hides where the data comes from.")),
      (L("Guardar a quantidade no ancestral comum: valor para o ícone, callback para o botão", "Keep the quantity in the common ancestor: value to the icon, callback to the button"), True, L("Isso: um só dono do dado, valor desce, evento sobe.", "Right: a single owner of the data, value goes down, event goes up.")),
      (L("Chamar setState nos dois widgets ao mesmo tempo, para que os dois reconstruam juntos e iguais", "Call setState in both widgets at once, so the two of them rebuild together and match"), False, L("Cada um continua com o seu número: reconstruir não junta os dados.", "Each keeps its own number: rebuilding doesn't merge the data."))],
     L("Dois donos para o mesmo dado sempre divergem. **Eleve o estado** ao ancestral comum: ele guarda o número, passa para o ícone e recebe o aviso do botão por callback.", "Two owners of the same data always drift apart. **Lift the state** to the common ancestor: it keeps the number, passes it to the icon and receives the button's notice via callback."),
     [L("Quantos lugares guardam a quantidade hoje?", "How many places store the quantity today?"), L("Quem está acima dos dois?", "Who is above both of them?")],
     contexto=codigo(IRMAOS, L("produto.dart", "produto.dart"))),
   linha(L("Este botão adiciona o produto sozinho, sem ninguém tocar, e o console mostra \"setState() or markNeedsBuild() called during build\". Qual linha causa isso?", "This button adds the product on its own, with nobody tapping, and the console shows \"setState() or markNeedsBuild() called during build\". Which line causes it?"),
     CALLBACK, 13,
     L("onAdicionar(produto) **chama** a função durante o build e passa o resultado (void) para onPressed. O certo é passar uma função: onPressed: () => onAdicionar(produto).", "onAdicionar(produto) **calls** the function during build and passes the result (void) to onPressed. The right thing is to pass a function: onPressed: () => onAdicionar(produto)."),
     [L("onPressed espera uma função ou o resultado dela?", "Does onPressed expect a function or its result?"), L("Procure parênteses que executam algo cedo demais.", "Look for parentheses that run something too early.")],
     porques={8: L("O tipo ValueChanged<Produto> está certo: é uma função que recebe um Produto.", "The ValueChanged<Produto> type is right: it's a function taking a Produto."),
              12: L("FilledButton está certo; o problema é o que entra em onPressed.", "FilledButton is fine; the problem is what goes into onPressed.")}),
   numero(L("Num único toque, o código chama setState três vezes seguidas (quantidade, total e frete). Quantos builds desse State acontecem no próximo quadro?", "In a single tap, the code calls setState three times in a row (quantity, total and delivery). How many builds of that State happen on the next frame?"),
     1, L("setState só marca o State como sujo; marcar três vezes continua sendo um State sujo. O Flutter faz **um** build no próximo quadro.", "setState only marks the State dirty; marking it three times is still one dirty State. Flutter does **one** build on the next frame."),
     [L("setState reconstrói na hora ou agenda?", "Does setState rebuild right away or schedule?"), L("Sujo é sujo: não acumula.", "Dirty is dirty: it doesn't add up.")],
     tolerancia=0, rotulo=L("Builds", "Builds"), dica_erro=L("setState não executa o build na hora: ele só marca para o próximo quadro.", "setState doesn't run build immediately: it only marks it for the next frame."))],
  escolha(L("Na farmácia, cada remédio da receita tem um seletor de quantidade e o rodapé mostra o total a pagar. Onde mora a quantidade de cada remédio?", "At the pharmacy, every medicine on the prescription has a quantity stepper and the footer shows the total to pay. Where does each medicine's quantity live?"),
     [(L("No State de cada seletor, e o rodapé soma lendo os seletores com GlobalKey", "In each stepper's State, and the footer adds them up reading the steppers through GlobalKey"), False, L("O rodapé ficaria dependente dos detalhes internos de cada seletor.", "The footer would depend on each stepper's internals.")),
      (L("Na tela da receita, que passa a quantidade a cada seletor e soma o total", "In the prescription screen, which passes the quantity to each stepper and adds the total"), True, L("Isso: um dono só; seletores viram widgets sem estado, com valor e callback.", "Right: a single owner; steppers become stateless widgets, with value and callback.")),
      (L("Numa variável global, para o rodapé e os seletores lerem o mesmo número", "In a global variable, so the footer and the steppers read the same number"), False, L("Global não avisa ninguém quando muda: nada redesenha.", "A global tells nobody when it changes: nothing redraws."))],
     L("O total depende de **todas** as quantidades, então elas sobem para quem calcula o total. Os seletores ficam \"burros\": mostram o valor e avisam o toque.", "The total depends on **all** quantities, so they move up to whoever computes the total. The steppers become \"dumb\": they show the value and report the tap."),
     [L("Quem precisa de todas as quantidades ao mesmo tempo?", "Who needs every quantity at once?"), L("Valor desce, evento sobe.", "Value down, event up.")]),
  L("Estado mora no **State** e só aparece com **setState**. Se dois widgets usam o mesmo dado, **eleve-o** ao ancestral comum: valor desce, callback sobe.", "State lives in the **State** and only shows with **setState**. If two widgets use the same data, **lift it** to the common ancestor: value goes down, callback goes up."),
  [escolha(L("O que o setState faz?", "What does setState do?"),
     [(L("Marca o State como sujo e agenda um build novo no próximo quadro", "Marks the State dirty and schedules a build for the next frame"), True, L("Isso.", "Right.")),
      (L("Salva o estado no aparelho para ele voltar quando o app reabrir", "Saves the state on the device so it comes back when the app reopens"), False, L("Isso é persistência, assunto do mundo Storage.", "That's persistence, the Storage world's topic.")),
      (L("Reconstrói o aplicativo inteiro, a partir do MaterialApp, na hora", "Rebuilds the entire app, from MaterialApp down, immediately"), False, L("Só o State que chamou, e só no próximo quadro.", "Only the State that called it, and only on the next frame."))],
     L("setState = sujo + build agendado.", "setState = dirty + build scheduled."), [L("Ele é imediato?", "Is it immediate?"), L("Quem é reconstruído?", "Who gets rebuilt?")])],
  resumo=L("O carrinho da Dona Lurdes fica em zero depois de três toques, e o ícone da AppBar não acompanha o botão.", "Dona Lurdes's cart stays at zero after three taps, and the AppBar icon doesn't follow the button.")))

SALVAR = r"""class TelaPedido extends StatelessWidget {
  const TelaPedido({super.key, required this.api, required this.pedido});
  final Api api;
  final Pedido pedido;

  @override
  Widget build(BuildContext context) {
    return FilledButton(
      onPressed: () async {
        await api.salvar(pedido);
        Navigator.of(context).pop();
      },
      child: const Text('Confirmar'),
    );
  }
}"""

UPDATE = r"""class _AcompanharState extends State<Acompanhar> {
  late StreamSubscription<Status> _sub;
  Status? _status;

  @override
  void initState() {
    super.initState();
    _sub = api.status(widget.pedidoId).listen((s) {
      setState(() => _status = s);
    });
  }

  @override
  void dispose() {
    _sub.cancel();
    super.dispose();
  }
  // build mostra _status
}"""

NOTIFIER = r"""final total = ValueNotifier<int>(0);

// Na tela:
Column(children: [
  const CabecalhoPadaria(),
  ListenableBuilder(
    listenable: total,
    builder: (context, _) => Text(formatarPreco(total.value)),
  ),
  const ListaProdutos(),
])

// Ao adicionar um item:
total.value += 450;"""

M.append(missao("m05b", 5, L("Quando a tela sai antes da resposta", "When the screen leaves before the answer"), "koala",
  L("A tela \"Acompanhar pedido\" do Pipo funciona no Wi-Fi da padaria. No 3G da vila, os relatórios de falha enchem de \"setState() called after dispose()\", a bateria da Dona Lurdes acaba ao meio-dia e, quando ela troca de um pedido para outro, a tela continua mostrando o primeiro. A Koala desenha numa folha a vida de um State, do nascimento ao descarte, e marca onde cada defeito acontece.",
    "Pipo's \"Track order\" screen works on the bakery's Wi-Fi. On the village's 3G, crash reports fill up with \"setState() called after dispose()\", Dona Lurdes's battery dies by noon and, when she switches from one order to another, the screen keeps showing the first one. Koala draws a State's life on a sheet, from birth to disposal, and marks where each bug happens."),
  L("Um State nasce com **initState** (uma vez: assine streams, crie controllers e Timers), recebe **didChangeDependencies** quando algo herdado (tema, MediaQuery) muda, roda **build** muitas vezes, recebe **didUpdateWidget(oldWidget)** quando o pai o reconstrói com configuração nova, e morre no **dispose**, onde tudo o que foi aberto tem que ser fechado. Entre um **await** e a linha seguinte, a pessoa pode ter saído: confira **mounted** (no State) ou **context.mounted** (num callback de StatelessWidget) antes de usar o State ou o context. Para estado compartilhado simples, **ValueNotifier** e **ChangeNotifier** com **ListenableBuilder** reconstroem só o trecho que escuta. Pacotes como provider, Riverpod e Bloc resolvem injeção, testes e muitas fontes assíncronas; vale adotar quando o problema aparece, não por moda.",
    "A State is born with **initState** (once: subscribe to streams, create controllers and Timers), gets **didChangeDependencies** when something inherited (theme, MediaQuery) changes, runs **build** many times, gets **didUpdateWidget(oldWidget)** when the parent rebuilds it with new configuration, and dies in **dispose**, where everything that was opened must be closed. Between an **await** and the next line, the person may have left: check **mounted** (in the State) or **context.mounted** (in a StatelessWidget callback) before using the State or the context. For simple shared state, **ValueNotifier** and **ChangeNotifier** with **ListenableBuilder** rebuild only the part that listens. Packages such as provider, Riverpod and Bloc deal with injection, testing and many async sources; adopt them when the problem shows up, not because they're fashionable."),
  [termo(L("Async gap", "Async gap"), L("O intervalo de um await, em que a tela pode ter sido fechada.", "The interval of an await, during which the screen may have been closed.")),
   termo(L("mounted", "mounted"), L("Verdadeiro enquanto o State está na árvore; falso depois do dispose.", "True while the State is in the tree; false after dispose.")),
   termo(L("ListenableBuilder", "ListenableBuilder"), L("Reconstrói só o seu builder quando um Listenable (ValueNotifier, ChangeNotifier) avisa.", "Rebuilds only its builder when a Listenable (ValueNotifier, ChangeNotifier) notifies."))],
  [ordenar(L("Ponha em ordem a vida de um State que aparece, é reconfigurado pelo pai e sai da tela.", "Put in order the life of a State that appears, is reconfigured by its parent and leaves the screen."),
     [L("initState: assina o stream do pedido e cria o Timer", "initState: subscribes to the order stream and creates the Timer"),
      L("didChangeDependencies: lê o tema e o MediaQuery herdados", "didChangeDependencies: reads the inherited theme and MediaQuery"),
      L("build: desenha o status atual", "build: draws the current status"),
      L("didUpdateWidget: o pai passou outro pedidoId", "didUpdateWidget: the parent passed another pedidoId"),
      L("dispose: cancela o stream e o Timer", "dispose: cancels the stream and the Timer")],
     L("initState → didChangeDependencies → build (muitas vezes) → didUpdateWidget quando o pai muda a configuração → **dispose** fecha tudo.", "initState → didChangeDependencies → build (many times) → didUpdateWidget when the parent changes the configuration → **dispose** closes everything."),
     [L("O que precisa acontecer antes do primeiro build?", "What must happen before the first build?"), L("O último passo fecha o que o primeiro abriu.", "The last step closes what the first one opened.")]),
   lab(L("A pessoa abre a tela e volta antes de a API responder. Deixe a tela sem erro e sem nada rodando depois de sair.", "The person opens the screen and goes back before the API answers. Leave the screen error-free and with nothing running after leaving."),
     "ciclo", ["guarda", "timer"], {"guarda": "nenhuma", "timer": "esquece"}, ["sem_erro", "sem_vazamento"], {"guarda": "mounted", "timer": "cancela"},
     L("Depois do await, **if (!mounted) return;** impede o setState num State descartado. E tudo o que o initState abriu (Timer, assinatura, controller) é fechado no **dispose()**, senão continua gastando bateria e dados.", "After the await, **if (!mounted) return;** prevents setState on a disposed State. And everything initState opened (Timer, subscription, controller) is closed in **dispose()**, otherwise it keeps burning battery and data."),
     [L("Leia a linha do tempo: o que acontece depois que a tela sai?", "Read the timeline: what happens after the screen leaves?"), L("Um ajuste protege o await; o outro limpa no fim.", "One setting guards the await; the other cleans up at the end.")]),
   linha(L("O analisador avisa use_build_context_synchronously neste código. Qual linha é o problema?", "The analyser warns use_build_context_synchronously on this code. Which line is the problem?"),
     SALVAR, 11,
     L("Depois do await, a tela pode ter fechado e o context não vale mais. Antes de usar o context: **if (!context.mounted) return;**", "After the await, the screen may have closed and the context is no longer valid. Before using the context: **if (!context.mounted) return;**"),
     [L("O que pode acontecer enquanto api.salvar espera a rede?", "What can happen while api.salvar waits on the network?"), L("Procure o uso do context depois do await.", "Look for the use of context after the await.")],
     porques={10: L("O await em si está certo; o risco é o que vem depois dele.", "The await itself is fine; the risk is what comes after it."),
              9: L("Um callback async é permitido; o problema é usar o context depois do await sem conferir.", "An async callback is allowed; the problem is using context after the await without checking.")}),
   escolha(L("A Dona Lurdes troca do pedido 12 para o 15 na mesma tela, e ela continua mostrando o status do 12. O que falta no State?", "Dona Lurdes switches from order 12 to 15 on the same screen, and it keeps showing order 12's status. What's missing from the State?"),
     [(L("Chamar initState de novo dentro do build quando o pedidoId for diferente do anterior", "Call initState again inside build when pedidoId differs from the previous one"), False, L("initState é do framework e roda uma vez; chamar no build quebra o ciclo de vida.", "initState belongs to the framework and runs once; calling it in build breaks the lifecycle.")),
      (L("Em didUpdateWidget, se o pedidoId mudou, cancelar a assinatura e assinar o novo", "In didUpdateWidget, if pedidoId changed, cancel and subscribe to the new one"), True, L("Isso: o State fica, a configuração mudou, e a assinatura precisa acompanhar.", "Right: the State stays, the configuration changed, and the subscription has to follow.")),
      (L("Trocar o StatefulWidget por um StatelessWidget, para ele ser recriado a cada pedido novo", "Swap the StatefulWidget for a StatelessWidget, so it's recreated for every new order"), False, L("Sem State não há onde guardar a assinatura nem o status recebido.", "Without a State there's nowhere to keep the subscription or the received status."))],
     L("Mesmo tipo e mesma key no mesmo lugar: o **State é reaproveitado** e initState não roda de novo. Quem reage à configuração nova é **didUpdateWidget**.", "Same type and same key in the same place: the **State is reused** and initState doesn't run again. What reacts to the new configuration is **didUpdateWidget**."),
     [L("O State foi recriado ou reaproveitado?", "Was the State recreated or reused?"), L("Qual método recebe oldWidget?", "Which method receives oldWidget?")],
     contexto=codigo(UPDATE, L("acompanhar.dart", "acompanhar.dart"))),
   escolha(L("Um item é adicionado e total.value passa a valer 450. O que é reconstruído?", "An item is added and total.value becomes 450. What gets rebuilt?"),
     [(L("A Column inteira, com o cabeçalho e a lista de produtos, porque o total está dentro dela", "The whole Column, with the header and product list, because the total is inside it"), False, L("Ninguém chamou setState na tela; só o ListenableBuilder escuta.", "Nobody called setState on the screen; only the ListenableBuilder listens.")),
      (L("Nada, até alguém chamar setState na tela que contém a Column com o total", "Nothing, until someone calls setState on the screen that holds the Column with the total"), False, L("O ValueNotifier avisa quem escuta; não precisa de setState.", "The ValueNotifier notifies whoever listens; no setState needed.")),
      (L("Só o builder do ListenableBuilder, que refaz o Text do total com o valor novo", "Only the ListenableBuilder's builder, which redoes the total Text with the new value"), True, L("Isso: a mudança fica restrita a quem escuta.", "Right: the change is confined to whoever listens."))],
     L("**ValueNotifier** avisa quando o valor muda, e o **ListenableBuilder** reconstrói só o seu pedaço. Cabeçalho e lista (const) nem ficam sabendo.", "**ValueNotifier** notifies when the value changes, and **ListenableBuilder** rebuilds only its piece. The header and list (const) never even hear about it."),
     [L("Quem está escutando o total?", "Who is listening to the total?"), L("setState não aparece em lugar nenhum.", "setState appears nowhere.")],
     contexto=codigo(NOTIFIER, L("total.dart", "total.dart"))),
   escolha(L("A padaria vai ter carrinho, login, cardápio da API e pedidos em tempo real, com uma pessoa só programando. Qual escolha de gerência de estado você defende?", "The bakery will have a cart, login, a menu from the API and live orders, with a single person coding. Which state management choice do you argue for?"),
     [(L("Bloc em tudo desde o primeiro dia, porque é o padrão das empresas grandes e escala para qualquer tamanho", "Bloc everywhere from day one, because it's what big companies use and it scales to any size"), False, L("Escala, mas cobra muita cerimônia de quem programa sozinho num app desse tamanho.", "It scales, but charges a lot of ceremony to someone coding alone on an app this size.")),
      (L("Começar com ChangeNotifier e ListenableBuilder; adotar Riverpod se testes e async pesarem", "Start with ChangeNotifier and ListenableBuilder; adopt Riverpod if tests and async weigh in"), True, L("Isso: ferramenta do tamanho do problema, com um critério claro para crescer.", "Right: a tool sized to the problem, with a clear criterion for growing.")),
      (L("Um singleton global com os dados, e cada tela chama setState quando acha que algo mudou", "A global singleton with the data, and each screen calls setState when it thinks something changed"), False, L("Nada avisa as telas: cada uma adivinha, e os dados divergem.", "Nothing notifies the screens: each one guesses, and the data drifts."))],
     L("Não há gerência de estado \"certa\" em absoluto. Comece com o que o Flutter já traz e tenha um **critério** para trocar: testes difíceis, muitas fontes assíncronas, injeção espalhada.", "There's no absolutely \"right\" state management. Start with what Flutter already ships and have a **criterion** for switching: hard tests, many async sources, scattered injection."),
     [L("Qual resposta tem um critério para mudar de ideia?", "Which answer has a criterion for changing its mind?"), L("Desconfie de \"sempre\" e de \"cada tela adivinha\".", "Be wary of \"always\" and of \"each screen guesses\".")])],
  escolha(L("A tela do ônibus 110 mostra a posição do ônibus num mapa. Ela abre um StreamSubscription de GPS do servidor, um AnimationController para o ícone e um TextEditingController da busca. O que vai no dispose?", "The bus 110 screen shows the bus position on a map. It opens a StreamSubscription of server GPS, an AnimationController for the icon and a TextEditingController for search. What goes in dispose?"),
     [(L("Só a assinatura do GPS, porque os controllers são liberados sozinhos quando a tela sai", "Only the GPS subscription, because controllers are freed on their own when the screen leaves"), False, L("Controllers seguram listeners e tickers: precisam de dispose() explícito.", "Controllers hold listeners and tickers: they need an explicit dispose().")),
      (L("Cancelar a assinatura e chamar dispose() nos dois controllers, antes do super.dispose()", "Cancel the subscription and call dispose() on both controllers, before super.dispose()"), True, L("Isso: tudo o que o State criou, ele fecha.", "Right: everything the State created, it closes.")),
      (L("Nada, porque o garbage collector do Dart recolhe tudo o que estava ligado ao State", "Nothing, because Dart's garbage collector collects everything attached to the State"), False, L("O stream e o ticker continuam referenciados e vivos; o coletor não os pega.", "The stream and ticker are still referenced and alive; the collector won't take them."))],
     L("Regra do ciclo de vida: **quem cria, fecha**. Assinaturas são canceladas, controllers recebem dispose(), e super.dispose() vem por último.", "Lifecycle rule: **whoever creates it, closes it**. Subscriptions are cancelled, controllers get dispose(), and super.dispose() comes last."),
     [L("Quem criou cada um desses objetos?", "Who created each of those objects?"), L("O coletor só recolhe o que ninguém mais referencia.", "The collector only takes what nothing else references.")]),
  L("**Quem abre no initState fecha no dispose.** Depois de todo await, confira **mounted** ou **context.mounted**; configuração nova chega em **didUpdateWidget**.", "**Whatever opens in initState closes in dispose.** After every await, check **mounted** or **context.mounted**; new configuration arrives in **didUpdateWidget**."),
  [escolha(L("Por que conferir mounted depois de um await?", "Why check mounted after an await?"),
     [(L("Porque durante a espera a tela pode ter saído e o State já ter sido descartado", "Because during the wait the screen may have left and the State already been disposed"), True, L("Isso.", "Right.")),
      (L("Porque o await desliga o setState até o próximo quadro, e mounted o liga de volta", "Because await switches setState off until the next frame, and mounted switches it back on"), False, L("mounted só informa; não liga nem desliga nada.", "mounted only reports; it switches nothing on or off.")),
      (L("Porque sem mounted o Dart não deixa compilar código async dentro de um State", "Because without mounted Dart won't compile async code inside a State"), False, L("Compila; o erro aparece em execução.", "It compiles; the error appears at runtime."))],
     L("O await abre um intervalo em que tudo pode mudar.", "An await opens a gap in which anything can change."), [L("O que a pessoa pode fazer enquanto espera?", "What can the person do while waiting?"), L("Voltar.", "Go back.")])],
  resumo=L("A tela de acompanhar pedido quebra no 3G, gasta bateria e não troca de pedido.", "The track-order screen breaks on 3G, drains the battery and won't switch orders.")))

# ======================= Mundo 6 · Routes =======================
RESULTADO = r"""onTap: () async {
  final pao = await Navigator.push<Pao>(
    context,
    MaterialPageRoute(builder: (_) => DetalhePao(pao: p)),
  );
  if (!context.mounted) return;
  ScaffoldMessenger.of(context).showSnackBar(
    SnackBar(content: Text('${pao!.nome} adicionado')),
  );
},"""

M.append(missao("m06a", 6, L("Da lista ao detalhe e de volta", "From the list to the detail and back"), "pipo",
  L("No app do Pipo, a Dona Lurdes filtra \"integrais\", abre o pão de centeio, toca em Adicionar e... volta para uma lista sem filtro, sem nenhum aviso. Às vezes o app até fecha. \"Toda vez eu filtro de novo, Pipo.\" A navegação está jogando fora a tela de baixo.",
    "In Pipo's app, Dona Lurdes filters \"wholegrain\", opens the rye loaf, taps Add and... comes back to an unfiltered list, with no message at all. Sometimes the app even closes. \"Every time I filter again, Pipo.\" The navigation is throwing away the screen underneath."),
  L("O **Navigator** é uma **pilha** de rotas. **push** põe uma tela por cima e a de baixo continua viva, com o seu State (e o filtro). **pop** tira a de cima e pode devolver um **resultado**: Navigator.pop(context, pao). Quem abriu recebe esse resultado com **await** no push, tipado: Navigator.push<Pao>(...). Se a pessoa voltar pelo gesto ou pelo botão do sistema, o resultado é **null**. **pushReplacement** troca a tela de cima (a de baixo some, use depois do login) e **pushAndRemoveUntil** limpa a pilha até uma condição (use ao concluir um pedido). Dados entram na tela nova pelo **construtor**.",
    "The **Navigator** is a **stack** of routes. **push** puts a screen on top and the one below stays alive, with its State (and the filter). **pop** removes the top one and can return a **result**: Navigator.pop(context, pao). Whoever opened it receives that result with **await** on push, typed: Navigator.push<Pao>(...). If the person goes back by gesture or the system button, the result is **null**. **pushReplacement** swaps the top screen (the one below disappears, use it after login) and **pushAndRemoveUntil** clears the stack up to a condition (use it when finishing an order). Data goes into the new screen through its **constructor**."),
  [termo(L("Pilha de rotas", "Route stack"), L("As telas abertas, uma sobre a outra; só a de cima aparece.", "The open screens, one on top of another; only the top one shows.")),
   termo(L("Resultado da rota", "Route result"), L("O valor que pop devolve para quem fez o push.", "The value pop returns to whoever did the push."))],
  [lab(L("Faça a lista voltar com o filtro e mostrar qual pão foi adicionado.", "Make the list come back with its filter and show which loaf was added."),
     "rotas", ["abre", "volta", "espera"], {"abre": "pushReplacement", "volta": "pop", "espera": "ignora"}, ["mantem_filtro", "recebe_resultado"], {"abre": "push", "volta": "popValor", "espera": "await"},
     L("**push** mantém a lista viva embaixo, com o filtro. O detalhe devolve o pão com **pop(context, pao)** e a lista recebe com **await** no push.", "**push** keeps the list alive underneath, with its filter. The detail returns the loaf with **pop(context, pao)** and the list receives it with **await** on push."),
     [L("Qual forma de abrir tira a lista da pilha?", "Which way of opening removes the list from the stack?"), L("O resultado precisa ser enviado no pop e esperado no push.", "The result must be sent in pop and awaited in push.")]),
   linha(L("O código funciona quando a pessoa toca em Adicionar, mas quebra quando ela volta pelo gesto do sistema. Qual linha quebra?", "The code works when the person taps Add, but crashes when they go back with the system gesture. Which line crashes?"),
     RESULTADO, 8,
     L("Voltar pelo sistema faz o push devolver **null**, e pao! força um valor que não existe. Trate o null: if (!context.mounted || pao == null) return;", "Going back through the system makes push return **null**, and pao! forces a value that doesn't exist. Handle null: if (!context.mounted || pao == null) return;"),
     [L("O que o push devolve quando ninguém chamou pop com valor?", "What does push return when nobody called pop with a value?"), L("Procure o operador que promete que não é null.", "Look for the operator that promises it isn't null.")],
     porques={2: L("O tipo Pao no push está certo; o problema é como o resultado é usado.", "The Pao type on push is right; the problem is how the result is used."),
              6: L("Essa linha protege o context; falta proteger o valor.", "That line protects the context; the value still needs protecting.")}),
   classificar(L("Qual operação de navegação cada situação pede?", "Which navigation operation does each situation call for?"),
     [("push", "push"), ("rep", "pushReplacement"), ("rem", "pushAndRemoveUntil"), ("pop", "pop")],
     [(L("Abrir o detalhe do sonho a partir do cardápio", "Open the doughnut detail from the menu"), "push"),
      (L("Depois do login, ir para o início sem que voltar leve ao login", "After login, go home without back leading to the login"), "rep"),
      (L("Pedido confirmado: mostrar o recibo e limpar carrinho e pagamento da pilha", "Order confirmed: show the receipt and clear cart and payment from the stack"), "rem"),
      (L("Fechar a tela de escolher a quantidade devolvendo o número escolhido", "Close the quantity screen returning the chosen number"), "pop")],
     L("push empilha, **pushReplacement** troca a de cima, **pushAndRemoveUntil** limpa até uma condição, pop desempilha e pode devolver valor.", "push stacks, **pushReplacement** swaps the top one, **pushAndRemoveUntil** clears up to a condition, pop unstacks and can return a value."),
     [L("Pense no que deve acontecer quando a pessoa aperta voltar.", "Think about what should happen when the person presses back."), L("Depois do pagamento, voltar não deve reabrir o pagamento.", "After payment, back shouldn't reopen the payment.")]),
   numero(L("A pilha começa em [Início]. A pessoa abre Cardápio, Detalhe e Carrinho com push. Ao confirmar, o app faz pushAndRemoveUntil(Recibo, (rota) => rota.isFirst). Quantas telas ficam na pilha?", "The stack starts at [Home]. The person opens Menu, Detail and Cart with push. On confirming, the app does pushAndRemoveUntil(Receipt, (route) => route.isFirst). How many screens stay on the stack?"),
     2, L("Remove todas até a primeira (Início fica) e empilha o Recibo: [Início, Recibo] = **2**.", "It removes all down to the first one (Home stays) and pushes the Receipt: [Home, Receipt] = **2**."),
     [L("Quais rotas passam no teste rota.isFirst?", "Which routes pass the route.isFirst test?"), L("A primeira fica e o recibo entra.", "The first stays and the receipt goes in.")],
     tolerancia=0, rotulo=L("Telas na pilha", "Screens on the stack"), dica_erro=L("A condição para quando acha a primeira rota: ela não é removida.", "The condition stops when it finds the first route: it isn't removed.")),
   escolha(L("Como o detalhe deve receber o pão que foi tocado na lista?", "How should the detail receive the loaf that was tapped in the list?"),
     [(L("Pelo construtor: DetalhePao(pao: p), com o campo declarado final e obrigatório", "Through the constructor: DetalhePao(pao: p), with a final, required field"), True, L("Isso: explícito, tipado e testável.", "Right: explicit, typed and testable.")),
      (L("Numa variável global paoSelecionado, que a lista preenche antes de chamar o push", "In a global paoSelecionado variable, which the list fills before calling push"), False, L("Fica escondido e quebra com duas telas abertas ou em testes.", "It's hidden and breaks with two screens open or in tests.")),
      (L("Pelo nome da rota em texto, com o pão inteiro convertido em JSON dentro da string", "Through the route name as text, with the whole loaf turned into JSON inside the string"), False, L("Frágil e grande; nome de rota leva identificadores, não objetos.", "Fragile and bulky; route names carry identifiers, not objects."))],
     L("Com o Navigator imperativo, **o construtor é o contrato** da tela: o que ela precisa fica escrito e o compilador confere.", "With the imperative Navigator, **the constructor is the screen's contract**: what it needs is written down and the compiler checks it."),
     [L("Qual opção o compilador consegue conferir?", "Which option can the compiler check?"), L("Evite estado escondido.", "Avoid hidden state.")])],
  escolha(L("Na farmácia, a tela da receita abre uma tela para escolher a dosagem do remédio (5 mg, 10 mg ou 20 mg). O que a tela da receita deve fazer para usar a dosagem escolhida?", "At the pharmacy, the prescription screen opens a screen to choose the medicine's dose (5 mg, 10 mg or 20 mg). What should the prescription screen do to use the chosen dose?"),
     [(L("Ler a dosagem no initState da própria tela da receita, logo depois de abrir a de dosagem", "Read the dose in the prescription screen's own initState, right after opening the dose screen"), False, L("initState já rodou; ele não espera a outra tela.", "initState has already run; it doesn't wait for the other screen.")),
      (L("Fazer await Navigator.push<int>(...) e tratar null como \"a pessoa desistiu de escolher\"", "Do await Navigator.push<int>(...) and treat null as \"the person gave up choosing\""), True, L("Isso: resultado tipado e o caso de desistir tratado.", "Right: a typed result and the give-up case handled.")),
      (L("Usar pushReplacement para a dosagem e abrir a receita de novo quando a pessoa escolher", "Use pushReplacement for the dose and reopen the prescription when the person chooses"), False, L("A receita original some, com tudo o que já estava preenchido.", "The original prescription disappears, with everything already filled in."))],
     L("O padrão se repete: **push tipado + await + tratar null**. A tela de baixo continua viva e recebe a escolha.", "The pattern repeats: **typed push + await + handle null**. The screen below stays alive and receives the choice."),
     [L("Mesmo padrão da lista de pães.", "Same pattern as the bread list."), L("E se a pessoa voltar sem escolher?", "What if the person goes back without choosing?")]),
  L("O Navigator é uma **pilha**: push mantém a tela de baixo viva, pop devolve resultado, e **voltar pelo sistema devolve null**. Dados entram pelo construtor.", "The Navigator is a **stack**: push keeps the screen below alive, pop returns a result, and **going back through the system returns null**. Data comes in through the constructor."),
  [escolha(L("Por que o filtro sumia na lista do Pipo?", "Why did the filter vanish from Pipo's list?"),
     [(L("pushReplacement tirou a lista da pilha, e o State com o filtro foi junto", "pushReplacement removed the list, and the State holding the filter went too"), True, L("Isso.", "Right.")),
      (L("O filtro estava em const e foi zerado pelo compilador quando a rota mudou", "The filter was const and the compiler reset it when the route changed"), False, L("const não é zerado por rota; o State foi descartado.", "const isn't reset by routes; the State was discarded.")),
      (L("O Navigator recria todas as telas da pilha sempre que uma nova é aberta", "The Navigator recreates every screen on the stack whenever a new one opens"), False, L("Com push, as telas de baixo ficam vivas.", "With push, the screens below stay alive."))],
     L("Substituir descarta a tela de baixo.", "Replacing discards the screen below."), [L("Qual operação tira telas da pilha?", "Which operation removes screens from the stack?"), L("Onde morava o filtro?", "Where did the filter live?")])],
  resumo=L("A lista do Pipo perde o filtro e não diz o que foi adicionado; às vezes o app fecha.", "Pipo's list loses its filter and doesn't say what was added; sometimes the app closes.")))

ROTEADOR = r"""final roteador = GoRouter(
  routes: [
    GoRoute(path: '/', builder: (context, state) => const Cardapio()),
    GoRoute(
      path: '/produto/:id',
      builder: (context, state) {
        final id = int.parse(state.pathParameters['id']!);
        return DetalheProduto(id: id);
      },
    ),
  ],
);"""

REDIRECT = r"""final roteador = GoRouter(
  refreshListenable: sessao,
  redirect: (context, state) {
    final logado = sessao.usuario != null;
    if (!logado) return '/login';
    if (state.matchedLocation == '/login') return '/';
    return null;
  },
  routes: [/* ... */],
);"""

POPSCOPE = r"""PopScope<Object?>(
  canPop: carrinho.isEmpty,
  onPopInvokedWithResult: (didPop, result) async {
    if (didPop) return;
    final sair = await confirmarSaida(context);
    if (sair == true && context.mounted) {
      Navigator.of(context).pop();
    }
  },
  child: const TelaPedido(),
)"""

M.append(missao("m06b", 6, L("O link do WhatsApp e o pedido pela metade", "The WhatsApp link and the half-done order"), "lurdes",
  L("Dona Lurdes mandou no grupo da vila o link kora.app/produto/42, o bolo de fubá da semana. Quem toca no link cai na tela inicial, ou num erro, ou numa tela de login que nunca termina de carregar. E quem está montando um pedido grande perde tudo ao encostar no gesto de voltar. \"Eu divulgo e o app me sabota\", ela resume. Este é o desafio do ato: você vai decidir e explicar.",
    "Dona Lurdes posted the link kora.app/produto/42, the week's cornmeal cake, in the village group. Whoever taps the link lands on the home screen, or an error, or a login screen that never finishes loading. And whoever is putting together a big order loses everything by brushing the back gesture. \"I promote it and the app sabotages me\", she sums up. This is the act's challenge: you'll decide and explain."),
  L("Com navegação **declarativa** (o pacote **go_router**, mantido pela equipe do Flutter), cada tela é um **endereço**: /produto/:id. Um link de fora (deep link) chega só com a URL, então a tela precisa se montar a partir do **id**, buscando os dados, e tratar id inexistente. O **redirect** decide, antes de montar a rota, se a pessoa precisa ir para outro lugar (login), e tem que devolver **null** quando nada precisa mudar, senão entra em laço. Para o link abrir o app, o Android precisa de **App Links** (intent-filter + assetlinks.json no domínio) e o iOS de **Universal Links** (Associated Domains + apple-app-site-association). Para não perder o trabalho pela metade, **PopScope** com canPop: false bloqueia o voltar e **onPopInvokedWithResult** pergunta antes de sair.",
    "With **declarative** navigation (the **go_router** package, maintained by the Flutter team), every screen is an **address**: /produto/:id. An outside link (deep link) arrives with only the URL, so the screen has to build itself from the **id**, fetching the data, and handle a missing id. **redirect** decides, before building the route, whether the person needs to go elsewhere (login), and must return **null** when nothing needs to change, otherwise it loops. For the link to open the app, Android needs **App Links** (intent-filter + assetlinks.json on the domain) and iOS needs **Universal Links** (Associated Domains + apple-app-site-association). To avoid losing half-done work, **PopScope** with canPop: false blocks going back and **onPopInvokedWithResult** asks before leaving."),
  [termo(L("Deep link", "Deep link"), L("Um link que abre uma tela específica do app, não só o início.", "A link that opens a specific screen in the app, not just the home screen.")),
   termo(L("redirect", "redirect"), L("Função do go_router que pode trocar o destino antes de a rota ser montada.", "A go_router function that can change the destination before the route is built.")),
   termo(L("PopScope", "PopScope"), L("Widget que controla se a tela pode sair pelo voltar e avisa quando alguém tenta.", "A widget that controls whether the screen can leave via back and reports when someone tries."))],
  [escolha(L("O Pipo quer mandar o objeto Produto inteiro pelo parâmetro extra do go_router em vez de usar o id. Por que isso quebra o link do WhatsApp?", "Pipo wants to send the whole Produto object through go_router's extra parameter instead of using the id. Why does that break the WhatsApp link?"),
     [(L("Porque o extra só aceita textos curtos, e um Produto com foto passa do limite permitido", "Because extra only takes short text, and a Produto with a photo goes over the allowed limit"), False, L("extra aceita qualquer objeto; o problema é que ele não existe num link de fora.", "extra accepts any object; the problem is that it doesn't exist in an outside link.")),
      (L("Porque o link chega só com a URL: sem objeto nenhum, a tela tem que se montar a partir do id", "Because the link brings only the URL: there is no object, so the screen has to build itself from the id"), True, L("Isso: só o que está no endereço sobrevive a um link, a uma reabertura ou à web.", "Right: only what's in the address survives a link, a relaunch or the web.")),
      (L("Porque o go_router apaga o extra sempre que a rota muda de /produto para outra rota", "Because go_router erases extra whenever the route changes from /produto to another route"), False, L("O extra não é apagado assim; ele simplesmente nunca veio no link.", "extra isn't erased like that; it simply never came with the link."))],
     L("Num deep link, **o endereço é tudo o que existe**. Passe o id no caminho e deixe a tela buscar os dados, com carregamento, erro e \"não encontrado\".", "In a deep link, **the address is all there is**. Pass the id in the path and let the screen fetch the data, with loading, error and \"not found\"."),
     [L("O que chega ao app quando alguém toca no link?", "What reaches the app when someone taps the link?"), L("Um objeto em memória não viaja numa URL.", "An in-memory object doesn't travel in a URL.")],
     contexto=codigo(ROTEADOR, L("roteador.dart", "roteador.dart"))),
   linha(L("Quem não está logado toca no link e a tela de login fica piscando sem parar. Qual linha causa o laço?", "Someone not logged in taps the link and the login screen keeps flickering non-stop. Which line causes the loop?"),
     REDIRECT, 5,
     L("Na própria /login, a pessoa continua deslogada e o redirect devolve '/login' de novo, para sempre. Só redirecione quando ela **não** estiver indo para o login: if (!logado && state.matchedLocation != '/login') return '/login';", "On /login itself, the person is still logged out and redirect returns '/login' again, forever. Only redirect when they're **not** already heading to login: if (!logado && state.matchedLocation != '/login') return '/login';"),
     [L("O redirect roda também quando o destino já é o login.", "redirect also runs when the destination is already the login."), L("Qual linha devolve '/login' sem olhar para onde a pessoa vai?", "Which line returns '/login' without looking at where the person is going?")],
     porques={6: L("Essa linha está certa: tira do login quem já entrou.", "That line is right: it takes those already in out of the login."),
              7: L("null é o que deve voltar quando nada precisa mudar.", "null is what should come back when nothing needs to change.")}),
   escolha(L("Com itens no carrinho, a Dona Lurdes faz o gesto de voltar. O que acontece com este código?", "With items in the cart, Dona Lurdes does the back gesture. What happens with this code?"),
     [(L("A tela sai na hora e onPopInvokedWithResult recebe didPop verdadeiro, só para registrar", "The screen leaves at once and onPopInvokedWithResult receives didPop true, just to log it"), False, L("Com itens, canPop é falso: a tela não sai sozinha.", "With items, canPop is false: the screen doesn't leave on its own.")),
      (L("O voltar é barrado, o callback recebe didPop falso e só sai se ela confirmar", "Back is blocked, the callback gets didPop false and leaves only if she confirms"), True, L("Isso: o PopScope segura e a decisão fica com a pessoa.", "Right: PopScope holds it and the decision stays with the person.")),
      (L("Nada acontece e nenhum aviso aparece, porque canPop falso desliga o botão voltar", "Nothing happens and no message appears, because canPop false switches the back button off"), False, L("O voltar é interceptado e o callback roda; é ele que abre o diálogo.", "Back is intercepted and the callback runs; that's what opens the dialog."))],
     L("**canPop: false** impede a saída, mas o **onPopInvokedWithResult** é chamado com didPop falso: é o lugar de perguntar e, se a pessoa confirmar (e o context ainda estiver montado), fazer o pop.", "**canPop: false** prevents leaving, but **onPopInvokedWithResult** is called with didPop false: that's the place to ask and, if the person confirms (and the context is still mounted), do the pop."),
     [L("O que canPop diz quando o carrinho não está vazio?", "What does canPop say when the cart isn't empty?"), L("didPop falso quer dizer \"a tentativa foi barrada\".", "didPop false means \"the attempt was blocked\".")],
     contexto=codigo(POPSCOPE, L("tela_pedido.dart", "tela_pedido.dart"))),
   multipla(L("O que é preciso para o link kora.app/produto/42 abrir direto o bolo no app?", "What's needed for the link kora.app/produto/42 to open the cake straight in the app?"),
     [(L("App Links no Android: intent-filter com autoVerify e assetlinks.json publicado no domínio", "App Links on Android: intent-filter with autoVerify and assetlinks.json published on the domain"), True),
      (L("Universal Links no iOS: Associated Domains e apple-app-site-association no domínio", "Universal Links on iOS: Associated Domains and apple-app-site-association on the domain"), True),
      (L("Uma rota /produto/:id que monta a tela a partir do id, buscando os dados", "A /produto/:id route that builds the screen from the id, fetching the data"), True),
      (L("Passar o Produto inteiro no extra, para a tela não precisar buscar nada", "Passing the whole Produto in extra, so the screen doesn't need to fetch anything"), False),
      (L("Trocar o go_router por Navigator.push, que já entende links do sistema", "Swapping go_router for Navigator.push, which already understands system links"), False)],
     L("O sistema só entrega o link ao app se o **domínio provar** que o app é dele (assetlinks.json e apple-app-site-association). Dentro do app, a **rota com parâmetro** monta a tela pelo id.", "The system only hands the link to the app if the **domain proves** the app belongs to it (assetlinks.json and apple-app-site-association). Inside the app, the **route with a parameter** builds the screen from the id."),
     [L("Há uma parte em cada plataforma e uma parte dentro do app.", "There's a part on each platform and a part inside the app."), L("Navigator.push não lê URLs sozinho.", "Navigator.push doesn't read URLs on its own.")]),
   escolha(L("Alguém compartilha kora.app/produto/9999, um produto que saiu do cardápio. O que o app deve mostrar?", "Someone shares kora.app/produto/9999, a product that left the menu. What should the app show?"),
     [(L("A tela inicial, sem aviso, para a pessoa não ver nenhuma mensagem de erro", "The home screen, with no message, so the person doesn't see any error message"), False, L("A pessoa fica sem entender por que o link não levou ao bolo.", "The person is left not understanding why the link didn't lead to the cake.")),
      (L("A tela de detalhe vazia, com o nome e o preço em branco até o produto voltar", "The detail screen empty, with name and price blank until the product returns"), False, L("Parece travado; não diz que o produto acabou.", "It looks frozen; it doesn't say the product is gone.")),
      (L("Um aviso \"Este produto saiu do cardápio\" e um botão para o cardápio do dia", "A \"This product has left the menu\" screen with a button to see today's menu"), True, L("Isso: explica e oferece um caminho.", "Right: it explains and offers a way forward."))],
     L("Deep link tem que tratar **o id que não existe mais**: diga o que houve e ofereça a saída mais útil.", "A deep link has to handle **the id that no longer exists**: say what happened and offer the most useful way out."),
     [L("Pense em quem tocou no link: o que ela queria?", "Think of who tapped the link: what did they want?"), L("Explique e dê um caminho.", "Explain and give a way forward.")]),
   escolha(L("O comitê da vila pede uma frase sobre a solução de navegação. Qual delas explica o raciocínio e admite uma limitação real?", "The village committee asks for one sentence about the navigation solution. Which one explains the reasoning and admits a real limitation?"),
     [(L("go_router: cada tela vira endereço e o link funciona; limite: a tela busca pelo id e precisa de carregamento", "go_router: every screen is an address and links work; limit: the screen fetches by id and needs loading"), True, L("Isso: decisão justificada e um custo concreto assumido.", "Right: a justified decision and a concrete cost owned up to.")),
      (L("go_router porque é a solução mais moderna e recomendada pela equipe do Flutter, então não traz nenhuma limitação para a padaria", "go_router because it's the most modern solution and the one recommended by the Flutter team, so it brings no limitation for the bakery"), False, L("\"Moderno\" não é motivo, e toda escolha tem custo.", "\"Modern\" isn't a reason, and every choice has a cost.")),
      (L("Navigator.push porque é mais simples; limite: nenhum que importe, já que quase ninguém usa links", "Navigator.push because it's simpler; limit: none that matters, since hardly anyone uses links"), False, L("O caso da Dona Lurdes mostra que links importam.", "Dona Lurdes's case shows links do matter."))],
     L("Uma boa explicação diz **por que** (o problema resolvido) e **o que custa** (buscar pelo id, tratar carregamento e erro). \"Sem limitação\" nunca convence.", "A good explanation says **why** (the problem solved) and **what it costs** (fetching by id, handling loading and error). \"No limitation\" never convinces."),
     [L("Qual frase tem um motivo e um custo?", "Which sentence has a reason and a cost?"), L("Desconfie de \"nenhuma limitação\".", "Be wary of \"no limitation\".")])],
  escolha(L("No posto de saúde, o link kora.app/consulta/88/remarcar exige login. Quem não está logado deve fazer login e cair exatamente na remarcação da consulta 88. Como montar isso?", "At the health post, the link kora.app/consulta/88/remarcar requires login. Someone not logged in should log in and land exactly on rescheduling appointment 88. How do you set that up?"),
     [(L("No redirect, mandar para /login?de=<endereço>; após o login, context.go para ele", "In redirect, send to /login?de=<requested address>; after login, context.go to that address"), True, L("Isso: o destino viaja no endereço e sobrevive ao login.", "Right: the destination travels in the address and survives the login.")),
      (L("Guardar o endereço pedido numa variável global e ler essa variável na tela inicial depois do login", "Store the requested address in a global variable and read it on the home screen after login"), False, L("Some se o app for fechado no meio, e fica escondido de quem lê a rota.", "It's lost if the app closes midway, and hidden from whoever reads the route.")),
      (L("Abrir a remarcação mesmo deslogado e pedir login só quando a pessoa tocar em Salvar", "Open rescheduling even when logged out and ask for login only when the person taps Save"), False, L("Mostra dados de saúde a quem não se identificou.", "It shows health data to someone who hasn't identified themselves."))],
     L("O padrão de **redirect com retorno**: o login recebe para onde voltar no próprio endereço, e o redirect devolve null quando a pessoa já está no lugar certo.", "The **redirect with return** pattern: the login receives where to go back to in the address itself, and redirect returns null when the person is already in the right place."),
     [L("Onde a informação sobrevive melhor: na memória ou no endereço?", "Where does the information survive best: in memory or in the address?"), L("Dados de saúde não aparecem antes do login.", "Health data doesn't show before login.")]),
  L("Com rotas declarativas, **cada tela é um endereço** montado a partir do id; o redirect devolve **null** quando nada muda; e **PopScope** protege o trabalho pela metade.", "With declarative routes, **every screen is an address** built from the id; redirect returns **null** when nothing changes; and **PopScope** protects half-done work."),
  [escolha(L("Por que a tela de um deep link deve receber o id, e não o objeto?", "Why should a deep link screen receive the id, not the object?"),
     [(L("Porque o link só carrega a URL, e a tela precisa saber se montar sozinha", "Because the link only carries the URL, so the screen must build itself"), True, L("Isso.", "Right.")),
      (L("Porque objetos passados entre telas ficam mais lentos no modo release", "Because objects passed between screens get slower in release mode"), False, L("Velocidade não é o ponto; o objeto não existe no link.", "Speed isn't the point; the object doesn't exist in the link.")),
      (L("Porque o go_router proíbe passar objetos entre rotas em qualquer situação", "Because go_router forbids passing objects between routes in any situation"), False, L("Ele permite (extra), mas isso não sobrevive a um link.", "It allows it (extra), but that doesn't survive a link."))],
     L("Endereço é tudo o que um link leva.", "An address is all a link carries."), [L("O que chega quando alguém toca no link?", "What arrives when someone taps the link?"), L("Só texto.", "Only text.")]),
   escolha(L("Num redirect do go_router, o que significa devolver null?", "In a go_router redirect, what does returning null mean?"),
     [(L("Que nada precisa mudar e a rota pedida segue o caminho normal", "That nothing needs to change and the requested route carries on"), True, L("Isso.", "Right.")),
      (L("Que a navegação deve ser cancelada e a pessoa fica onde estava", "That navigation must be cancelled and the person stays where they were"), False, L("null não cancela; deixa seguir.", "null doesn't cancel; it lets it through.")),
      (L("Que o app deve voltar para a rota inicial / por segurança", "That the app must go back to the initial / route for safety"), False, L("Para isso você devolveria '/'.", "For that you'd return '/'."))],
     L("null = \"pode seguir\".", "null = \"go ahead\"."), [L("É a saída da função quando está tudo certo.", "It's the function's output when all is well."), L("Sem null, vira laço.", "Without null, it loops.")])],
  resumo=L("O link do bolo de fubá não abre o bolo, o login entra em laço e o voltar apaga pedidos grandes.", "The cornmeal cake link doesn't open the cake, the login loops and back erases big orders."), desafio=True))
