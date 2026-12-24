"""Ato 2 · Fundamentar: mundos 4 (Widgets), 5 (State) e 6 (Routes).
Código para Flutter 3.50 / Dart 3.14 (dez/2026): Material vem de package:material_ui."""
from conteudo import *

_CONT_INI = r"""class ContadorCarrinho extends StatefulWidget {
  const ContadorCarrinho({super.key});
  @override
  State<ContadorCarrinho> createState() => _ContadorCarrinhoState();
}

class _ContadorCarrinhoState extends State<ContadorCarrinho> {
  int _n = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Carrinho')),
      body: Column(
        children: [
          Text('$_n no carrinho'),
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              IconButton(
                tooltip: 'Remover',
                icon: const Icon(Icons.remove),
                onPressed: () => _n--,
              ),
              IconButton(
                tooltip: 'Adicionar',
                icon: const Icon(Icons.add),
                onPressed: () => _n++,
              ),
            ],
          ),
        ],
      ),
    );
  }
}"""

_CONT_SOL = r"""class ContadorCarrinho extends StatefulWidget {
  const ContadorCarrinho({super.key});
  @override
  State<ContadorCarrinho> createState() => _ContadorCarrinhoState();
}

class _ContadorCarrinhoState extends State<ContadorCarrinho> {
  int _n = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Carrinho')),
      body: Column(
        children: [
          Text('$_n no carrinho'),
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              IconButton(
                tooltip: 'Remover',
                icon: const Icon(Icons.remove),
                onPressed: _n > 0 ? () => setState(() => _n--) : null,
              ),
              IconButton(
                tooltip: 'Adicionar',
                icon: const Icon(Icons.add),
                onPressed: () => setState(() => _n++),
              ),
            ],
          ),
        ],
      ),
    );
  }
}"""

_VERSOES = r"""
// ---------- Versões do Pipo, com defeito (não mexa: o jogo roda seus testes nelas) ----------
class SemSetState extends StatefulWidget {
  const SemSetState({super.key});
  @override
  State<SemSetState> createState() => _SemSetStateState();
}

class _SemSetStateState extends State<SemSetState> {
  int _n = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Carrinho')),
      body: Column(
        children: [
          Text('$_n no carrinho'),
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              IconButton(
                tooltip: 'Remover',
                icon: const Icon(Icons.remove),
                onPressed: _n > 0 ? () => _n-- : null,
              ),
              IconButton(
                tooltip: 'Adicionar',
                icon: const Icon(Icons.add),
                onPressed: () => _n++,
              ),
            ],
          ),
        ],
      ),
    );
  }
}
class SomaDois extends StatefulWidget {
  const SomaDois({super.key});
  @override
  State<SomaDois> createState() => _SomaDoisState();
}

class _SomaDoisState extends State<SomaDois> {
  int _n = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Carrinho')),
      body: Column(
        children: [
          Text('$_n no carrinho'),
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              IconButton(
                tooltip: 'Remover',
                icon: const Icon(Icons.remove),
                onPressed: _n > 0 ? () => setState(() => _n--) : null,
              ),
              IconButton(
                tooltip: 'Adicionar',
                icon: const Icon(Icons.add),
                onPressed: () => setState(() => _n += 2),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
class RemoverZera extends StatefulWidget {
  const RemoverZera({super.key});
  @override
  State<RemoverZera> createState() => _RemoverZeraState();
}

class _RemoverZeraState extends State<RemoverZera> {
  int _n = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Carrinho')),
      body: Column(
        children: [
          Text('$_n no carrinho'),
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              IconButton(
                tooltip: 'Remover',
                icon: const Icon(Icons.remove),
                onPressed: _n > 0 ? () => setState(() => _n = 0) : null,
              ),
              IconButton(
                tooltip: 'Adicionar',
                icon: const Icon(Icons.add),
                onPressed: () => setState(() => _n++),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
class RemoverSoma extends StatefulWidget {
  const RemoverSoma({super.key});
  @override
  State<RemoverSoma> createState() => _RemoverSomaState();
}

class _RemoverSomaState extends State<RemoverSoma> {
  int _n = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Carrinho')),
      body: Column(
        children: [
          Text('$_n no carrinho'),
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              IconButton(
                tooltip: 'Remover',
                icon: const Icon(Icons.remove),
                onPressed: _n > 0 ? () => setState(() => _n++) : null,
              ),
              IconButton(
                tooltip: 'Adicionar',
                icon: const Icon(Icons.add),
                onPressed: () => setState(() => _n++),
              ),
            ],
          ),
        ],
      ),
    );
  }
}"""

def _anonimo(codigo):
    """Todas as versões se apresentam igual (toString), para o texto do objeto não denunciar qual é."""
    import re as _re
    return _re.sub(r"(\n  const (\w+)\(\{super\.key\}\);)", "\\1\n  @override\n  String toString() => 'Contador';", codigo)

# Nos exercícios em que a pessoa escreve testes: nada de descobrir qual versão foi montada pelo tipo.
_PROIBE_TIPO = [
    regra_codigo(r"\bis!?\s", "Sem is/is! nos testes: eles olham a tela, não o tipo.", "No is/is! in the tests: they look at the screen, not the type."),
    regra_codigo(r"case\s+\w+\(", "Sem case por tipo nos testes.", "No case-by-type in the tests."),
    regra_codigo(r"runtimeType|identical|hashCode|toString", "Sem runtimeType, identical, hashCode ou toString nos testes.", "No runtimeType, identical, hashCode or toString in the tests."),
]

_TESTES_INI = r"""// Seus testes: `criar` monta a tela que está sendo testada.
// Eles precisam passar na ContadorCarrinho e falhar nas 4 versões do Pipo.
void meusTestes(Widget Function() criar) {
  testWidgets('começa vazio', (tester) async {
    await tester.pumpWidget(criar());
    expect(find.text('0 no carrinho'), findsOneWidget);
  });
}"""

_TESTES_SOL = r"""void meusTestes(Widget Function() criar) {
  testWidgets('começa vazio', (tester) async {
    await tester.pumpWidget(criar());
    expect(find.text('0 no carrinho'), findsOneWidget);
  });
  testWidgets('adicionar soma um de cada vez', (tester) async {
    await tester.pumpWidget(criar());
    await tester.tap(find.byTooltip('Adicionar'));
    await tester.pump();
    expect(find.text('1 no carrinho'), findsOneWidget);
  });
  testWidgets('remover tira só um', (tester) async {
    await tester.pumpWidget(criar());
    await tester.tap(find.byTooltip('Adicionar'));
    await tester.tap(find.byTooltip('Adicionar'));
    await tester.pump();
    await tester.tap(find.byTooltip('Remover'));
    await tester.pump();
    expect(find.text('1 no carrinho'), findsOneWidget);
  });
}"""

_IRM_INI = r"""class TelaProduto extends StatelessWidget {
  const TelaProduto({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Sonho'),
        actions: [const IconeCarrinho()],
      ),
      body: const Center(child: BotaoAdicionar()),
    );
  }
}

// O ícone da AppBar tem a própria contagem...
class IconeCarrinho extends StatefulWidget {
  const IconeCarrinho({super.key});
  @override
  State<IconeCarrinho> createState() => _IconeCarrinhoState();
}

class _IconeCarrinhoState extends State<IconeCarrinho> {
  int _n = 0;
  @override
  Widget build(BuildContext context) => Text('Carrinho: $_n');
}

// ...e o botão, outra. Cada um conta sozinho.
class BotaoAdicionar extends StatefulWidget {
  const BotaoAdicionar({super.key});
  @override
  State<BotaoAdicionar> createState() => _BotaoAdicionarState();
}

class _BotaoAdicionarState extends State<BotaoAdicionar> {
  int _qtd = 0;
  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Text('$_qtd escolhidos'),
        FilledButton(
          onPressed: () => setState(() => _qtd++),
          child: const Text('Adicionar sonho'),
        ),
      ],
    );
  }
}"""

_IRM_SOL = r"""class TelaProduto extends StatefulWidget {
  const TelaProduto({super.key});
  @override
  State<TelaProduto> createState() => _TelaProdutoState();
}

// Um dono só: a tela guarda a quantidade, o valor desce e o evento sobe.
class _TelaProdutoState extends State<TelaProduto> {
  int _qtd = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Sonho'),
        actions: [IconeCarrinho(quantidade: _qtd)],
      ),
      body: Center(
        child: BotaoAdicionar(
          quantidade: _qtd,
          onAdicionar: () => setState(() => _qtd++),
        ),
      ),
    );
  }
}

class IconeCarrinho extends StatelessWidget {
  const IconeCarrinho({super.key, required this.quantidade});
  final int quantidade;
  @override
  Widget build(BuildContext context) => Text('Carrinho: $quantidade');
}

class BotaoAdicionar extends StatelessWidget {
  const BotaoAdicionar({super.key, required this.quantidade, required this.onAdicionar});
  final int quantidade;
  final void Function() onAdicionar;
  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Text('$quantidade escolhidos'),
        FilledButton(
          onPressed: onAdicionar,
          child: const Text('Adicionar sonho'),
        ),
      ],
    );
  }
}"""

_EST_BASE = r"""sealed class Carga<T> {}
class Carregando<T> extends Carga<T> {}
class Falhou<T> extends Carga<T> { final String mensagem; Falhou(this.mensagem); }
class Vazio<T> extends Carga<T> {}
class Pronto<T> extends Carga<T> { final T dados; Pronto(this.dados); }

// Repositório de treino: a 1ª busca falha (3G da vila), a 2ª traz o cardápio.
class RepoDeTreino {
  int tentativas = 0;
  Carga<List<String>> buscar() {
    tentativas++;
    if (tentativas == 1) return Falhou('Sem conexão. Confira a internet e tente de novo.');
    return Pronto(['Pão de queijo', 'Sonho', 'Broa de fubá']);
  }
}"""

_EST_INI = r"""class TelaCardapio extends StatefulWidget {
  const TelaCardapio({super.key});
  @override
  State<TelaCardapio> createState() => _TelaCardapioState();
}

class _TelaCardapioState extends State<TelaCardapio> {
  final _repo = RepoDeTreino();
  late Carga<List<String>> _estado;

  @override
  void initState() {
    super.initState();
    _estado = _repo.buscar();
  }

  @override
  Widget build(BuildContext context) {
    final e = _estado;
    return Scaffold(
      appBar: AppBar(title: const Text('Cardápio')),
      // Hoje: qualquer coisa que não seja Pronto vira a rodinha, para sempre.
      body: e is Pronto<List<String>>
          ? Column(children: [for (final p in e.dados) Text(p)])
          : const Center(child: CircularProgressIndicator()),
    );
  }
}"""

_EST_SOL = r"""class TelaCardapio extends StatefulWidget {
  const TelaCardapio({super.key});
  @override
  State<TelaCardapio> createState() => _TelaCardapioState();
}

class _TelaCardapioState extends State<TelaCardapio> {
  final _repo = RepoDeTreino();
  late Carga<List<String>> _estado;

  @override
  void initState() {
    super.initState();
    _estado = _repo.buscar();
  }

  void _tentarDeNovo() => setState(() => _estado = _repo.buscar());

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Cardápio')),
      body: switch (_estado) {
        Carregando() => const Center(
            child: CircularProgressIndicator(semanticsLabel: 'Carregando o cardápio'),
          ),
        Falhou(:final mensagem) => Center(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                Text(mensagem),
                FilledButton(onPressed: _tentarDeNovo, child: const Text('Tentar de novo')),
              ],
            ),
          ),
        Vazio() => const Center(child: Text('Nenhum pão hoje')),
        Pronto(:final dados) => ListView.builder(
            itemCount: dados.length,
            itemBuilder: (context, i) => ListTile(title: Text(dados[i])),
          ),
      },
    );
  }
}"""

_FIL_BASE = r"""class Pao {
  const Pao(this.nome, this.integral);
  final String nome;
  final bool integral;
}

const paes = [Pao('Centeio', true), Pao('Broa de fubá', false), Pao('Aveia e mel', true), Pao('Sonho', false)];

// Detalhe do pão: Adicionar devolve o pão escolhido; Voltar devolve nada (null).
class DetalhePao extends StatelessWidget {
  const DetalhePao({super.key, required this.pao, required this.aoSair});
  final Pao pao;
  final void Function(Pao? escolhido) aoSair;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(pao.nome)),
      body: Column(
        children: [
          FilledButton(onPressed: () => aoSair(pao), child: const Text('Adicionar')),
          TextButton(onPressed: () => aoSair(null), child: const Text('Voltar')),
        ],
      ),
    );
  }
}"""

_FIL_INI = r"""// O app de treino não tem Navigator: ele TROCA a lista pelo detalhe no mesmo lugar
// da árvore, como um pushReplacement. Quando a lista sai da árvore, o State dela morre.
class AppPadaria extends StatefulWidget {
  const AppPadaria({super.key});
  @override
  State<AppPadaria> createState() => _AppPadariaState();
}

class _AppPadariaState extends State<AppPadaria> {
  Pao? _aberto;

  @override
  Widget build(BuildContext context) {
    final aberto = _aberto;
    if (aberto != null) {
      return DetalhePao(pao: aberto, aoSair: (escolhido) => setState(() => _aberto = null));
    }
    return ListaPaes(aoAbrir: (p) => setState(() => _aberto = p));
  }
}

class ListaPaes extends StatefulWidget {
  const ListaPaes({super.key, required this.aoAbrir});
  final void Function(Pao) aoAbrir;
  @override
  State<ListaPaes> createState() => _ListaPaesState();
}

class _ListaPaesState extends State<ListaPaes> {
  bool _soIntegrais = false;

  @override
  Widget build(BuildContext context) {
    final visiveis = [for (final p in paes) if (!_soIntegrais || p.integral) p];
    return Scaffold(
      appBar: AppBar(title: const Text('Pães')),
      body: Column(
        children: [
          Text(_soIntegrais ? 'Filtro: integrais' : 'Filtro: todos'),
          Wrap(spacing: 8, children: [
            OutlinedButton(onPressed: () => setState(() => _soIntegrais = false), child: const Text('Todos')),
            OutlinedButton(onPressed: () => setState(() => _soIntegrais = true), child: const Text('Integrais')),
          ]),
          Expanded(
            child: ListView(children: [
              for (final p in visiveis) ListTile(title: Text(p.nome), onTap: () => widget.aoAbrir(p)),
            ]),
          ),
        ],
      ),
    );
  }
}"""

_FIL_SOL = r"""class AppPadaria extends StatefulWidget {
  const AppPadaria({super.key});
  @override
  State<AppPadaria> createState() => _AppPadariaState();
}

// O pai nunca sai da árvore: o filtro e o aviso moram aqui e sobrevivem à troca de tela.
class _AppPadariaState extends State<AppPadaria> {
  Pao? _aberto;
  bool _soIntegrais = false;
  String? _aviso;

  @override
  Widget build(BuildContext context) {
    final aberto = _aberto;
    if (aberto != null) {
      return DetalhePao(
        pao: aberto,
        aoSair: (escolhido) => setState(() {
          _aberto = null;
          _aviso = escolhido == null ? null : '${escolhido.nome} adicionado';
        }),
      );
    }
    return ListaPaes(
      soIntegrais: _soIntegrais,
      aviso: _aviso,
      aoFiltrar: (v) => setState(() => _soIntegrais = v),
      aoAbrir: (p) => setState(() => _aberto = p),
    );
  }
}

class ListaPaes extends StatelessWidget {
  const ListaPaes({super.key, required this.soIntegrais, required this.aviso, required this.aoFiltrar, required this.aoAbrir});
  final bool soIntegrais;
  final String? aviso;
  final void Function(bool) aoFiltrar;
  final void Function(Pao) aoAbrir;

  @override
  Widget build(BuildContext context) {
    final visiveis = [for (final p in paes) if (!soIntegrais || p.integral) p];
    final a = aviso;
    return Scaffold(
      appBar: AppBar(title: const Text('Pães')),
      body: Column(
        children: [
          Text(soIntegrais ? 'Filtro: integrais' : 'Filtro: todos'),
          if (a != null) Text(a),
          Wrap(spacing: 8, children: [
            OutlinedButton(onPressed: () => aoFiltrar(false), child: const Text('Todos')),
            OutlinedButton(onPressed: () => aoFiltrar(true), child: const Text('Integrais')),
          ]),
          Expanded(
            child: ListView(children: [
              for (final p in visiveis) ListTile(title: Text(p.nome), onTap: () => aoAbrir(p)),
            ]),
          ),
        ],
      ),
    );
  }
}"""

_CUB_BASE = r"""// Uma Cubit em miniatura, com a regra do pacote bloc: emit de um estado
// igual (==) ao atual não avisa ninguém.
class Cubit<S> {
  Cubit(this._estado);
  S _estado;
  S get state => _estado;
  final List<void Function(S)> _ouvintes = [];
  void listen(void Function(S) f) => _ouvintes.add(f);
  void emit(S novo) {
    if (novo == _estado) return;
    _estado = novo;
    for (final f in List.of(_ouvintes)) {
      f(novo);
    }
  }
}

class EstadoCarrinho {
  const EstadoCarrinho([this.itens = const []]);
  final List<String> itens;
  int get quantidade => itens.length;

  // Igualdade por conteúdo, como o Equatable faria.
  @override
  bool operator ==(Object outro) {
    if (outro is! EstadoCarrinho || outro.itens.length != itens.length) return false;
    for (var i = 0; i < itens.length; i++) {
      if (outro.itens[i] != itens[i]) return false;
    }
    return true;
  }

  @override
  int get hashCode => Object.hashAll(itens);
}"""

_CUB_INI = r"""// O código que você herdou do Pipo. A tela usa BlocBuilder e nunca atualiza.
class CarrinhoCubit extends Cubit<EstadoCarrinho> {
  CarrinhoCubit() : super(EstadoCarrinho([]));

  void adicionar(String id) {
    state.itens.add(id);
    emit(state);
  }

  void remover(String id) {
    state.itens.remove(id);
    emit(state);
  }

  void limpar() {
    state.itens.clear();
    emit(state);
  }
}"""

_CUB_SOL = r"""class CarrinhoCubit extends Cubit<EstadoCarrinho> {
  CarrinhoCubit() : super(const EstadoCarrinho());

  void adicionar(String id) => emit(EstadoCarrinho(List.unmodifiable([...state.itens, id])));

  void remover(String id) {
    final i = state.itens.indexOf(id);
    if (i < 0) return;
    final novos = [...state.itens]..removeAt(i);
    emit(EstadoCarrinho(List.unmodifiable(novos)));
  }

  void limpar() => emit(const EstadoCarrinho());
}"""

# ---------- trechos novos do ato 2 (v3) ----------
# (este arquivo é colado dentro de ato2.py; as constantes _XXX vêm de consts.py)

TESTE_SEM_PUMP = r"""testWidgets('adicionar mostra 1', (tester) async {
  await tester.pumpWidget(const MaterialApp(home: ContadorCarrinho()));
  await tester.tap(find.byTooltip('Adicionar'));
  expect(find.text('1 no carrinho'), findsOneWidget);
});"""

TESTE_AMBIGUO = r"""testWidgets('remove o sonho do carrinho', (tester) async {
  await tester.pumpWidget(MaterialApp(home: TelaCarrinho(itens: [sonho, broa])));
  expect(find.text('2 itens'), findsOneWidget);
  await tester.tap(find.byIcon(Icons.delete));
  await tester.pump();
  expect(find.text('1 item'), findsOneWidget);
});"""

TESTE_CEDO = r"""testWidgets('enviar mostra o recibo', (tester) async {
  await tester.pumpWidget(MaterialApp(home: TelaReceita(repo: RepoFalso())));
  await tester.enterText(find.byType(TextField), 'Dipirona');
  await tester.tap(find.text('Enviar'));
  expect(find.text('Receita enviada'), findsOneWidget);
});"""

LINHA_REMEDIO = r"""Row(
  children: [
    const Icon(Icons.local_pharmacy),
    const SizedBox(width: 8),
    Text(remedio.nome),
    Text(formatarPreco(remedio.precoCentavos)),
  ],
)"""

FUTURE_NO_BUILD = r"""class TelaPedidos extends StatelessWidget {
  const TelaPedidos({super.key, required this.api});
  final Api api;

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<Pedido>>(
      future: api.buscarPedidos(),
      builder: (context, snap) => ListaPedidos(snap.data ?? []),
    );
  }
}"""

HORARIOS_SEM_SETSTATE = r"""class _RemarcarState extends State<Remarcar> {
  final List<Horario> _horarios = [];

  Future<void> _maisHorarios() async {
    final novos = await widget.api.proximosHorarios();
    if (!mounted) return;
    _horarios.addAll(novos);
  }

  @override
  Widget build(BuildContext context) => ListaHorarios(_horarios);
}"""

TICKER = r"""class _OnibusState extends State<Onibus> with SingleTickerProviderStateMixin {
  late final AnimationController _pulso;
  late final StreamSubscription<Posicao> _gps;
  Posicao? _posicao;

  @override
  void initState() {
    super.initState();
    _pulso = AnimationController(vsync: this, duration: const Duration(seconds: 1))..repeat();
    _gps = widget.api.posicao('110').listen((p) => setState(() => _posicao = p));
  }

  @override
  void dispose() {
    _gps.cancel();
    super.dispose();
  }
  // build desenha o ônibus pulsando em _posicao
}"""

CATCH_TUDO = r"""Future<void> carregar() async {
  estado = Carregando();
  notifyListeners();
  try {
    final h = await _repositorio.horarios('110');
    estado = h.isEmpty ? Vazio() : Pronto(h);
  } catch (e) {
    estado = Falhou('$e');
  }
  notifyListeners();
}"""

DOSE = r"""Future<void> _escolherDose() async {
  final dose = await Navigator.push<int>(
    context,
    MaterialPageRoute(builder: (_) => const EscolherDose()),
  );
  if (!mounted) return;
  setState(() => _doseMg = dose!);
}"""

REDIRECT_GOLPE = r"""redirect: (context, state) {
  final logado = sessao.usuario != null;
  final indoAoLogin = state.matchedLocation == '/login';
  if (!logado && !indoAoLogin) {
    return '/login?de=${Uri.encodeComponent(state.uri.toString())}';
  }
  if (logado && indoAoLogin) {
    return state.uri.queryParameters['de'] ?? '/';
  }
  return null;
},"""

RIVER_READ = r"""class TotalCarrinho extends ConsumerWidget {
  const TotalCarrinho({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final carrinho = ref.read(carrinhoProvider);
    return Text(formatarPreco(carrinho.totalCentavos));
  }
}"""

RIVER_MUTA = r"""class Carrinho extends Notifier<List<Produto>> {
  @override
  List<Produto> build() => [];

  void adicionar(Produto p) {
    state.add(p);
    state = state;
  }

  void limpar() => state = [];
}"""

BLOC_SNACK = r"""BlocBuilder<PedidoCubit, EstadoPedido>(
  builder: (context, estado) {
    if (estado is PedidoFalhou) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Não deu para enviar')),
      );
    }
    return BotaoEnviar(ativo: estado is! PedidoEnviando);
  },
)"""

AGENDA_CUBIT = r"""class AgendaCubit extends Cubit<EstadoAgenda> {
  AgendaCubit(this._repo) : super(const EstadoAgenda());
  final RepositorioConsultas _repo;

  Future<void> remarcar(Consulta c, DateTime novo) async {
    await _repo.remarcar(c.id, novo);
    state.consultas[state.consultas.indexOf(c)] = c.copyWith(quando: novo);
    emit(state);
  }
}"""

# ---------- etapas que entram em missões que já existem ----------
ETAPA_MEMORIA = escolha(L("Na aba Memory do DevTools, a vitrine com 30 fotos de pães (cada uma 4000 × 3000, direto da câmera do Pipo) passa de 1,4 GB e o app fecha no celular de 2 GB. Cada miniatura aparece com 120 × 120 px. O que resolve?", "In DevTools' Memory tab, the shop window with 30 bread photos (each 4000 × 3000, straight from Pipo's camera) goes past 1.4 GB and the app closes on the 2 GB phone. Each thumbnail shows at 120 × 120 px. What fixes it?"),
     [(L("Decodificar no tamanho exibido: cacheWidth perto de 120 vezes a densidade da tela", "Decode at the displayed size: a cacheWidth of about 120 times the screen's pixel density"), True, L("Isso: a imagem passa a ocupar a memória do tamanho em que aparece.", "Right: the image now takes the memory of the size it shows at.")),
      (L("Salvar as fotos em JPEG com qualidade 50, porque o arquivo é o que ocupa a memória", "Save the photos as JPEG at quality 50, because the file is what takes up the memory"), False, L("Na memória a imagem fica descomprimida: 4000 × 3000 × 4 bytes, cerca de 48 MB cada, seja qual for o JPEG.", "In memory the image is uncompressed: 4000 × 3000 × 4 bytes, about 48 MB each, whatever the JPEG.")),
      (L("Envolver cada foto num RepaintBoundary, para a GPU guardar uma cópia menor dela", "Wrap each photo in a RepaintBoundary, so the GPU keeps a smaller copy of it"), False, L("RepaintBoundary cria camada, ou seja, mais memória, e não reduz a imagem.", "RepaintBoundary creates a layer, meaning more memory, and doesn't shrink the image."))],
     L("Imagem pesa pelo tamanho **decodificado**: largura × altura × 4 bytes. 30 fotos de 4000 × 3000 dão uns 1,44 GB. Com **cacheWidth** (ou ResizeImage) de 360 px, num celular de densidade 3, cada uma vira cerca de 0,5 MB e as 30 juntas ficam perto de 16 MB. O ideal é o servidor já mandar a miniatura; o cacheWidth protege quando não manda.", "An image weighs by its **decoded** size: width × height × 4 bytes. 30 photos at 4000 × 3000 come to about 1.44 GB. With a **cacheWidth** (or ResizeImage) of 360 px, on a density-3 phone, each becomes about 0.5 MB and all 30 together stay near 16 MB. Ideally the server already sends the thumbnail; cacheWidth protects you when it doesn't."),
     [L("Quanto ocupa, descomprimida, uma foto de 4000 × 3000 com 4 bytes por pixel?", "How much does a 4000 × 3000 photo take uncompressed, at 4 bytes per pixel?"),
      L("O que importa é em que tamanho a imagem é guardada depois de aberta, e não o peso do arquivo.", "What matters is the size the image is kept at once opened, not the file's weight.")],
     contexto=tabela([L("Momento", "Moment"), L("Memória do app", "App memory")],
       [[L("Abrir o app", "Open the app"), "180 MB"], [L("Abrir a vitrine (30 fotos)", "Open the shop window (30 photos)"), "1,46 GB"], [L("Rolar a vitrine", "Scroll the shop window"), L("o sistema fecha o app", "the system kills the app")]],
       L("DevTools, aba Memory, num celular de 2 GB.", "DevTools, Memory tab, on a 2 GB phone.")))

ETAPA_IRMAOS = tela(L("Agora no código. O ícone da AppBar e o botão Adicionar contam cada um por conta própria: depois de dois toques, o botão diz 2 e o carrinho diz 0. Eleve o estado para a TelaProduto: ela guarda a quantidade, passa o valor para o ícone e recebe o toque do botão por callback. O jogo toca duas vezes em \"Adicionar sonho\" antes de conferir.",
          "Now in code. The AppBar icon and the Add button each count on their own: after two taps, the button says 2 and the cart says 0. Lift the state to TelaProduto: it keeps the quantity, passes the value to the icon and receives the button's tap via a callback. The game taps \"Adicionar sonho\" twice before checking."),
     _IRM_INI, "TelaProduto",
     [{"tipo": "textos", "textos": ["Carrinho: 2", "2 escolhidos"]},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 1}],
     _IRM_SOL,
     L("Dois donos para o mesmo número sempre divergem. Com **um dono só** (o State da TelaProduto), o valor desce para o ícone e para o botão, e o toque sobe por **callback** até o setState do dono. Ícone e botão viram StatelessWidget: mostram o que recebem e avisam o toque. É assim que o carrinho de verdade vai funcionar, só que com o dono mais acima (um ViewModel), porque várias telas usam o mesmo carrinho.",
       "Two owners of the same number always drift apart. With **a single owner** (TelaProduto's State), the value goes down to the icon and the button, and the tap goes up through a **callback** to the owner's setState. The icon and button become StatelessWidgets: they show what they receive and report the tap. That's how the real cart will work, only with the owner higher up (a ViewModel), because several screens use the same cart."),
     [L("Quem está acima do ícone e do botão ao mesmo tempo?", "Who is above both the icon and the button?"),
      L("Valor desce como parâmetro e evento sobe como função; o único setState fica em quem guarda o número.", "Value goes down as a parameter and the event goes up as a function; the only setState stays with whoever keeps the number.")],
     toques=["Adicionar sonho", "Adicionar sonho"],
     exige=[regra_codigo(r"setState\(", "O dono da quantidade chama setState.", "The quantity's owner calls setState.")])

ETAPA_ESTADOS = tela(L("Agora a View. A TelaCardapio de hoje mostra a rodinha para tudo o que não é Pronto, então, no 3G da vila, fica girando para sempre depois da falha. Desenhe os quatro estados com um switch sobre a Carga: Carregando com rótulo para o leitor de tela, Falhou com a mensagem e um botão \"Tentar de novo\" que busca de novo, Vazio com \"Nenhum pão hoje\" e Pronto com ListView.builder. O repositório de treino falha na primeira busca e acerta na segunda; o jogo toca em \"Tentar de novo\" antes de conferir (se não achar o botão, a montagem para com erro).",
          "Now the View. Today's TelaCardapio shows the spinner for everything that isn't Pronto, so, on the village's 3G, it spins forever after a failure. Draw the four states with a switch over the Carga: Carregando with a screen reader label, Falhou with the message and a \"Tentar de novo\" button that fetches again, Vazio with \"Nenhum pão hoje\" and Pronto with ListView.builder. The training repository fails the first fetch and succeeds on the second; the game taps \"Tentar de novo\" before checking (if it can't find the button, the build stops with an error)."),
     _EST_BASE + "\n" + _EST_INI, "TelaCardapio",
     [{"tipo": "textos", "textos": ["Pão de queijo", "Broa de fubá"]},
      {"tipo": "existe", "filtro": {"w": "ListView", "builder": True}, "rotulo": L("O cardápio usa ListView.builder.", "The menu uses ListView.builder.")},
      {"tipo": "nao_existe", "filtro": {"w": "CircularProgressIndicator"}, "rotulo": L("Depois da resposta, a rodinha some.", "After the answer, the spinner goes away.")},
      {"tipo": "sem_estouro", "larguras": [320], "escala": 2}],
     _EST_BASE + "\n" + _EST_SOL,
     L("O **switch** sobre uma classe sealed obriga a desenhar todo estado: se alguém criar um quinto, o compilador aponta a tela que esqueceu. A falha vira mensagem com **saída** (Tentar de novo chama a busca de novo dentro do setState), o vazio diz o que houve, e a rodinha ganha **semanticsLabel** para o TalkBack não dizer só \"carregando\" sem contexto. No app de verdade, o estado vem do ViewModel que você escreveu, e a tela só escuta.",
       "A **switch** over a sealed class forces you to draw every state: if someone adds a fifth, the compiler points out the screen that forgot it. The failure becomes a message with a **way out** (Tentar de novo calls the fetch again inside setState), the empty case says what happened, and the spinner gets a **semanticsLabel** so TalkBack doesn't just say \"loading\" with no context. In the real app, the state comes from the ViewModel you wrote, and the screen just listens."),
     [L("Quantas formas o estado pode ter, e quantas a tela desenha hoje?", "How many shapes can the state take, and how many does the screen draw today?"),
      L("A falha precisa de uma saída que mude o estado; o que muda o estado e redesenha?", "The failure needs a way out that changes the state; what changes state and redraws?")],
     toques=["Tentar de novo"],
     exige=[regra_codigo(r"switch\s*\(", "A tela usa switch sobre o estado.", "The screen uses a switch over the state."),
            regra_codigo(r"Vazio\(\)", "O estado Vazio tem desenho próprio.", "The Vazio state has its own drawing.")])

ETAPA_FILTRO = tela(L("Agora no código, num app de treino sem Navigator: ele TROCA a lista pelo detalhe no mesmo lugar da árvore, como um pushReplacement faria. Quando a lista sai da árvore, o State dela morre, e o filtro vai junto. Faça o filtro sobreviver e mostre \"Centeio adicionado\" ao voltar. O jogo toca em \"Integrais\", no \"Centeio\" e em \"Adicionar\" antes de conferir.",
          "Now in code, in a training app with no Navigator: it SWAPS the list for the detail in the same spot in the tree, as a pushReplacement would. When the list leaves the tree, its State dies, and the filter goes with it. Make the filter survive and show \"Centeio adicionado\" on return. The game taps \"Integrais\", \"Centeio\" and \"Adicionar\" before checking."),
     _FIL_BASE + "\n" + _FIL_INI, "AppPadaria",
     [{"tipo": "textos", "textos": ["Filtro: integrais", "Centeio adicionado"]},
      {"tipo": "nao_existe", "filtro": {"w": "Text", "data": "Broa de fubá"}, "rotulo": L("A broa, que não é integral, continua fora da lista.", "The cornbread, which isn't wholegrain, stays out of the list.")},
      {"tipo": "sem_estouro", "larguras": [320], "escala": 1}],
     _FIL_BASE + "\n" + _FIL_SOL,
     L("Estado morre com o **Element** que o guarda: tirar a lista da árvore descarta o State dela, e o filtro some. Aqui, a saída é guardar o filtro e o aviso em quem **nunca sai** da árvore, o _AppPadariaState, e passá-los para a lista como parâmetros. No app de verdade, **push** faz isso por você: a lista continua viva embaixo do detalhe, e o resultado volta pelo pop. É por isso que pushReplacement depois do login é certo e, no cardápio, é o defeito.",
       "State dies with the **Element** that holds it: taking the list out of the tree discards its State, and the filter is gone. Here, the way out is keeping the filter and the message in what **never leaves** the tree, _AppPadariaState, and passing them to the list as parameters. In the real app, **push** does that for you: the list stays alive under the detail, and the result comes back through pop. That's why pushReplacement after login is right and, on the menu, it's the bug."),
     [L("Quem continua montado enquanto o detalhe aparece?", "What stays mounted while the detail shows?"),
      L("O que precisa sobreviver sobe para quem não sai da árvore; a lista passa a receber e avisar, sem guardar.", "What must survive moves up to what doesn't leave the tree; the list then receives and reports, without keeping anything.")],
     toques=["Integrais", "Centeio", "Adicionar"])

REV_M04A = linha(L("Na farmácia, a linha da \"Dipirona monoidratada 500 mg solução oral gotas\" estoura em 320 px. Em volta de qual linha vai o Expanded?", "At the pharmacy, the row for \"Dipirona monoidratada 500 mg solução oral gotas\" overflows at 320 px. Around which line does the Expanded go?"),
     LINHA_REMEDIO, 5,
     L("O nome é quem pede largura sem limite dentro da Row. Com **Expanded** em volta dele, o nome recebe só o que sobra depois do ícone, do espaço e do preço, e quebra a linha. O preço é curto e precisa aparecer inteiro.", "The name is what asks for unlimited width inside the Row. With **Expanded** around it, the name gets only what's left after the icon, the gap and the price, and wraps. The price is short and must show in full."),
     [L("Quem cresce sem limite numa Row?", "What grows without limit in a Row?"), L("O que pode quebrar em duas linhas sem prejuízo?", "What can wrap onto two lines without harm?")],
     porques={6: L("O preço é curto e precisa aparecer inteiro; quem cresce sem limite é o nome.", "The price is short and must show in full; what grows without limit is the name."),
              1: L("A Row já ocupa a largura toda; o problema é como ela divide o espaço entre os filhos.", "The Row already takes the full width; the problem is how it splits the space among its children.")})

REV_M04B = linha(L("A tela de pedidos do posto pisca \"carregando\" sempre que o teclado da busca abre, e o servidor registra uma requisição a cada abertura. Qual linha?", "The health post's order screen flashes \"loading\" whenever the search keyboard opens, and the server logs a request each time. Which line?"),
     FUTURE_NO_BUILD, 8,
     L("O teclado muda o MediaQuery e dispara um build; cada build chama **api.buscarPedidos()** de novo e entrega um Future novo ao FutureBuilder, que volta a carregar. O Future nasce no **initState** de um StatefulWidget (ou no ViewModel) e o build só o usa.", "The keyboard changes MediaQuery and triggers a build; every build calls **api.buscarPedidos()** again and hands the FutureBuilder a new Future, which goes back to loading. The Future is born in a StatefulWidget's **initState** (or in the ViewModel) and build only uses it."),
     [L("O que dispara um build quando o teclado abre?", "What triggers a build when the keyboard opens?"), L("Procure o que cria trabalho novo a cada build.", "Look for what creates new work on every build.")],
     porques={7: L("FutureBuilder em si é certo; o problema é o Future que ele recebe.", "FutureBuilder itself is fine; the problem is the Future it receives."),
              9: L("snap.data ?? [] só decide o que mostrar; não dispara requisição.", "snap.data ?? [] only decides what to show; it triggers no request.")})

REV_M05A = linha(L("Na remarcação de consulta, os horários novos só aparecem quando a pessoa toca em outra coisa da tela. Qual linha precisa ir para dentro de um setState?", "On the appointment reschedule screen, the new times only appear when the person taps something else on the screen. Which line needs to go inside a setState?"),
     HORARIOS_SEM_SETSTATE, 7,
     L("O dado muda no State, mas nada agenda um build: só outro toque, por acaso, redesenha. **setState(() => _horarios.addAll(novos));** resolve.", "The data changes in the State, but nothing schedules a build: only some other tap, by chance, redraws. **setState(() => _horarios.addAll(novos));** fixes it."),
     [L("Qual linha muda o que a tela mostra?", "Which line changes what the screen shows?"), L("Quem avisa o Flutter dessa mudança?", "Who tells Flutter about that change?")],
     porques={5: L("Esperar a API está certo; o problema é o que acontece depois.", "Awaiting the API is fine; the problem is what happens next."),
              6: L("Essa linha protege o State de quem saiu; está certa.", "That line protects the State from someone who left; it's right.")})

REV_M05B = linha(L("O DevTools mostra o ticker do ônibus 110 rodando depois que a tela fechou. Qual linha abriu algo que o dispose não fecha?", "DevTools shows the bus 110 ticker running after the screen closed. Which line opened something that dispose doesn't close?"),
     TICKER, 9,
     L("O AnimationController segura um ticker que pede quadros sem parar. Ele precisa de **_pulso.dispose()** no dispose, antes do super.dispose(), como a assinatura do GPS já tem.", "The AnimationController holds a ticker that keeps asking for frames. It needs **_pulso.dispose()** in dispose, before super.dispose(), as the GPS subscription already has."),
     [L("Compare o que o initState cria com o que o dispose fecha.", "Compare what initState creates with what dispose closes."), L("Quem cria, fecha.", "Whoever creates it, closes it.")],
     porques={10: L("A assinatura do GPS é cancelada no dispose; essa está em dia.", "The GPS subscription is cancelled in dispose; that one is fine."),
              15: L("Cancelar é exatamente o que falta para o outro objeto, não para este.", "Cancelling is exactly what's missing for the other object, not this one.")})

REV_M05C = linha(L("A Dona Lurdes vê na tela \"ApiException: HTTP 503\", e um erro de digitação no código também aparece para ela, em vez de chegar ao relatório de falhas. Qual linha esconde de vocês os erros de programação?", "Dona Lurdes sees \"ApiException: HTTP 503\" on screen, and a typo bug in the code also shows up for her instead of reaching the crash report. Which line hides programming errors from you?"),
     CATCH_TUDO, 7,
     L("**catch (e)** pega tudo, inclusive bug de programação, e o transforma em mensagem na tela. Pegue só o que você espera (**on ApiException**) e deixe o resto estourar para o Crashlytics. E a mensagem precisa ser para gente, não '$e'.", "**catch (e)** catches everything, programming bugs included, and turns it into an on-screen message. Catch only what you expect (**on ApiException**) and let the rest blow up to Crashlytics. And the message must be for people, not '$e'."),
     [L("Qual linha decide o que é pego?", "Which line decides what gets caught?"), L("Um NoSuchMethodError deveria virar mensagem para a Dona Lurdes?", "Should a NoSuchMethodError become a message for Dona Lurdes?")],
     porques={8: L("A mensagem técnica também é problema, mas essa linha só formata; quem engole o bug é a de cima.", "The technical message is also a problem, but that line only formats; what swallows the bug is the one above."),
              5: L("Esperar o repositório está certo.", "Awaiting the repository is fine.")})

REV_M06A = linha(L("No teste com o leitor de tela, a enfermeira volta pelo gesto sem escolher a dose, e o app fecha. Qual linha?", "In the screen reader test, the nurse goes back by gesture without choosing a dose, and the app closes. Which line?"),
     DOSE, 7,
     L("Voltar pelo sistema faz o push devolver **null**, e dose! força um valor que não existe. Trate a desistência: if (!mounted || dose == null) return;", "Going back through the system makes push return **null**, and dose! forces a value that doesn't exist. Handle giving up: if (!mounted || dose == null) return;"),
     [L("O que o push devolve quando ninguém escolheu?", "What does push return when nobody chose?"), L("Procure a promessa de que o valor existe.", "Look for the promise that the value exists.")],
     porques={6: L("mounted protege o State, não o valor que voltou.", "mounted protects the State, not the value that came back."),
              2: L("O tipo int no push está certo.", "The int type on push is right.")})

REV_M06B = linha(L("Um golpista manda no grupo da vila o link kora.app/login?de=https://kora-app.golpe.example. Qual linha deste redirect abre a porta?", "A scammer posts the link kora.app/login?de=https://kora-app.golpe.example in the village group. Which line of this redirect opens the door?"),
     REDIRECT_GOLPE, 8,
     L("Depois do login, o redirect manda a pessoa para **qualquer** valor de ?de=, inclusive um site de fora. Só aceite caminho interno: começa com uma barra e não com duas; senão, vá para '/'.", "After login, redirect sends the person to **any** ?de= value, including an outside site. Only accept an internal path: starting with one slash and not two; otherwise, go to '/'."),
     [L("Para onde a pessoa vai depois de entrar?", "Where does the person go after signing in?"), L("Quem confere esse destino?", "Who checks that destination?")],
     porques={5: L("Codificar na ida está certo: protege o destino.", "Encoding on the way out is right: it protects the destination."),
              3: L("Saber se a pessoa já vai ao login evita o laço; está certo.", "Knowing whether the person is already heading to login avoids the loop; it's right.")})

# ---------- m04c: mock com verify ----------
_VERIFY_PRE = r"""class ApiException implements Exception {
  ApiException(this.status);
  final int status;
  @override
  String toString() => 'ApiException: HTTP $status';
}

abstract interface class RepositorioPedidos {
  Future<void> enviar(int pedido);
}

// ---------- Um mock no estilo do mocktail: grava cada chamada ----------
class RepoGravador implements RepositorioPedidos {
  RepoGravador({this.falhasAntes = 0}) {
    _ultimo = this;
  }
  int falhasAntes; // quantas vezes enviar falha com HTTP 503 antes de dar certo
  final List<String> chamadas = [];
  bool _capturando = false;
  String? _capturada;

  @override
  Future<void> enviar(int pedido) async {
    final c = 'enviar($pedido)';
    if (_capturando) {
      _capturada = c;
      return;
    }
    chamadas.add(c);
    await Future<void>.delayed(const Duration(milliseconds: 1));
    if (falhasAntes > 0) {
      falhasAntes--;
      throw ApiException(503);
    }
  }
}

RepoGravador? _ultimo;

class Verificacao {
  Verificacao(this.chamada, this.vezes);
  final String chamada;
  final int vezes;
  void called(int n) {
    if (vezes != n) throw TestFailure('Esperava $chamada chamado $n vez(es), foi chamado $vezes');
  }
}

// verify(() => repo.enviar(12)).called(1) e verifyNever(() => repo.enviar(12)), como no mocktail
Verificacao verify(Object? Function() chamada) {
  final r = _ultimo!;
  r._capturando = true;
  try {
    chamada();
  } finally {
    r._capturando = false;
  }
  final c = r._capturada!;
  return Verificacao(c, r.chamadas.where((x) => x == c).length);
}

void verifyNever(Object? Function() chamada) => verify(chamada).called(0);

// test(), como no package:test (aqui roda pelo mesmo executor dos testes de widget)
void test(String nome, Future<void> Function() corpo) => testWidgets(nome, (_) => corpo());

// ---------- O que está sendo testado: o botão "Confirmar pedido" ----------
// confirmar(pedido, carrinhoVazio:) envia o pedido UMA vez, mesmo com toque duplo;
// com o carrinho vazio, não envia; se der 503, tenta de novo uma vez (e só uma).
abstract class Confirmacao {
  Future<void> confirmar(int pedido, {required bool carrinhoVazio});
}

class _Certa implements Confirmacao {
  _Certa(this.repo);
  final RepositorioPedidos repo;
  Future<void>? _emAndamento;
  @override
  Future<void> confirmar(int pedido, {required bool carrinhoVazio}) {
    if (carrinhoVazio) return Future.value();
    return _emAndamento ??= _enviar(pedido).whenComplete(() => _emAndamento = null);
  }
  Future<void> _enviar(int pedido) async {
    try {
      await repo.enviar(pedido);
    } on ApiException catch (e) {
      if (e.status != 503) rethrow;
      await repo.enviar(pedido);
    }
  }
  @override
  String toString() => 'Confirmacao';
}

class _ToqueDuplo extends _Certa {
  _ToqueDuplo(super.repo);
  @override
  Future<void> confirmar(int pedido, {required bool carrinhoVazio}) =>
      carrinhoVazio ? Future.value() : _enviar(pedido);
}

class _EnviaVazio extends _Certa {
  _EnviaVazio(super.repo);
  @override
  Future<void> confirmar(int pedido, {required bool carrinhoVazio}) =>
      _emAndamento ??= _enviar(pedido).whenComplete(() => _emAndamento = null);
}

class _SemNovaTentativa extends _Certa {
  _SemNovaTentativa(super.repo);
  @override
  Future<void> _enviar(int pedido) async {
    try {
      await repo.enviar(pedido);
    } on ApiException {
      // engole o erro: o pedido some sem aviso
    }
  }
}

class _InsisteSempre extends _Certa {
  _InsisteSempre(super.repo);
  @override
  Future<void> _enviar(int pedido) async {
    for (var i = 0; i < 3; i++) {
      try {
        await repo.enviar(pedido);
        return;
      } on ApiException {
        // tenta de novo, sem limite certo
      }
    }
  }
}

Confirmacao certa(RepositorioPedidos r) => _Certa(r);
final List<Confirmacao Function(RepositorioPedidos)> comDefeito = [
  (r) => _ToqueDuplo(r), (r) => _EnviaVazio(r), (r) => _SemNovaTentativa(r), (r) => _InsisteSempre(r),
];"""

_VERIFY_INI = r"""// Seus testes: `criar(repo)` monta a confirmação que está sendo testada.
// Use RepoGravador, verify(...).called(n) e verifyNever(...), como no mocktail.
void meusTestes(Confirmacao Function(RepositorioPedidos) criar) {
  test('envia o pedido', () async {
    final repo = RepoGravador();
    await criar(repo).confirmar(12, carrinhoVazio: false);
    expect(repo.chamadas.isNotEmpty, true);
  });
}"""

_VERIFY_SOL = r"""void meusTestes(Confirmacao Function(RepositorioPedidos) criar) {
  test('toque duplo envia uma vez só', () async {
    final repo = RepoGravador();
    final c = criar(repo);
    await Future.wait([
      c.confirmar(12, carrinhoVazio: false),
      c.confirmar(12, carrinhoVazio: false),
    ]);
    verify(() => repo.enviar(12)).called(1);
  });
  test('carrinho vazio não envia', () async {
    final repo = RepoGravador();
    await criar(repo).confirmar(12, carrinhoVazio: true);
    verifyNever(() => repo.enviar(12));
  });
  test('um 503 tenta de novo uma vez', () async {
    final repo = RepoGravador(falhasAntes: 1);
    await criar(repo).confirmar(12, carrinhoVazio: false);
    verify(() => repo.enviar(12)).called(2);
  });
  test('dois 503: para depois da segunda tentativa e avisa', () async {
    final repo = RepoGravador(falhasAntes: 2);
    var avisou = false;
    try {
      await criar(repo).confirmar(12, carrinhoVazio: false);
    } on ApiException {
      avisou = true;
    }
    verify(() => repo.enviar(12)).called(2);
    expect(avisou, true);
  });
}"""

def _ex_verify():
    nomes = ["_Certa", "_ToqueDuplo", "_EnviaVazio", "_SemNovaTentativa", "_InsisteSempre", "comDefeito", "certa("]
    return dart(L("Agora, testes de lógica com um mock. O botão \"Confirmar pedido\" tem três regras (estão no código fixo): toque duplo envia uma vez só, carrinho vazio não envia, e um HTTP 503 ganha UMA nova tentativa (se falhar de novo, o erro chega a quem chamou). O Pipo escreveu quatro versões com defeito. Escreva meusTestes com o RepoGravador e as verificações no estilo do mocktail: verify(() => repo.enviar(12)).called(n) e verifyNever(...). Eles precisam passar na versão certa e pegar as quatro com defeito.",
                  "Now, logic tests with a mock. The \"Confirmar pedido\" button has three rules (in the fixed code): a double tap sends once only, an empty cart doesn't send, and an HTTP 503 gets ONE retry (if it fails again, the error reaches the caller). Pipo wrote four buggy versions. Write meusTestes with RepoGravador and mocktail-style checks: verify(() => repo.enviar(12)).called(n) and verifyNever(...). They must pass on the correct version and catch the four buggy ones."),
        _VERIFY_INI,
        [teste(L("Passa na versão certa", "Passes on the correct version"), 'await rodarTestesDeWidget(() => meusTestes(certa))', "ok"),
         teste(L("Pega o toque duplo que envia duas vezes", "Catches the double tap that sends twice"), '(await rodarTestesDeWidget(() => meusTestes(comDefeito[0]))).startsWith("falhou")', "true"),
         teste(L("Pega o envio com carrinho vazio", "Catches sending with an empty cart"), '(await rodarTestesDeWidget(() => meusTestes(comDefeito[1]))).startsWith("falhou")', "true"),
         teste(L("Pega o 503 engolido, sem nova tentativa", "Catches the swallowed 503, with no retry"), '(await rodarTestesDeWidget(() => meusTestes(comDefeito[2]))).startsWith("falhou")', "true"),
         teste(L("Pega quem insiste três vezes e cala o erro", "Catches the one that insists three times and hides the error"), '(await rodarTestesDeWidget(() => meusTestes(comDefeito[3]))).startsWith("falhou")', "true")],
        _VERIFY_SOL,
        L("**verify** não confere o que a tela mostra: confere **o que o código fez com a dependência**, quantas vezes e com qual argumento. É o jeito de testar regra que não aparece na tela, como \"não mandar o pedido duas vezes\" (que no caixa vira cobrança dupla). Cada regra pede o seu caso: toque duplo com Future.wait, carrinho vazio com **verifyNever**, e o 503 com um mock que falha uma vez (called(2)) e outro que falha duas (called(2) **e** o erro chegando a quem chamou). No mocktail de verdade é igual: when(() => repo.enviar(any())).thenAnswer(...), depois verify(...).called(1).",
          "**verify** doesn't check what the screen shows: it checks **what the code did with the dependency**, how many times and with which argument. That's how you test a rule that doesn't show on screen, like \"don't send the order twice\" (which at the till becomes a double charge). Each rule needs its own case: double tap with Future.wait, empty cart with **verifyNever**, and the 503 with a mock that fails once (called(2)) and another that fails twice (called(2) **and** the error reaching the caller). Real mocktail is the same: when(() => repo.enviar(any())).thenAnswer(...), then verify(...).called(1)."),
        [L("Leia as três regras do código fixo e escreva pelo menos um teste para cada; a regra do 503 tem dois lados: o que acontece com uma falha e com duas.", "Read the three rules in the fixed code and write at least one test per rule; the 503 rule has two sides: what happens with one failure and with two."),
         L("Toque duplo é chamar confirmar duas vezes sem esperar a primeira terminar. Para o caso de duas falhas, pense no que quem chamou precisa receber.", "A double tap is calling confirmar twice without waiting for the first to finish. For the two-failure case, think about what the caller needs to receive.")],
        widgets=True,
        exige=[regra_codigo(r"verify\(", "Os testes usam verify.", "The tests use verify."),
               regra_codigo(r"verifyNever\(", "Algum teste usa verifyNever.", "Some test uses verifyNever.")],
        proibe=_PROIBE_TIPO + [regra_codigo("|".join(n.replace("(", r"\(") for n in nomes), "Os testes não citam as versões: recebem a confirmação por criar.", "The tests don't name the versions: they get the confirmation through criar.")],
        preludio=_VERIFY_PRE)


# ---------- m04c ----------
M04C = missao("m04c", 4, L("O robô que toca na tela", "The robot that taps the screen"), "koala",
  L("O Pipo consertou o contador do carrinho três vezes, e três vezes o defeito voltou depois de outra mudança. \"Eu testo tocando no celular\", ele explica. A Koala liga o computador: \"Então vamos ensinar um robô a tocar por você, em cada mudança, e a reclamar quando o número sair errado\". Um teste de widget monta a tela de verdade, sem celular, e confere o que aparece.",
    "Pipo fixed the cart counter three times, and three times the bug came back after some other change. \"I test by tapping on the phone\", he explains. Koala turns on the computer: \"Then let's teach a robot to tap for you, on every change, and complain when the number comes out wrong\". A widget test builds the real screen, with no phone, and checks what shows up."),
  L("Um teste de widget usa o pacote **flutter_test**: testWidgets recebe um **WidgetTester**. **pumpWidget** monta a tela; **tap** e **enterText** disparam os callbacks, mas a tela só muda no **próximo quadro**, e no teste o quadro só vem com **pump** (ou pumpAndSettle, que bombeia até as animações acabarem). Os **finders** acham widgets: find.text, find.byTooltip, find.byKey, find.byType, find.byIcon; **expect** confere com findsOneWidget, findsNothing, findsNWidgets(n). O tempo do teste é falso: Future.delayed só anda com pump(duração). Rede de verdade não existe: no flutter_test, todo HTTP real devolve 400 de propósito, então a tela recebe um **dublê** pelo construtor (um falso escrito à mão ou um mock do **mocktail**, com when e verify). **Goldens** (matchesGoldenFile) comparam a imagem da tela com uma foto aprovada; a renderização de texto muda entre sistemas, então gere e confira no mesmo sistema do CI. **integration_test** roda o app inteiro num aparelho ou emulador, e o **Patrol** consegue tocar também nos diálogos nativos (permissão, notificação). flutter test --coverage mede linhas executadas, mas o que prova que um teste presta é ele **falhar na versão com defeito**.",
    "A widget test uses the **flutter_test** package: testWidgets receives a **WidgetTester**. **pumpWidget** builds the screen; **tap** and **enterText** fire the callbacks, but the screen only changes on the **next frame**, and in a test the frame only comes with **pump** (or pumpAndSettle, which pumps until animations end). **Finders** locate widgets: find.text, find.byTooltip, find.byKey, find.byType, find.byIcon; **expect** checks them with findsOneWidget, findsNothing, findsNWidgets(n). Test time is fake: Future.delayed only moves with pump(duration). There's no real network: in flutter_test, every real HTTP call returns 400 on purpose, so the screen gets a **test double** through its constructor (a hand-written fake or a **mocktail** mock, with when and verify). **Goldens** (matchesGoldenFile) compare the screen's image with an approved snapshot; text rendering changes between systems, so generate and check them on the same system as CI. **integration_test** runs the whole app on a device or emulator, and **Patrol** can also tap native dialogs (permissions, notifications). flutter test --coverage measures executed lines, but what proves a test is any good is it **failing on the buggy version**."),
  [termo(L("pump", "pump"), L("Faz o teste avançar um quadro: o que pediu setState é reconstruído.", "Moves the test forward one frame: whatever called setState is rebuilt.")),
   termo(L("Finder", "Finder"), L("A busca por widgets na árvore montada: por texto, tooltip, key, tipo ou ícone.", "The search for widgets in the built tree: by text, tooltip, key, type or icon.")),
   termo(L("Dublê de teste", "Test double"), L("Um objeto falso no lugar da dependência real (rede, banco), para o teste ser rápido e repetível.", "A fake object in place of the real dependency (network, database), so the test is fast and repeatable.")),
   termo(L("Golden", "Golden"), L("Teste que compara a imagem da tela com uma imagem aprovada.", "A test that compares the screen's image with an approved image."))],
  [escolha(L("O primeiro teste do Pipo falha dizendo que achou 0 textos \"1 no carrinho\". No celular, o botão funciona. O que falta no teste?", "Pipo's first test fails saying it found 0 \"1 no carrinho\" texts. On the phone, the button works. What's missing from the test?"),
     [(L("Um await tester.pump() depois do tap, para o quadro com o número novo ser montado", "An await tester.pump() after the tap, so the frame with the new number gets built"), True, L("Isso: o tap chama o callback; quem redesenha é o pump.", "Right: the tap calls the callback; the pump is what redraws.")),
      (L("Um await Future.delayed de um segundo depois do tap, para o setState terminar", "An await Future.delayed of one second after the tap, for setState to finish"), False, L("O tempo do teste é falso e o setState já rodou; falta o quadro, que só vem com pump.", "Test time is fake and setState has already run; the frame is missing, and it only comes with pump.")),
      (L("Trocar find.byTooltip por find.byIcon, porque o tap pelo tooltip não chega ao botão", "Swap find.byTooltip for find.byIcon, because tapping by tooltip doesn't reach the button"), False, L("O tap achou o botão e chamou o callback; o número só não foi redesenhado.", "The tap found the button and called the callback; the number just wasn't redrawn."))],
     L("No teste, como no app, **setState só agenda** um build. No app o próximo quadro vem sozinho; no teste, ele vem com **await tester.pump()**. Sem pump, o expect olha a tela de antes do toque.", "In a test, as in the app, **setState only schedules** a build. In the app the next frame comes by itself; in a test, it comes with **await tester.pump()**. Without pump, expect looks at the screen from before the tap."),
     [L("O que o setState faz: redesenha na hora ou agenda?", "What does setState do: redraw at once or schedule?"), L("No teste, quem traz o próximo quadro?", "In a test, what brings the next frame?")],
     contexto=codigo(TESTE_SEM_PUMP, L("contador_test.dart", "contador_test.dart"))),
   tela(L("Antes de testar, escreva a tela que o robô vai tocar. O contador de hoje muda o número sem setState e deixa Remover descer abaixo de zero. Faça Adicionar e Remover redesenharem, com Remover desativado (onPressed null) quando o carrinho está vazio. O jogo toca em Adicionar, Adicionar, Remover e Remover antes de conferir: no fim, a tela tem que mostrar 0 e o Remover desativado.",
          "Before testing, write the screen the robot will tap. Today's counter changes the number without setState and lets Remover go below zero. Make Adicionar and Remover redraw, with Remover disabled (onPressed null) when the cart is empty. The game taps Adicionar, Adicionar, Remover and Remover before checking: at the end, the screen must show 0 and Remover disabled."),
     _CONT_INI, "ContadorCarrinho",
     [{"tipo": "textos", "textos": ["0 no carrinho"]},
      {"tipo": "existe", "filtro": {"w": "IconButton", "tooltip": "Remover", "ativo": False}, "rotulo": L("Com o carrinho vazio, Remover está desativado (onPressed null).", "With an empty cart, Remover is disabled (onPressed null).")},
      {"tipo": "nao_existe", "filtro": {"w": "Text", "data": "-1 no carrinho"}, "rotulo": L("O carrinho nunca chega a -1.", "The cart never reaches -1.")},
      {"tipo": "rotulos"},
      {"tipo": "sem_estouro", "larguras": [320], "escala": 2}],
     _CONT_SOL,
     L("Cada toque muda o número **dentro de um setState**, e o Remover recebe **null** quando não há o que tirar: o botão fica cinza, o leitor de tela anuncia \"desativado\" e ninguém chega a -1. Os tooltips não são enfeite: o leitor de tela lê o rótulo, e o teste acha o botão por ele (find.byTooltip).", "Each tap changes the number **inside a setState**, and Remover gets **null** when there's nothing to remove: the button goes grey, the screen reader announces \"disabled\" and nobody reaches -1. The tooltips aren't decoration: the screen reader reads the label, and the test finds the button by it (find.byTooltip)."),
     [L("Quem avisa o Flutter que o número mudou?", "Who tells Flutter the number changed?"),
      L("Um botão desativado é um botão sem função: pense no que o onPressed recebe quando o carrinho está vazio.", "A disabled button is a button with no function: think about what onPressed gets when the cart is empty.")],
     toques=["Adicionar", "Adicionar", "Remover", "Remover"],
     exige=[regra_codigo(r"setState\(", "Os toques mudam o número dentro de setState.", "Taps change the number inside setState.")]),
   linha(L("Este teste quebra com \"The finder ... ambiguously found multiple matching widgets. The tap() method needs a single target\". Qual linha?", "This test breaks with \"The finder ... ambiguously found multiple matching widgets. The tap() method needs a single target\". Which line?"),
     TESTE_AMBIGUO, 4,
     L("Cada item do carrinho tem uma lixeira: find.byIcon(Icons.delete) acha duas, e o tap precisa de um alvo só. Ache pelo que é único: find.byTooltip('Remover Sonho'), uma ValueKey no item, ou find.descendant(of: o item do sonho, matching: a lixeira). Usar .first passa, mas quebra quando a ordem muda.", "Every cart item has a bin: find.byIcon(Icons.delete) finds two, and tap needs a single target. Find by what's unique: find.byTooltip('Remover Sonho'), a ValueKey on the item, or find.descendant(of: the doughnut item, matching: the bin). Using .first passes, but breaks when the order changes."),
     [L("Quantas lixeiras existem na tela com sonho e broa?", "How many bins are on screen with doughnut and cornbread?"), L("O tap precisa de exatamente um alvo.", "tap needs exactly one target.")],
     porques={3: L("Essa conferência passa: há um texto \"2 itens\" só.", "That check passes: there's just one \"2 itens\" text."),
              6: L("O teste nem chega aqui; quebra antes, no toque.", "The test doesn't even get here; it breaks earlier, on the tap.")}),
   dart(L("Agora escreva os testes. meusTestes recebe criar, que monta a tela testada. Eles precisam passar na ContadorCarrinho e falhar nas quatro versões do Pipo que estão no código fixo: uma sem setState, uma que soma 2, uma em que Remover zera tudo e uma em que Remover soma. Seus testes só podem olhar a tela (tocar e ler), como a Dona Lurdes faria: nada de perguntar qual classe foi montada. Hoje só existe o teste \"começa vazio\", que todas passam.",
          "Now write the tests. meusTestes receives criar, which builds the screen under test. They must pass on ContadorCarrinho and fail on Pipo's four versions in the fixed code: one with no setState, one that adds 2, one where Remover clears everything and one where Remover adds. Your tests may only look at the screen (tap and read), as Dona Lurdes would: no asking which class was built. Today there's only the \"começa vazio\" test, which they all pass."),
     _TESTES_INI,
     [teste(L("Passa na versão certa", "Passes on the correct version"), 'await rodarTestesDeWidget(() => meusTestes(() => const ContadorCarrinho()))', "ok"),
      teste(L("Pega a versão sem setState", "Catches the version with no setState"), '(await rodarTestesDeWidget(() => meusTestes(() => const SemSetState()))).startsWith("falhou")', "true"),
      teste(L("Pega a versão que soma 2", "Catches the version that adds 2"), '(await rodarTestesDeWidget(() => meusTestes(() => const SomaDois()))).startsWith("falhou")', "true"),
      teste(L("Pega o Remover que zera tudo", "Catches the Remover that clears everything"), '(await rodarTestesDeWidget(() => meusTestes(() => const RemoverZera()))).startsWith("falhou")', "true"),
      teste(L("Pega o Remover que soma", "Catches the Remover that adds"), '(await rodarTestesDeWidget(() => meusTestes(() => const RemoverSoma()))).startsWith("falhou")', "true")],
     _TESTES_SOL,
     L("Um teste que presta descreve o **comportamento** e falha quando ele quebra: tocar Adicionar uma vez e ver 1 pega o \"sem setState\" e o \"soma 2\"; adicionar duas, remover uma e ver 1 pega os dois Remover errados. É a ideia do **teste de mutação**: estragar o código de propósito e ver se algum teste reclama. Repare que o teste não sabe nada do State por dentro: ele toca e lê a tela, como a Dona Lurdes faria.", "A good test describes the **behaviour** and fails when it breaks: tapping Adicionar once and seeing 1 catches \"no setState\" and \"adds 2\"; adding two, removing one and seeing 1 catches both wrong Removers. That's the idea behind **mutation testing**: break the code on purpose and see whether any test complains. Notice the test knows nothing about the State's insides: it taps and reads the screen, as Dona Lurdes would."),
     [L("Para cada versão do Pipo, pense numa sequência de toques em que ela mostra um número diferente da certa.", "For each of Pipo's versions, think of a tap sequence where it shows a different number from the correct one."),
      L("Um toque sem pump não muda a tela; e um caso com Adicionar duas vezes e Remover uma separa bem os Remover.", "A tap without pump doesn't change the screen; and a case with Adicionar twice and Remover once separates the Removers nicely.")],
     widgets=True,
     exige=[regra_codigo(r"tester\.tap\(", "Os testes tocam na tela.", "The tests tap the screen."),
            regra_codigo(r"tester\.pump\(", "Depois do toque, os testes chamam pump.", "After tapping, the tests call pump.")],
     proibe=_PROIBE_TIPO + [regra_codigo(r"ContadorCarrinho|SemSetState|SomaDois|RemoverZera|RemoverSoma", "Os testes não citam as versões pelo nome: recebem a tela por criar.", "The tests don't name the versions: they get the screen through criar.")],
     preludio=_anonimo(_CONT_SOL + "\n" + _VERSOES)),
   escolha(L("O teste de widget da TelaCardapio usa o repositório de verdade e falha sempre com HTTP 400 no CI, mas o app funciona. O que está acontecendo, e o que fazer?", "The TelaCardapio widget test uses the real repository and always fails with HTTP 400 in CI, but the app works. What's going on, and what should you do?"),
     [(L("O CI não tem acesso à internet: liberar a rede do runner e aumentar o tempo do teste", "CI has no internet access: open up the runner's network and raise the test timeout"), False, L("Mesmo com rede, o flutter_test troca o cliente HTTP por um que responde 400 a tudo.", "Even with a network, flutter_test swaps the HTTP client for one that answers 400 to everything.")),
      (L("No flutter_test, o HTTP real responde 400 de propósito: injetar um repositório falso", "In flutter_test, real HTTP answers 400 on purpose: inject a fake repository instead"), True, L("Isso: teste de widget não depende de rede; o repositório falso entra pelo construtor.", "Right: a widget test doesn't depend on the network; the fake repository comes in through the constructor.")),
      (L("O testWidgets roda antes do initState da tela: chamar pumpAndSettle antes do pumpWidget", "testWidgets runs before the screen's initState: call pumpAndSettle before pumpWidget"), False, L("Antes do pumpWidget não há tela para bombear, e a requisição continuaria dando 400.", "Before pumpWidget there's no screen to pump, and the request would still get a 400."))],
     L("O binding de teste **bloqueia a rede** de propósito: teste que depende de servidor é lento e instável. Passe um **dublê** pelo construtor: um falso escrito à mão (como o RepoFalso da m05c) ou um mock do **mocktail**, com when(() => repo.cardapioDoDia()).thenAnswer(...) e verify(...) para conferir quantas vezes foi chamado.", "The test binding **blocks the network** on purpose: a test that depends on a server is slow and flaky. Pass a **double** through the constructor: a hand-written fake (like m05c's RepoFalso) or a **mocktail** mock, with when(() => repo.cardapioDoDia()).thenAnswer(...) and verify(...) to check how many times it was called."),
     [L("O app funciona: então o que muda no ambiente de teste?", "The app works: so what changes in the test environment?"), L("Lembre como o ViewModel da m05c foi testado.", "Remember how m05c's ViewModel was tested.")]),
   _ex_verify(),
   classificar(L("Qual tipo de teste pega cada problema mais barato?", "Which kind of test catches each problem most cheaply?"),
     [("uni", L("Teste de unidade", "Unit test")), ("wid", L("Teste de widget", "Widget test")), ("gold", L("Golden", "Golden")), ("int", L("integration_test ou Patrol", "integration_test or Patrol"))],
     [(L("O desconto da broa arredondado em centavos", "The cornbread discount rounded in cents"), "uni"),
      (L("Remover fica desativado com o carrinho vazio", "Remover is disabled with an empty cart"), "wid"),
      (L("O cartão do produto mudou 2 px no tema escuro depois de atualizar o Flutter", "The product card shifted 2 px in dark theme after a Flutter update"), "gold"),
      (L("Login, pedido e recibo num Android de verdade, aceitando a permissão de notificações", "Login, order and receipt on a real Android, accepting the notification permission"), "int"),
      (L("A tela de erro mostra \"Tentar de novo\" quando o repositório falso falha", "The error screen shows \"Tentar de novo\" when the fake repository fails"), "wid"),
      (L("Ler o JSON do cardápio e recusar preço negativo", "Reading the menu JSON and rejecting a negative price"), "uni")],
     L("Regra e cálculo: **unidade** (milissegundos). Comportamento de uma tela: **widget**. Aparência: **golden**. O app inteiro no aparelho, com plugin e diálogo do sistema: **integration_test**, e **Patrol** quando precisa tocar no que é nativo. Muitos testes baratos, poucos caros.", "Rules and maths: **unit** (milliseconds). A screen's behaviour: **widget**. Appearance: **golden**. The whole app on a device, with plugins and system dialogs: **integration_test**, and **Patrol** when it needs to tap native things. Many cheap tests, few expensive ones."),
     [L("Precisa de tela? Precisa de aparelho? Precisa da imagem?", "Does it need a screen? A device? The image?"), L("O diálogo de permissão é do sistema, não do Flutter.", "The permission dialog belongs to the system, not Flutter.")]),
   escolha(L("O relatório do flutter test --coverage mostra 94% das linhas do carrinho executadas, e mesmo assim o \"Remover zera tudo\" foi para a loja. O que essa história ensina?", "The flutter test --coverage report shows 94% of the cart's lines executed, and still \"Remover clears everything\" reached the store. What does this story teach?"),
     [(L("Faltaram os 6%: com 100% de cobertura, esse defeito teria sido pego com certeza", "The missing 6%: with 100% coverage, that bug would certainly have been caught early"), False, L("Uma linha pode rodar em teste sem nenhum expect conferir o resultado dela.", "A line can run in a test without any expect checking its result.")),
      (L("A cobertura só conta os testes de unidade; os testes de widget ficam fora do relatório", "Coverage only counts unit tests; widget tests are always left out of the report"), False, L("flutter test --coverage conta os testes de widget também.", "flutter test --coverage counts widget tests too.")),
      (L("Linha executada não é linha conferida: o que vale é o teste pegar o defeito de fato", "An executed line isn't a checked line: what counts is the test catching the bug"), True, L("Isso: a pergunta é se algum teste reclama da versão estragada.", "Right: the question is whether any test complains about the broken version."))],
     L("Cobertura diz **o que rodou**, não **o que foi conferido**. O teste que você escreveu pegava as quatro versões do Pipo porque confere o número depois de cada sequência. Use a cobertura para achar o que **nenhum** teste toca, não como nota.", "Coverage says **what ran**, not **what was checked**. The test you wrote caught Pipo's four versions because it checks the number after each sequence. Use coverage to find what **no** test touches, not as a grade."),
     [L("Um teste sem expect aumenta a cobertura?", "Does a test with no expect raise coverage?"), L("Lembre o que fez seus testes pegarem as versões do Pipo.", "Remember what made your tests catch Pipo's versions.")])],
  escolha(L("Na farmácia, os goldens da tela de receita passam no Mac do Pipo e falham no CI, que roda Linux, com diferença só nas letras. O que você faz?", "At the pharmacy, the prescription screen's goldens pass on Pipo's Mac and fail in CI, which runs Linux, with differences only in the lettering. What do you do?"),
     [(L("Aumentar a tolerância do golden para aceitar até 10% de pixels diferentes", "Raise the golden tolerance so it accepts up to 10% different pixels"), False, L("Esconde a diferença das fontes e também as regressões de verdade.", "It hides the font difference and real regressions too.")),
      (L("Gerar e conferir os goldens no mesmo sistema do CI, sempre com fontes fixas", "Generate and check goldens on CI's own system, always with fixed fonts"), True, L("Isso: a imagem aprovada e a conferida nascem no mesmo ambiente.", "Right: the approved image and the checked one come from the same environment.")),
      (L("Trocar o golden por um teste de widget que só confere se a tela tem um Text", "Swap the golden for a widget test that only checks the screen has a Text"), False, L("Perde justo o que o golden pega: a aparência.", "It loses exactly what the golden catches: the appearance."))],
     L("Golden compara **pixels**, e a renderização de texto muda entre sistemas e versões. Gere e confira no **mesmo ambiente** (o do CI, ou um contêiner), com fontes fixas, e atualize as imagens aprovadas de propósito, num PR, quando a mudança for desejada.", "A golden compares **pixels**, and text rendering changes between systems and versions. Generate and check in the **same environment** (CI's, or a container), with fixed fonts, and update the approved images on purpose, in a PR, when the change is intended."),
     [L("O que muda entre o Mac e o Linux, se o código é o mesmo?", "What changes between the Mac and Linux, if the code is the same?"), L("A imagem aprovada precisa nascer onde ela vai ser conferida.", "The approved image has to be born where it'll be checked.")]),
  L("Teste de widget: **pumpWidget** monta, **tap** dispara, **pump** redesenha e **expect** confere. A rede entra como **dublê** pelo construtor, e um bom teste **falha na versão com defeito**.", "Widget test: **pumpWidget** builds, **tap** fires, **pump** redraws and **expect** checks. The network comes in as a **double** through the constructor, and a good test **fails on the buggy version**."),
  [escolha(L("O teste da tela de vacinas monta a tela com um repositório falso que responde num Future, e o expect da lista falha logo depois do pumpWidget. O que falta?", "The vaccines screen test builds the screen with a fake repository that answers in a Future, and the list expect fails right after pumpWidget. What's missing?"),
     [(L("Um pump (ou pumpAndSettle) depois do pumpWidget, para a resposta virar um quadro novo", "A pump (or pumpAndSettle) after pumpWidget, so the answer turns into a new frame"), True, L("Isso: o Future completa e o setState vira quadro com o pump.", "Right: the Future completes and the setState becomes a frame with pump.")),
      (L("Um Future.delayed de dois segundos no teste, para garantir que a resposta já chegou", "A two-second Future.delayed in the test, to be sure the answer has arrived by then"), False, L("O tempo do testWidgets é falso: o delay sozinho não anda; quem avança é o pump.", "testWidgets time is fake: the delay alone doesn't move; pump is what advances it.")),
      (L("Trocar o falso pelo repositório verdadeiro, que responde mais rápido que o falso no CI", "Swap the fake for the real repository, which answers faster than the fake in CI"), False, L("Volta a depender de rede, e no flutter_test o HTTP real dá 400.", "It goes back to depending on the network, and in flutter_test real HTTP gives 400."))],
     L("Resposta assíncrona no teste: **pumpWidget**, depois **pump** (ou pumpAndSettle) para o Future completar e o quadro novo ser montado; só então o expect.", "An async answer in a test: **pumpWidget**, then **pump** (or pumpAndSettle) so the Future completes and the new frame gets built; only then the expect."),
     [L("Quando o setState da resposta vira tela, no teste?", "When does the answer's setState become screen, in a test?"), L("O relógio do teste não anda sozinho.", "The test clock doesn't move by itself.")]),
   linha(L("Este teste falha mesmo com a tela certa. Qual linha confere cedo demais?", "This test fails even with the correct screen. Which line checks too early?"),
     TESTE_CEDO, 5,
     L("Entre o tap e o expect falta **await tester.pump()**: o toque disparou o envio, mas o quadro com \"Receita enviada\" ainda não foi montado (e, se o envio for assíncrono, pumpAndSettle).", "Between the tap and the expect, **await tester.pump()** is missing: the tap fired the send, but the frame with \"Receita enviada\" hasn't been built yet (and, if the send is async, pumpAndSettle)."),
     [L("O que acontece entre um tap e a tela mudar?", "What happens between a tap and the screen changing?"), L("Procure o expect que vem logo depois de um toque.", "Look for the expect that comes right after a tap.")],
     porques={4: L("O tap está certo; o problema é o que vem logo depois.", "The tap is fine; the problem is what comes right after."),
              3: L("enterText já escreve no campo.", "enterText already writes in the field.")})],
  resumo=L("O contador do carrinho quebra a cada mudança, e o Pipo testa tocando no celular.", "The cart counter breaks with every change, and Pipo tests by tapping on the phone."))

# ---------- m05d ----------
M05D = missao("m05d", 5, L("Riverpod e Bloc no código dos outros", "Riverpod and Bloc in other people's code"), "pipo",
  L("A cooperativa da vila contratou o Pipo para manter dois apps prontos: o de pedidos, escrito com Bloc, e o da agenda do posto, com Riverpod. No primeiro dia, o total do carrinho não atualiza, o aviso de erro aparece três vezes e a tela de horários pisca sozinha. \"Eu só sei setState\", ele confessa. A Koala sorri: \"Então você já sabe o mais difícil. O resto são as mesmas regras com outros nomes.\"",
    "The village cooperative hired Pipo to maintain two finished apps: the orders one, written with Bloc, and the health post's agenda, with Riverpod. On day one, the cart total won't update, the error notice shows up three times and the timetable screen flickers on its own. \"I only know setState\", he admits. Koala smiles: \"Then you already know the hardest part. The rest is the same rules under other names.\""),
  L("No **Riverpod** (versão 3), o estado mora em **providers**; um **Notifier** (ou **AsyncNotifier**, para dados que chegam da rede) tem build() e muda com **state = novo**. Num ConsumerWidget, **ref.watch** lê e **se inscreve** (o widget reconstrói quando muda), **ref.read** lê uma vez, para usar dentro de um onPressed, e **ref.listen** dispara efeitos únicos, como SnackBar. Desde a versão 3, todo provider compara o valor novo com **==** antes de avisar, e provider que falha é **tentado de novo sozinho**, depois de um intervalo. No **Bloc** (flutter_bloc 9), uma **Cubit** muda com **emit(novo)** e um Bloc recebe eventos com on<Evento>; **BlocBuilder** desenha, **BlocListener** faz efeitos únicos (navegar, SnackBar), e emit de um estado **igual** ao atual é ignorado. A regra que une os dois é a da m05a: **o estado é um objeto novo**. Mudar a lista por dentro e emitir o mesmo objeto é emitir algo igual a si mesmo, e ninguém fica sabendo. Nos testes, providers são trocados por falsos com ProviderScope(overrides: ...), e Cubits recebem o repositório pelo construtor.",
    "In **Riverpod** (version 3), state lives in **providers**; a **Notifier** (or **AsyncNotifier**, for data from the network) has build() and changes with **state = newValue**. In a ConsumerWidget, **ref.watch** reads and **subscribes** (the widget rebuilds when it changes), **ref.read** reads once, for use inside an onPressed, and **ref.listen** fires one-off effects, like a SnackBar. Since version 3, every provider compares the new value with **==** before notifying, and a failing provider is **retried on its own**, after a delay. In **Bloc** (flutter_bloc 9), a **Cubit** changes with **emit(newState)** and a Bloc receives events with on<Event>; **BlocBuilder** draws, **BlocListener** does one-off effects (navigating, SnackBar), and emitting a state **equal** to the current one is ignored. The rule that unites both is m05a's: **state is a new object**. Changing the list in place and emitting the same object is emitting something equal to itself, and nobody hears about it. In tests, providers are swapped for fakes with ProviderScope(overrides: ...), and Cubits receive the repository through their constructor."),
  [termo(L("ref.watch", "ref.watch"), L("Lê um provider e reconstrói o widget quando o valor muda.", "Reads a provider and rebuilds the widget when the value changes.")),
   termo(L("emit", "emit"), L("Entrega um estado novo numa Cubit ou Bloc; estado igual ao atual é ignorado.", "Hands a new state to a Cubit or Bloc; a state equal to the current one is ignored.")),
   termo(L("BlocListener", "BlocListener"), L("Reage a mudanças de estado com efeitos únicos, sem redesenhar.", "Reacts to state changes with one-off effects, without redrawing."))],
  [escolha(L("No app herdado, o total no rodapé fica parado em R$ 0,00 enquanto o carrinho enche. Por quê?", "In the inherited app, the footer total stays stuck at R$ 0,00 while the cart fills up. Why?"),
     [(L("ref.read lê uma vez, sem se inscrever; no build, ref.watch redesenha a cada mudança", "ref.read reads once without subscribing; in build, ref.watch redraws on each change"), True, L("Isso: watch para desenhar, read para agir num toque.", "Right: watch to draw, read to act on a tap.")),
      (L("O carrinhoProvider precisa ser autoDispose para avisar todos os widgets que o leem", "carrinhoProvider has to be marked autoDispose to notify every widget that reads it"), False, L("autoDispose decide quando o provider é descartado, não quem é avisado.", "autoDispose decides when the provider is discarded, not who gets notified.")),
      (L("ConsumerWidget só reconstrói quando o pai chama setState, por isso o total não muda", "ConsumerWidget only rebuilds when the parent calls setState, so the total doesn't change"), False, L("Com ref.watch, o ConsumerWidget reconstrói sozinho; o pai não precisa fazer nada.", "With ref.watch, a ConsumerWidget rebuilds by itself; the parent needn't do anything."))],
     L("**ref.watch** no build: lê e se inscreve. **ref.read** em callbacks: lê o notifier para chamar um método. Um read no build mostra o valor do primeiro build para sempre.", "**ref.watch** in build: reads and subscribes. **ref.read** in callbacks: reads the notifier to call a method. A read in build shows the first build's value forever."),
     [L("Qual das duas formas de ler se inscreve para receber mudanças?", "Which of the two ways of reading subscribes to changes?"), L("O build precisa saber quando redesenhar.", "Build needs to know when to redraw.")],
     contexto=codigo(RIVER_READ, L("total_carrinho.dart", "total_carrinho.dart"))),
   linha(L("No app da agenda, nada atualiza quando a Dona Lurdes adiciona um sonho. O Riverpod 3 compara o estado novo com ==. Qual linha é a raiz do defeito?", "In the agenda app, nothing updates when Dona Lurdes adds a doughnut. Riverpod 3 compares the new state with ==. Which line is the root of the bug?"),
     RIVER_MUTA, 6,
     L("state.add(p) muda **a mesma lista** por dentro; a linha seguinte atribui o mesmo objeto, que é igual a si mesmo, e o Riverpod não avisa ninguém. Crie uma lista nova: **state = [...state, p];**", "state.add(p) changes **the same list** in place; the next line assigns the same object, which is equal to itself, and Riverpod notifies no one. Create a new list: **state = [...state, p];**"),
     [L("Qual linha muda o estado sem criar um objeto novo?", "Which line changes the state without creating a new object?"), L("O mesmo objeto é sempre igual a si mesmo.", "The same object is always equal to itself.")],
     porques={7: L("Atribuir o mesmo objeto não avisa ninguém, mas o erro nasce na linha de cima, que muda a lista por dentro.", "Assigning the same object notifies nobody, but the bug is born in the line above, which changes the list in place."),
              10: L("limpar cria uma lista nova; essa está certa.", "limpar creates a new list; that one is right.")}),
   dart(L("Corrija a CarrinhoCubit que você herdou. A mini Cubit do código fixo segue a regra do pacote bloc: emit de um estado igual (==) ao atual não avisa ninguém. Hoje cada método muda a lista por dentro e emite o mesmo objeto, então a tela nunca atualiza, e quem guardou o estado antigo vê ele mudar.",
          "Fix the CarrinhoCubit you inherited. The mini Cubit in the fixed code follows the bloc package's rule: emitting a state equal (==) to the current one notifies nobody. Today every method changes the list in place and emits the same object, so the screen never updates, and whoever kept the old state sees it change."),
     _CUB_BASE + "\n" + _CUB_INI,
     [teste(L("Quem escuta vê 1 e depois 2", "Listeners see 1 and then 2"), '(() { final c = CarrinhoCubit(); final vistos = <int>[]; c.listen((s) => vistos.add(s.quantidade)); c.adicionar("sonho"); c.adicionar("broa"); return vistos; })()', "[1, 2]"),
      teste(L("O estado antigo não muda", "The old state doesn't change"), '(() { final c = CarrinhoCubit(); c.adicionar("sonho"); final antes = c.state; c.adicionar("broa"); return antes.itens; })()', "[sonho]"),
      teste(L("Remover tira uma unidade só", "Removing takes off just one unit"), '(() { final c = CarrinhoCubit(); c.adicionar("sonho"); c.adicionar("sonho"); c.remover("sonho"); return c.state.itens; })()', "[sonho]"),
      teste(L("Nada mudou: ninguém é avisado", "Nothing changed: nobody is notified"), '(() { final c = CarrinhoCubit(); var n = 0; c.listen((_) => n++); c.remover("pao"); c.limpar(); return n; })()', "0"),
      teste(L("Ninguém muda o carrinho por fora", "Nobody changes the cart from outside"), '(() { final c = CarrinhoCubit(); c.adicionar("sonho"); try { c.state.itens.add("x"); return "mudou por fora"; } catch (e) { return "protegido"; } })()', "protegido"),
      teste(L("Dois carrinhos não dividem a lista", "Two carts don't share the list"), '(() { final a = CarrinhoCubit(); a.adicionar("sonho"); final b = CarrinhoCubit(); return b.state.quantidade; })()', "0")],
     _CUB_BASE + "\n" + _CUB_SOL,
     L("Cada método cria um **EstadoCarrinho novo** a partir de uma cópia, e o emit compara: estado diferente avisa, igual não. Por isso remover o que não existe e limpar o vazio não incomodam ninguém. **List.unmodifiable** fecha a porta de quem tentasse mudar o estado por fora. É a mesma regra do reducer da m05a e do Notifier do Riverpod: o pacote muda, a ideia não.", "Each method creates a **new EstadoCarrinho** from a copy, and emit compares: a different state notifies, an equal one doesn't. That's why removing what isn't there and clearing an empty cart bother nobody. **List.unmodifiable** closes the door on anyone trying to change the state from outside. It's the same rule as m05a's reducer and Riverpod's Notifier: the package changes, the idea doesn't."),
     [L("Por que emit(state) não avisa ninguém, se a lista mudou?", "Why doesn't emit(state) notify anyone, if the list changed?"),
      L("Cada mudança precisa de um objeto novo, feito de uma cópia; e o estado que sai não deveria aceitar mudanças por fora.", "Every change needs a new object, made from a copy; and the state that goes out shouldn't accept changes from outside.")],
     proibe=[regra_codigo(r"state\.itens\.(add|remove|clear)", "Nenhum método muda state.itens por dentro.", "No method changes state.itens in place.")]),
   linha(L("No app de pedidos, o aviso \"Não deu para enviar\" aparece duas, três vezes, e às vezes quando a pessoa só gira o celular. Qual linha deveria estar num BlocListener?", "In the orders app, the \"Não deu para enviar\" notice shows up two or three times, and sometimes when the person just rotates the phone. Which line should be in a BlocListener?"),
     BLOC_SNACK, 4,
     L("O builder roda a cada build (rotação, teclado, tema), e cada build com o estado de falha abre outro SnackBar. Efeito único vai no **BlocListener** (ou num listener do BlocConsumer), que roda **uma vez por mudança de estado**; o builder só devolve widgets.", "The builder runs on every build (rotation, keyboard, theme), and every build with the failure state opens another SnackBar. One-off effects go in a **BlocListener** (or a BlocConsumer listener), which runs **once per state change**; the builder only returns widgets."),
     [L("Quantas vezes o builder pode rodar com o mesmo estado?", "How many times can the builder run with the same state?"), L("Procure o efeito colateral dentro de quem desenha.", "Look for the side effect inside what draws.")],
     porques={3: L("Testar o estado é legítimo; o problema é o efeito dentro do builder.", "Testing the state is fine; the problem is the effect inside the builder."),
              8: L("Devolver o botão é exatamente o papel do builder.", "Returning the button is exactly the builder's job.")}),
   escolha(L("A tela de horários usa um AsyncNotifier. A API do ônibus cai por um minuto e, sem ninguém tocar em nada, a tela alterna entre o erro e a rodinha de tempos em tempos. No Riverpod 3, o que explica?", "The timetable screen uses an AsyncNotifier. The bus API goes down for a minute and, with nobody touching anything, the screen alternates between the error and the spinner every so often. In Riverpod 3, what explains it?"),
     [(L("O build do AsyncNotifier faz ref.watch dele mesmo e entra num laço lento de reconstrução", "The AsyncNotifier's build does ref.watch on itself and enters a slow rebuild loop"), False, L("Isso daria erro de dependência circular, não idas e voltas espaçadas.", "That would give a circular dependency error, not spaced-out back and forth.")),
      (L("Provider com falha tenta de novo sozinho após um tempo, e a tela mostra as tentativas", "A failing provider retries by itself after a delay, and the screen shows every try"), True, L("Isso: decida o que mostrar durante a nova tentativa, ou ajuste o retry.", "Right: decide what to show during the retry, or adjust the retry.")),
      (L("O ConsumerWidget refaz o build a cada quadro enquanto houver algum erro na tela", "The ConsumerWidget redoes its build every frame for as long as an error is on screen"), False, L("O build só roda quando o estado muda; quem muda o estado é a nova tentativa.", "Build only runs when the state changes; what changes the state is the retry."))],
     L("No Riverpod 3, provider que falha é **tentado de novo sozinho**, com intervalos crescentes. É bom para a rede da vila, mas a tela precisa decidir o que mostrar durante a tentativa: manter a mensagem com \"tentando de novo\", em vez de piscar. O retry pode ser ajustado no provider ou no ProviderScope.", "In Riverpod 3, a failing provider is **retried on its own**, with growing intervals. That's good for the village network, but the screen has to decide what to show during the attempt: keep the message with \"retrying\", instead of flickering. Retry can be adjusted on the provider or on the ProviderScope."),
     [L("Alguém tocou em Tentar de novo?", "Did anyone tap Retry?"), L("O que mudou no Riverpod 3 sobre providers que falham?", "What changed in Riverpod 3 about failing providers?")]),
   classificar(L("Onde vai cada coisa, em código com Riverpod ou Bloc?", "Where does each thing go, in code with Riverpod or Bloc?"),
     [("des", L("ref.watch ou BlocBuilder: desenhar", "ref.watch or BlocBuilder: draw")), ("age", L("ref.read ou context.read: agir num toque", "ref.read or context.read: act on a tap")), ("efe", L("ref.listen ou BlocListener: efeito único", "ref.listen or BlocListener: one-off effect"))],
     [(L("Mostrar o total do carrinho no rodapé", "Show the cart total in the footer"), "des"),
      (L("Chamar adicionar() quando tocam em Adicionar", "Call adicionar() when Adicionar is tapped"), "age"),
      (L("Abrir o recibo quando o pedido vira Enviado", "Open the receipt when the order becomes Sent"), "efe"),
      (L("Trocar o botão por uma rodinha enquanto envia", "Swap the button for a spinner while sending"), "des"),
      (L("Mostrar um SnackBar quando o envio falha", "Show a SnackBar when sending fails"), "efe"),
      (L("Chamar limpar() ao confirmar \"Esvaziar carrinho\"", "Call limpar() on confirming \"Empty cart\""), "age")],
     L("O que **aparece** depende do estado e vai em quem redesenha. O que a pessoa **faz** chama um método, lendo uma vez. O que deve acontecer **uma vez por mudança** (navegar, avisar) vai no listener.", "What **shows** depends on the state and goes in what redraws. What the person **does** calls a method, reading once. What must happen **once per change** (navigate, notify) goes in the listener."),
     [L("Isso aparece na tela, é um toque ou é um acontecimento?", "Does it show on screen, is it a tap or is it an event?"), L("Navegar duas vezes para o mesmo recibo seria um defeito.", "Navigating twice to the same receipt would be a bug.")]),
   escolha(L("O módulo de pedidos em Bloc funciona e tem testes. Você vai escrever o módulo novo da agenda do posto. O que você defende para o time?", "The Bloc orders module works and has tests. You're going to write the new health post agenda module. What do you argue for with the team?"),
     [(L("Reescrever os pedidos em Riverpod antes de começar a agenda, para o app ter um padrão só", "Rewrite orders in Riverpod before starting the agenda, so the app has a single pattern"), False, L("Reescrever código testado e em produção é risco sem ganho para quem usa.", "Rewriting tested production code is risk with no gain for users.")),
      (L("Manter o Bloc onde ele funciona e combinar com o time um padrão para o módulo novo", "Keep Bloc where it works, and agree with the team on one pattern for the new module"), True, L("Isso: consistência daqui para a frente, sem mexer no que funciona.", "Right: consistency from here on, without touching what works.")),
      (L("Usar setState com variáveis globais no módulo novo, porque é o jeito mais simples", "Use setState with global variables in the new module, because it's the simplest way"), False, L("Global não avisa ninguém quando muda; é o defeito da m05a de volta.", "A global notifies nobody when it changes; it's m05a's bug back again."))],
     L("Em código dos outros, a pergunta é **custo e risco**, não gosto: o que tem teste e funciona fica; o padrão novo vale para o código novo, combinado com o time e escrito no README. As regras de fundo (estado imutável, desenhar no builder, efeito no listener) valem em qualquer pacote.", "In other people's code, the question is **cost and risk**, not taste: what's tested and works stays; the new pattern applies to new code, agreed with the team and written in the README. The underlying rules (immutable state, drawing in the builder, effects in the listener) hold in any package."),
     [L("Quem ganha com a reescrita, e quem corre o risco?", "Who gains from the rewrite, and who bears the risk?"), L("Desconfie da opção que volta ao problema da m05a.", "Be wary of the option that goes back to m05a's problem.")])],
  escolha(L("Na farmácia, uma Cubit muda receita.itens por dentro e emite o mesmo objeto, e o BlocBuilder não atualiza. O Pipo propõe tirar o == do EstadoReceita. Por que isso não resolve?", "At the pharmacy, a Cubit changes receita.itens in place and emits the same object, and the BlocBuilder doesn't update. Pipo proposes removing EstadoReceita's ==. Why doesn't that fix it?"),
     [(L("Sem ==, vale a identidade, e o mesmo objeto é idêntico a si: o emit segue ignorado", "Without ==, identity counts, and the same object is identical to itself: still ignored"), True, L("Isso: a correção é emitir um estado novo.", "Right: the fix is to emit a new state.")),
      (L("Resolve, mas deixa o app mais lento, porque o bloc passa a comparar as listas", "It works, but makes the app slower, because bloc then compares whole lists"), False, L("Sem == o bloc compara identidade, e o mesmo objeto continua idêntico: nada muda.", "Without == bloc compares identity, and the same object is still identical: nothing changes.")),
      (L("Só resolve trocando a Cubit por um Bloc com eventos, porque só o Bloc compara estados", "It only works by swapping the Cubit for a Bloc with events, because only Bloc compares states"), False, L("Cubit e Bloc usam o mesmo emit e a mesma regra de igualdade.", "Cubit and Bloc use the same emit and the same equality rule."))],
     L("O == padrão do Dart é **identidade**. Emitir o mesmo objeto, com ou sem == próprio, é emitir algo igual ao atual. A saída é sempre **um estado novo**.", "Dart's default == is **identity**. Emitting the same object, with or without a custom ==, is emitting something equal to the current one. The way out is always **a new state**."),
     [L("O que o == padrão compara?", "What does the default == compare?"), L("O mesmo objeto é igual a si mesmo de qualquer jeito.", "The same object is equal to itself either way.")]),
  L("Com Riverpod ou Bloc: **watch e BlocBuilder desenham**, **read age num toque**, **listen e BlocListener fazem efeitos únicos**, e o estado é sempre **um objeto novo**.", "With Riverpod or Bloc: **watch and BlocBuilder draw**, **read acts on a tap**, **listen and BlocListener do one-off effects**, and state is always **a new object**."),
  [escolha(L("Nos testes da agenda (Riverpod), o Pipo quer que a tela use um repositório falso. Como ele faz?", "In the agenda tests (Riverpod), Pipo wants the screen to use a fake repository. How does he do it?"),
     [(L("Trocar a variável global do repositório no setUp e devolver a original no tearDown", "Swap the repository's global variable in setUp and restore the original in tearDown"), False, L("Estado global escondido: um teste vaza no outro.", "Hidden global state: one test leaks into another.")),
      (L("Criar um repositorioFalsoProvider e mudar a tela para lê-lo enquanto o teste estiver rodando", "Create a repositorioFalsoProvider and change the screen to read it while the test runs"), False, L("A tela testada deixa de ser a tela do app.", "The screen under test stops being the app's screen.")),
      (L("Envolver a tela num ProviderScope com overrides que trocam o repositório pelo falso", "Wrap the screen in a ProviderScope with overrides that plug in the fake repository"), True, L("Isso: a tela é a mesma, só a dependência muda no teste.", "Right: the screen is the same, only the dependency changes in the test."))],
     L("**ProviderScope(overrides: [repositorioProvider.overrideWithValue(RepoFalso())])** em volta da tela, no teste de widget; **ProviderContainer** com os mesmos overrides, no de unidade. É a injeção pelo construtor da m05c, feita pelo Riverpod.", "**ProviderScope(overrides: [repositorioProvider.overrideWithValue(RepoFalso())])** around the screen, in a widget test; **ProviderContainer** with the same overrides, in a unit test. It's m05c's constructor injection, done by Riverpod."),
     [L("A tela testada deve ser a mesma do app?", "Should the screen under test be the app's own?"), L("O Riverpod tem um jeito de trocar o que um provider entrega.", "Riverpod has a way to swap what a provider hands out.")]),
   linha(L("A consulta remarcada só aparece com o horário novo depois de sair e voltar da agenda. Qual linha é a raiz?", "The rescheduled appointment only shows the new time after leaving and coming back to the agenda. Which line is the root?"),
     AGENDA_CUBIT, 7,
     L("A linha muda a lista do estado atual **por dentro**; o emit seguinte entrega o mesmo objeto, igual ao atual, e é ignorado. Monte uma lista nova com a consulta trocada e emita um EstadoAgenda novo.", "That line changes the current state's list **in place**; the following emit hands over the same object, equal to the current one, and is ignored. Build a new list with the appointment swapped and emit a new EstadoAgenda."),
     [L("Qual linha muda o estado sem criar outro?", "Which line changes the state without creating another?"), L("emit compara o novo com o atual.", "emit compares the new with the current.")],
     porques={8: L("emit(state) não avisa porque é o mesmo objeto, mas o defeito nasce na linha de cima.", "emit(state) doesn't notify because it's the same object, but the bug is born in the line above."),
              6: L("Esperar o repositório antes de emitir está certo.", "Awaiting the repository before emitting is right.")})],
  resumo=L("Nos apps herdados, o total do carrinho não atualiza, o aviso de erro se repete e a tela de horários pisca sozinha.", "In the inherited apps, the cart total won't update, the error notice repeats and the timetable screen flickers on its own."))

M = []

# ======================= Mundo 4 · Widgets =======================
_CARDAPIO_BASE = r"""import 'package:material_ui/material_ui.dart';

class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({required this.id, required this.nome, required this.precoCentavos});
}

String formatarPreco(int centavos) {
  final reais = centavos ~/ 100;
  final resto = (centavos % 100).toString().padLeft(2, '0');
  return 'R\$ $reais,$resto';
}

const cardapio = [
  Produto(id: 'p1', nome: 'Pão de queijo mineiro recheado com requeijão cremoso', precoCentavos: 450),
  Produto(id: 'p2', nome: 'Sonho de doce de leite', precoCentavos: 600),
  Produto(id: 'p3', nome: 'Broa de fubá', precoCentavos: 350),
];
"""

CARDAPIO_INI = _CARDAPIO_BASE + r"""
class CartaoProduto extends StatelessWidget {
  const CartaoProduto({super.key, required this.produto});
  final Produto produto;

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(
          children: [
            const Icon(Icons.bakery_dining),
            const SizedBox(width: 12),
            Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(produto.nome, style: const TextStyle(fontWeight: FontWeight.bold)),
                Text(formatarPreco(produto.precoCentavos)),
              ],
            ),
            IconButton(
              onPressed: () {},
              icon: const Icon(Icons.add),
            ),
          ],
        ),
      ),
    );
  }
}

class TelaCardapio extends StatelessWidget {
  const TelaCardapio({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Padaria da vila')),
      body: Column(
        children: [
          const Padding(
            padding: EdgeInsets.all(16),
            child: Text('Assados hoje às 6h'),
          ),
          ListView(
            children: [
              for (final p in cardapio) CartaoProduto(key: ValueKey(p.id), produto: p),
            ],
          ),
        ],
      ),
    );
  }
}
"""

CARDAPIO_SOL = _CARDAPIO_BASE + r"""
class CartaoProduto extends StatelessWidget {
  const CartaoProduto({super.key, required this.produto});
  final Produto produto;

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(
          children: [
            const Icon(Icons.bakery_dining),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(produto.nome, style: const TextStyle(fontWeight: FontWeight.bold)),
                  Text(formatarPreco(produto.precoCentavos)),
                ],
              ),
            ),
            IconButton(
              onPressed: () {},
              tooltip: 'Adicionar ${produto.nome}',
              icon: const Icon(Icons.add),
            ),
          ],
        ),
      ),
    );
  }
}

class TelaCardapio extends StatelessWidget {
  const TelaCardapio({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Padaria da vila')),
      body: Column(
        children: [
          const Padding(
            padding: EdgeInsets.all(16),
            child: Text('Assados hoje às 6h'),
          ),
          Expanded(
            child: ListView(
              children: [
                for (final p in cardapio) CartaoProduto(key: ValueKey(p.id), produto: p),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
"""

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
     [(L("É descartado; um CartaoProduto novo traz o preço, e o Element o compara com o antigo", "It's discarded; a new CartaoProduto carries the price and the Element compares it with the old one"), True, L("Isso: widgets são imutáveis, então mudança é sempre um widget novo.", "Right: widgets are immutable, so a change is always a new widget.")),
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
   tela(L("Monte o cardápio da padaria. Hoje ele quebra de três jeitos: o nome comprido do pão de queijo empurra o botão para fora da tela em 320 px, a lista dentro da Column não tem altura e não rola, e o botão de adicionar é só um ícone, mudo para o leitor de tela. Conserte para não estourar em 320 e 412 px, nem com a letra do sistema em 200%.",
          "Build the bakery menu. Today it breaks in three ways: the cheese bread's long name pushes the button off screen at 320 px, the list inside the Column has no height and doesn't scroll, and the add button is just an icon, silent to the screen reader. Fix it so nothing overflows at 320 and 412 px, not even with the system font at 200%."),
     CARDAPIO_INI, "TelaCardapio",
     [{"tipo": "sem_estouro", "larguras": [320, 412], "escala": 1},
      {"tipo": "sem_estouro", "larguras": [320], "escala": 2},
      {"tipo": "rola"},
      {"tipo": "rotulos"},
      {"tipo": "textos", "textos": ["R$ 4,50", "Broa de fubá"]}],
     CARDAPIO_SOL,
     L("Numa Row, o texto pede a largura que quiser e o que não cabe estoura. **Expanded** dá à Column do nome só o espaço que sobra depois do ícone e do botão, e o nome quebra em duas linhas. Dentro de uma Column, o ListView precisa de altura definida: outro **Expanded** em volta dele. O **tooltip** do IconButton vira o rótulo que o TalkBack e o VoiceOver leem: \"Adicionar Pão de queijo...\", e não só \"botão\".",
       "In a Row, text asks for whatever width it wants and whatever doesn't fit overflows. **Expanded** gives the name Column only the space left after the icon and the button, and the name wraps onto two lines. Inside a Column, a ListView needs a defined height: another **Expanded** around it. The IconButton's **tooltip** becomes the label TalkBack and VoiceOver read out: \"Adicionar Pão de queijo...\", not just \"button\"."),
     [L("Comece pelos 320 px: quem pede largura demais dentro da Row?", "Start with 320 px: what asks for too much width inside the Row?"),
      L("Quem divide a largura numa Row e a altura numa Column? E o rótulo do botão de ícone é o que o leitor de tela vai falar.", "What splits the width in a Row and the height in a Column? And the icon button's label is what the screen reader will say.")]),
   escolha(L("O Pipo pôs o tema laranja no MaterialApp, mas o texto sai roxo, a cor padrão. Por quê?", "Pipo set the orange theme on MaterialApp, but the text comes out purple, the default colour. Why?"),
     [(L("O context de AppPadaria está acima do MaterialApp e, subindo dali, só acha o tema padrão", "AppPadaria's context is above MaterialApp; searching up, it only finds the default theme"), True, L("Isso: o tema laranja só existe para quem está abaixo do MaterialApp.", "Right: the orange theme only exists for what's below MaterialApp.")),
      (L("ColorScheme.fromSeed gera roxo de propósito quando a semente é deepOrange", "ColorScheme.fromSeed deliberately produces purple when the seed is deepOrange"), False, L("A semente laranja gera tons de laranja; o problema é onde o tema foi lido.", "An orange seed produces orange tones; the problem is where the theme was read.")),
      (L("TextStyle ignora a cor quando o texto está dentro de um Center e de um Scaffold ao mesmo tempo", "TextStyle ignores the colour when the text is placed inside both a Center and a Scaffold"), False, L("A cor é aplicada; ela só foi calculada com o tema errado.", "The colour is applied; it was just computed with the wrong theme."))],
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
      (L("Continua, porque o texto digitado mora no RenderObject do campo, que é reaproveitado", "It stays, because the typed text lives in the field's RenderObject, which is reused"), False, L("O texto mora no State do TextField (no controller interno dele), e esse State vai embora com a subárvore.", "The text lives in the TextField's State (in its internal controller), and that State goes away with the subtree."))],
     L("O Element só é reaproveitado se **o mesmo lugar** tiver o mesmo tipo e key. Trocar Padding por Center muda o tipo ali, e o TextField de baixo nasce de novo, vazio. Mantenha a estrutura estável (troque só o padding) ou guarde o texto num TextEditingController que mora acima.", "An Element is only reused if **the same place** has the same type and key. Swapping Padding for Center changes the type there, and the TextField below is born again, empty. Keep the structure stable (change only the padding) or keep the text in a TextEditingController that lives above."),
     [L("A comparação é feita de cima para baixo, lugar por lugar.", "The comparison goes top to bottom, place by place."), L("O que muda no primeiro lugar: tipo ou só configuração?", "What changes in the first place: the type or only the configuration?")]),
  L("Widget é **receita imutável**; o **Element** guarda o lugar e o State; o **RenderObject** mede e pinta. O BuildContext é a posição, e **const** pula o que nunca muda.", "A widget is an **immutable recipe**; the **Element** keeps the place and the State; the **RenderObject** measures and paints. BuildContext is the position, and **const** skips what never changes."),
  [escolha(L("No app do posto, a pessoa toca em \"Ver vacinas\" e o código faz Scaffold.of(context).openDrawer() dentro do build da própria tela que cria o Scaffold. Sai o erro \"Scaffold.of() called with a context that does not contain a Scaffold\". Por quê?", "In the health post app, the person taps \"See vaccines\" and the code does Scaffold.of(context).openDrawer() inside the build of the very screen that creates the Scaffold. The error \"Scaffold.of() called with a context that does not contain a Scaffold\" appears. Why?"),
     [(L("O context é o lugar da tela, acima do Scaffold que ela cria; a busca sobe e não o acha", "That context is the screen's place, above the Scaffold it creates; the search goes up and misses it"), True, L("Isso: use o context de um widget abaixo do Scaffold (um Builder ou um widget extraído).", "Right: use the context of a widget below the Scaffold (a Builder or an extracted widget).")),
      (L("O Scaffold ainda não terminou de desenhar no primeiro quadro, então o drawer não existe", "The Scaffold hasn't finished painting on the first frame, so the drawer doesn't exist yet"), False, L("O toque acontece bem depois do primeiro quadro; o problema é de onde a busca parte.", "The tap happens well after the first frame; the problem is where the search starts.")),
      (L("Scaffold.of funciona com uma GlobalKey ligada ao Scaffold, e não com um context comum", "Scaffold.of works with a GlobalKey attached to the Scaffold, and not with an ordinary context"), False, L("Funciona com qualquer context que esteja abaixo do Scaffold.", "It works with any context that sits below the Scaffold."))],
     L("**BuildContext é posição.** Toda busca .of(context) sobe a partir dali; o context da tela está acima do Scaffold que ela mesma devolve.", "**BuildContext is a position.** Every .of(context) lookup walks up from there; the screen's context sits above the Scaffold it returns."),
     [L("Onde está o context da tela em relação ao Scaffold?", "Where is the screen's context relative to the Scaffold?"), L("É o mesmo caso do tema laranja do Pipo.", "It's the same case as Pipo's orange theme.")]),
   REV_M04A],
  resumo=L("O Pipo acha que o cartão inteiro é refeito a cada preço novo, e o tema laranja não aparece.", "Pipo thinks the whole card is redone with every new price, and the orange theme doesn't show up.")))

CASAR_BASE = r"""// Como o Element enxerga um widget: só o tipo e a key importam.
class No {
  final String tipo;
  final Object? key;
  const No(this.tipo, [this.key]);
}
"""

CASAR_INI = CASAR_BASE + r"""
// No Flutter, isto é Widget.canUpdate: o Element (e o State) fica
// se o widget novo puder atualizar o antigo.
bool podeAtualizar(No antigo, No novo) {
  return antigo.tipo == novo.tipo;
}

// Chegou a lista nova. Para cada item novo, diga de onde vem o Element dele:
//  - com key: procure entre os antigos um que podeAtualizar;
//      achou na mesma posição -> 'fica'; em outra posição -> 'move'; não achou -> 'novo'
//  - sem key: o Flutter casa pela posição;
//      'fica' se podeAtualizar com o antigo daquela posição, senão 'novo'
List<String> casar(List<No> antigos, List<No> novos) {
  final r = <String>[];
  for (var i = 0; i < novos.length; i++) {
    r.add('fica');
  }
  return r;
}
"""

CASAR_SOL = CASAR_BASE + r"""
bool podeAtualizar(No antigo, No novo) {
  return antigo.tipo == novo.tipo && antigo.key == novo.key;
}

List<String> casar(List<No> antigos, List<No> novos) {
  final r = <String>[];
  for (var i = 0; i < novos.length; i++) {
    final n = novos[i];
    if (n.key != null) {
      final j = antigos.indexWhere((a) => podeAtualizar(a, n));
      r.add(j == -1 ? 'novo' : (j == i ? 'fica' : 'move'));
    } else {
      final cabe = i < antigos.length && podeAtualizar(antigos[i], n);
      r.add(cabe ? 'fica' : 'novo');
    }
  }
  return r;
}
"""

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
  L("O build pode rodar **a qualquer momento**: o teclado abriu, o aparelho girou, o tema mudou, um ancestral chamou setState. Por isso o build tem que ser **puro e barato**: só transformar dados em widgets, sem requisição, sem gravação, sem criar Future. O setState reconstrói o State inteiro que o chamou; se o relógio e a lista moram no mesmo State, a lista é refeita a cada segundo. A saída é **quebrar em widgets menores**, cada um com o próprio estado (um método helper não isola nada, porque roda no mesmo build). Por fim, quando itens com estado mudam de posição, o Flutter casa os Elements por tipo e ordem; uma **Key** estável (ValueKey(pedido.id)) faz o casamento ser pela identidade. Para medir em vez de adivinhar, rode em **modo profile** num celular real e fraco (o modo debug é lento de propósito) e abra o **DevTools**: cada quadro mostra o tempo de **UI** (build, layout e gravação da pintura) e o de **raster** (a GPU desenhando). A 60 Hz, o orçamento é 16,7 ms por quadro; a 120 Hz, só 8,3 ms. A **memória** também se mede (aba Memory): uma imagem ocupa largura × altura × 4 bytes depois de aberta, seja qual for o arquivo, e **cacheWidth** manda decodificar no tamanho exibido. E o **tempo de abertura** se mede com flutter run --profile --trace-startup, que grava o tempo até o primeiro quadro; o que não é preciso na primeira tela fica para depois dela. **RepaintBoundary** dá a um pedaço que muda muito uma camada própria, para a pintura dele não arrastar a tela inteira.",
    "Build can run **at any moment**: the keyboard opened, the phone rotated, the theme changed, an ancestor called setState. So build must be **pure and cheap**: only turn data into widgets, no requests, no writes, no creating Futures. setState rebuilds the whole State that called it; if the clock and the list live in the same State, the list is redone every second. The way out is **splitting into smaller widgets**, each with its own state (a helper method isolates nothing, because it runs in the same build). Finally, when stateful items change position, Flutter matches Elements by type and order; a stable **Key** (ValueKey(order.id)) makes the match by identity. To measure instead of guessing, run in **profile mode** on a real, low-end phone (debug mode is slow on purpose) and open **DevTools**: each frame shows its **UI** time (build, layout and recording the paint) and its **raster** time (the GPU drawing). At 60 Hz, the budget is 16.7 ms per frame; at 120 Hz, only 8.3 ms. **Memory** is measured too (Memory tab): an image takes width × height × 4 bytes once opened, whatever the file, and **cacheWidth** tells it to decode at the displayed size. And **startup time** is measured with flutter run --profile --trace-startup, which records the time to the first frame; whatever the first screen doesn't need waits until after it. **RepaintBoundary** gives a fast-changing piece its own layer, so its painting doesn't drag the whole screen along."),
  [termo(L("Build puro", "Pure build"), L("Um build que só lê dados e devolve widgets, sem efeito colateral.", "A build that only reads data and returns widgets, with no side effects.")),
   termo(L("Key", "Key"), L("Identidade de um widget entre irmãos; decide qual Element (e State) fica com qual item.", "A widget's identity among siblings; decides which Element (and State) goes with which item.")),
   termo(L("Construção preguiçosa", "Lazy building"), L("Criar os itens da lista só quando eles vão aparecer na tela.", "Creating list items only when they're about to appear on screen.")),
   termo(L("Modo profile", "Profile mode"), L("Compilação próxima da de produção, com as ferramentas de medida ligadas; é onde desempenho se mede.", "A build close to production, with the measuring tools switched on; it's where performance is measured."))],
  [escolha(L("Uma pessoa abriu o app uma vez e o painel registrou 37 visitas. O que explica isso?", "One person opened the app once and the dashboard logged 37 visits. What explains that?"),
     [(L("O build roda sempre que o Flutter precisa redesenhar a tela, e cada build registra uma visita", "Build runs whenever Flutter needs to redraw the screen, and every single build logs a visit"), True, L("Isso: teclado, rotação e ancestrais disparam builds; efeito colateral no build se repete.", "Right: keyboard, rotation and ancestors trigger builds; a side effect in build repeats.")),
      (L("StatelessWidget não guarda estado, então a api é recriada e reenviada a cada toque", "StatelessWidget keeps no state, so the api is recreated and resent on each tap"), False, L("A api vem pronta do pai; o problema é chamar o método dentro do build.", "The api comes ready from the parent; the problem is calling the method inside build.")),
      (L("O servidor duplica requisições quando a conexão 3G da vila oscila durante o envio do pedido", "The server duplicates requests when the village's 3G connection wobbles while the order is sent"), False, L("Rede instável pode repetir um envio, mas não 37 vezes; o app é que chama 37 vezes.", "A flaky network can repeat a send, but not 37 times; the app itself calls 37 times."))],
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
      (L("Envolver a lista num RepaintBoundary para que ela não precise mais ser reconstruída", "Wrap the list in a RepaintBoundary so it no longer needs to be rebuilt"), False, L("RepaintBoundary separa pintura, não build: a lista continua sendo reconstruída.", "RepaintBoundary separates painting, not building: the list is still rebuilt."))],
     L("O setState reconstrói o State que o chamou. **Estado que muda muito vai para um widget pequeno**, e o resto da tela nem fica sabendo.", "setState rebuilds the State that called it. **Fast-changing state goes into a small widget**, and the rest of the screen never even hears about it."),
     [L("O que um método tem de diferente de um widget, para o Flutter?", "To Flutter, how is a method different from a widget?"), L("Só um widget tem Element e State próprios.", "Only a widget has its own Element and State.")]),
   escolha(L("Com o relógio já extraído, o Pipo liga \"Highlight repaints\" no DevTools e vê a borda da página inteira piscar a cada segundo, junto com o relógio. O que isso indica?", "With the clock already extracted, Pipo turns on \"Highlight repaints\" in DevTools and sees the border of the whole page flash every second, along with the clock. What does that indicate?"),
     [(L("A lista ainda é reconstruída a cada segundo; falta pôr const nos itens da lista", "The list is still rebuilt every second; the list items still need const"), False, L("O build já ficou só no relógio; o que pisca é pintura, outra etapa.", "The build is already confined to the clock; what flashes is painting, a different stage.")),
      (L("A pintura do relógio suja a camada da página; um RepaintBoundary em volta dele a isola", "The clock's painting dirties the page's layer; a RepaintBoundary around it isolates it"), True, L("Isso: com camada própria, só o relógio é repintado.", "Right: with its own layer, only the clock is repainted.")),
      (L("É o modo debug piscando tudo; no modo release a ferramenta mostraria só o relógio", "It's debug mode flashing everything; in release mode the tool would show only the clock"), False, L("O destaque mostra a área repintada de verdade, em qualquer modo.", "The highlight shows the area actually repainted, in any mode."))],
     L("Build e pintura são etapas diferentes. Extrair o widget isolou o **build**; a **pintura** ainda sobe até a fronteira de repintura mais próxima, que era a página. **RepaintBoundary** cria uma camada só para o que muda muito. Use com medida: cada camada custa memória.", "Build and paint are different stages. Extracting the widget isolated the **build**; **painting** still climbs to the nearest repaint boundary, which was the page. **RepaintBoundary** creates a layer just for what changes a lot. Use it with measure: every layer costs memory."),
     [L("Rebuild e repaint são a mesma coisa?", "Are rebuild and repaint the same thing?"), L("A pintura sobe até a fronteira de repintura mais próxima.", "Painting climbs to the nearest repaint boundary.")]),
   escolha(L("O Pipo gravou o painel no DevTools, em modo profile, num celular de 2 GB. O que esse traço manda atacar primeiro?", "Pipo recorded the dashboard in DevTools, in profile mode, on a 2 GB phone. What does this trace say to tackle first?"),
     [(L("O build: pôr const em tudo e extrair widgets, porque o build passa dos 16 ms", "The build: add const everywhere and extract widgets, because build goes over 16 ms"), False, L("A coluna de UI mostra 4 ms: build e layout cabem com folga.", "The UI column shows 4 ms: build and layout fit comfortably.")),
      (L("A rede: o 3G atrasa cada quadro, então guardar o cardápio em cache resolve o engasgo", "The network: 3G delays every frame, so caching the menu fixes the stutter"), False, L("A rede não aparece no tempo de quadro; quem estoura é o raster.", "The network doesn't show up in frame time; what overruns is raster.")),
      (L("A rasterização: achar o que é caro de desenhar, como a foto enorme e a Opacity animada", "Rasterising: find what's costly to draw, like the huge photo and the animated Opacity"), True, L("Isso: raster de 38 ms com UI de 4 ms é custo de pintura na GPU.", "Right: 38 ms raster with 4 ms UI is GPU painting cost."))],
     L("Leia as duas colunas. UI baixa e **raster** alto querem dizer que o Dart está rápido e a GPU sofre: imagens decodificadas grandes demais (use cacheWidth), Opacity animada sobre uma área grande (troque por FadeTransition), sombras e recortes com saveLayer. Meça sempre em **modo profile** num aparelho real; o debug engana.", "Read both columns. Low UI and high **raster** mean Dart is fast and the GPU is struggling: images decoded too large (use cacheWidth), Opacity animated over a big area (swap for FadeTransition), shadows and clips with saveLayer. Always measure in **profile mode** on a real device; debug misleads."),
     [L("Qual coluna passa do orçamento de 16,7 ms?", "Which column goes over the 16.7 ms budget?"), L("UI é o Dart montando o quadro; raster é a GPU desenhando.", "UI is Dart putting the frame together; raster is the GPU drawing.")],
     contexto=tabela([L("Quadro", "Frame"), L("UI (ms)", "UI (ms)"), L("Raster (ms)", "Raster (ms)")],
       [["210", L("3,9", "3.9"), L("37,5", "37.5")], ["211", L("4,2", "4.2"), L("39,0", "39.0")], ["212", L("4,1", "4.1"), L("38,2", "38.2")]],
       L("DevTools, aba Performance. Orçamento a 60 Hz: 16,7 ms por quadro.", "DevTools, Performance tab. Budget at 60 Hz: 16.7 ms per frame."))),
   ETAPA_MEMORIA,
   escolha(L("Dona Lurdes apagou o primeiro pedido (já embalado). Agora o segundo pedido, que ninguém embalou, aparece como embalado. Qual mudança corrige?", "Dona Lurdes deleted the first order (already packed). Now the second order, which nobody packed, shows as packed. Which change fixes it?"),
     [(L("LinhaPedido(key: ValueKey(index), pedido: p), usando a posição de cada item na lista", "LinhaPedido(key: ValueKey(index), pedido: p), using each item's position in the list"), False, L("O índice muda quando um item sai: o problema continua igual.", "The index shifts when an item leaves: the problem stays the same.")),
      (L("LinhaPedido(key: UniqueKey(), pedido: p), para cada linha ter uma identidade diferente", "LinhaPedido(key: UniqueKey(), pedido: p), so every line has a different identity"), False, L("UniqueKey é nova a cada build: todo build joga fora o estado de todas as linhas.", "UniqueKey is new on every build: every build throws away every line's state.")),
      (L("LinhaPedido(key: ValueKey(p.id), pedido: p), usando o id que o pedido tem no banco", "LinhaPedido(key: ValueKey(p.id), pedido: p), using the order's database id"), True, L("Isso: o estado segue o pedido, não a posição.", "Right: the state follows the order, not the position."))],
     L("Sem key, o Flutter casa os Elements **pela ordem**: o State da primeira linha fica com quem virou o primeiro. Uma **ValueKey estável** faz o State seguir o item.", "Without a key, Flutter matches Elements **by order**: the first line's State goes to whoever became first. A **stable ValueKey** makes the State follow the item."),
     [L("Sem key, como o Flutter sabe qual State é de qual linha?", "Without a key, how does Flutter know which State belongs to which line?"), L("A key precisa ser igual para o mesmo pedido em todo build.", "The key must be the same for the same order on every build.")],
     contexto=codigo(TAREFAS, L("lista_pedidos.dart", "lista_pedidos.dart"))),
   dart(L("Escreva a regra que o Flutter usa para decidir se um Element fica ou é recriado, e depois o casamento de uma lista inteira. Os testes repetem o caso da Dona Lurdes: sem key, o estado do pedido apagado passa para o de baixo; com ValueKey, ele segue o pedido.",
          "Write the rule Flutter uses to decide whether an Element stays or is recreated, and then the matching of a whole list. The tests replay Dona Lurdes's case: without a key, the deleted order's state passes to the one below; with ValueKey, it follows the order."),
     CASAR_INI,
     [teste(L("Mesmo tipo, sem key: fica", "Same type, no key: stays"), 'podeAtualizar(No("Text"), No("Text"))', "true"),
      teste(L("Padding virou Center: recria", "Padding became Center: recreated"), 'podeAtualizar(No("Padding"), No("Center"))', "false"),
      teste(L("Mesmo tipo, keys diferentes: recria", "Same type, different keys: recreated"), 'podeAtualizar(No("LinhaPedido", 7), No("LinhaPedido", 8))', "false"),
      teste(L("Sem key, apagar o primeiro: os States ficam por posição", "No key, delete the first: States stay by position"), 'casar([No("LinhaPedido"), No("LinhaPedido"), No("LinhaPedido")], [No("LinhaPedido"), No("LinhaPedido")])', "[fica, fica]"),
      teste(L("Com key, apagar o primeiro: os States seguem os pedidos", "With keys, delete the first: States follow the orders"), 'casar([No("LinhaPedido", 1), No("LinhaPedido", 2), No("LinhaPedido", 3)], [No("LinhaPedido", 2), No("LinhaPedido", 3)])', "[move, move]"),
      teste(L("Pedido novo no fim: só ele nasce", "New order at the end: only it is born"), 'casar([No("LinhaPedido", 1)], [No("LinhaPedido", 1), No("LinhaPedido", 9)])', "[fica, novo]"),
      teste(L("Tipo trocado no mesmo lugar: novo", "Type swapped in the same place: new"), 'casar([No("Padding")], [No("Center")])', "[novo]")],
     CASAR_SOL,
     L("**canUpdate** compara tipo **e** key. Sem key, o Flutter casa por posição: o primeiro State fica com quem virou o primeiro, e o \"embalado\" pula de pedido. Com ValueKey(id), o Element é achado pela identidade onde quer que esteja, e o State **se move** junto. O Flutter de verdade faz isso em updateChildren, varrendo as pontas da lista e usando um mapa de keys para o meio.",
       "**canUpdate** compares type **and** key. Without a key, Flutter matches by position: the first State goes to whoever became first, and \"packed\" jumps orders. With ValueKey(id), the Element is found by identity wherever it is, and the State **moves** with it. Real Flutter does this in updateChildren, scanning the ends of the list and using a map of keys for the middle."),
     [L("Em podeAtualizar falta comparar uma coisa. No casar, trate primeiro quem tem key.", "podeAtualizar is missing one comparison. In casar, deal with items that have a key first."),
      L("Com key, procure entre os antigos quem tem o mesmo tipo e a mesma key, esteja onde estiver; sem key, só a mesma posição serve, e só se ela existir.", "With a key, look among the old ones for the same type and key, wherever it is; without a key, only the same position will do, and only if it exists.")]),
   lab(L("O cardápio completo da cooperativa tem 5.000 itens e trava o celular da Dona Lurdes. Faça a lista não estourar e construir só o necessário.", "The cooperative's full menu has 5,000 items and freezes Dona Lurdes's phone. Make the list not overflow and build only what's needed."),
     "rolagem", ["estrutura"], {"estrutura": "Column", "itens": 5000}, ["sem_estouro", "constroi_pouco"], {"estrutura": "ListViewBuilder"},
     L("Column não rola. SingleChildScrollView rola, mas constrói e mede os 5.000 itens de uma vez. ListView(children: ...) faz o layout com preguiça, só do que aparece, mas a lista com os 5.000 widgets já foi criada antes, no build. **ListView.builder** chama o itemBuilder só para os itens visíveis e uma margem: os outros nascem quando a pessoa rola.", "Column doesn't scroll. SingleChildScrollView scrolls, but builds and measures all 5,000 items at once. ListView(children: ...) lays out lazily, only what shows, but the list of 5,000 widgets was already created beforehand, in build. **ListView.builder** calls itemBuilder only for the visible items plus a margin: the rest are built as people scroll."),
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
  [escolha(L("No app do ônibus 110, um cronômetro \"chega em 3 min\" atualiza a cada segundo dentro do State da tela, que também tem o mapa e a lista de paradas. O celular esquenta. Qual mudança ataca a causa?", "In the bus 110 app, a \"arrives in 3 min\" countdown updates every second inside the screen's State, which also holds the map and the stop list. The phone heats up. Which change tackles the cause?"),
     [(L("Passar o cronômetro para um método _contagem() do mesmo State, chamado no build", "Move the countdown into a _contagem() method of the same State, called from build"), False, L("O método roda no mesmo build: mapa e lista continuam sendo refeitos.", "The method runs in the same build: the map and list are still redone.")),
      (L("Levar o cronômetro e o Timer para um StatefulWidget só dele, abaixo da tela", "Move the countdown and its Timer into a StatefulWidget of its own, below the screen"), True, L("Isso: o setState passa a reconstruir só o cronômetro.", "Right: setState now rebuilds only the countdown.")),
      (L("Trocar o Timer de 1 s por um de 5 s, para a tela ser refeita menos vezes", "Swap the 1 s Timer for a 5 s one, so the screen is redone less often"), False, L("Alivia, mas a tela inteira ainda é refeita e o número fica errado por até 5 s.", "It eases things, but the whole screen is still redone and the number is wrong for up to 5 s."))],
     L("Mesmo defeito do relógio do Pipo: **estado que muda muito mora num widget pequeno**, com Element e State próprios.", "Same bug as Pipo's clock: **fast-changing state lives in a small widget**, with its own Element and State."),
     [L("Quem tem Element próprio: um método ou um widget?", "What has its own Element: a method or a widget?"), L("setState reconstrói o State que o chamou, inteiro.", "setState rebuilds the whole State that called it.")]),
   REV_M04B],
  resumo=L("O painel do Pipo engasga a cada segundo, conta visitas demais e troca o \"embalado\" de pedido.", "Pipo's dashboard stutters every second, counts too many visits and moves \"packed\" to the wrong order.")))

M.append(M04C)

# ======================= Mundo 5 · State =======================
RED_BASE = r"""// Os eventos que a tela do carrinho dispara (o valor desce, o evento sobe).
sealed class Evento {}
class Adicionou extends Evento { final String id; Adicionou(this.id); }
class Removeu extends Evento { final String id; Removeu(this.id); }
class Limpou extends Evento {}

// O estado do carrinho: quantos de cada produto, pelo id. Imutável.
class EstadoCompra {
  final Map<String, int> quantidades;
  const EstadoCompra([this.quantidades = const {}]);
  int get itens => quantidades.values.fold(0, (a, b) => a + b);
}
"""

RED_INI = RED_BASE + r"""
// Recebe o estado atual e um evento e devolve o PRÓXIMO estado,
// sem mexer no atual (a tela anterior e o desfazer ainda olham para ele).
// Removeu tira uma unidade; quando chega a zero, o produto sai do mapa.
EstadoCompra reduzir(EstadoCompra s, Evento e) {
  switch (e) {
    case Adicionou(:final id):
      s.quantidades[id] = (s.quantidades[id] ?? 0) + 1;
      return s;
    case Removeu(:final id):
      s.quantidades.remove(id);
      return s;
    case Limpou():
      return s;
  }
}
"""

RED_SOL = RED_BASE + r"""
EstadoCompra reduzir(EstadoCompra s, Evento e) {
  final q = {...s.quantidades};
  switch (e) {
    case Adicionou(:final id):
      q[id] = (q[id] ?? 0) + 1;
    case Removeu(:final id):
      final atual = q[id];
      if (atual == null) return s;
      if (atual <= 1) {
        q.remove(id);
      } else {
        q[id] = atual - 1;
      }
    case Limpou():
      q.clear();
  }
  return EstadoCompra(q);
}
"""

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
  L("**Estado** é qualquer dado que pode mudar enquanto a tela está aberta e que muda o que se vê. Num StatefulWidget, o estado mora no objeto **State**, que sobrevive aos builds. Mudar um campo não redesenha nada: é o **setState** que marca o State como sujo e agenda um build no próximo quadro. Estado **efêmero** (a aba aberta, um campo sendo digitado) fica no próprio widget; estado **de app** (carrinho, usuário logado) é usado por várias telas e precisa morar mais acima. Quando dois widgets irmãos precisam do mesmo dado, **eleve o estado** ao ancestral comum: o valor desce como parâmetro e os eventos sobem como **callbacks**. Trate o estado como **imutável**: em vez de mexer na lista por dentro, crie um estado novo a partir de uma cópia. Fica fácil comparar, desfazer e testar.",
    "**State** is any data that can change while the screen is open and that changes what you see. In a StatefulWidget, state lives in the **State** object, which survives builds. Changing a field redraws nothing: it's **setState** that marks the State dirty and schedules a build for the next frame. **Ephemeral** state (the open tab, a field being typed) stays in the widget itself; **app** state (cart, logged-in user) is used by several screens and needs to live higher up. When two sibling widgets need the same data, **lift the state** to their common ancestor: the value goes down as a parameter and events go up as **callbacks**. Treat state as **immutable**: instead of changing the list in place, create a new state from a copy. It becomes easy to compare, undo and test."),
  [termo(L("setState", "setState"), L("Avisa o Flutter que o State mudou e precisa de um build novo.", "Tells Flutter the State changed and needs a new build.")),
   termo(L("Elevar o estado", "Lifting state up"), L("Mover o dado para o ancestral comum dos widgets que o usam.", "Moving the data to the common ancestor of the widgets that use it.")),
   termo(L("Callback", "Callback"), L("Uma função passada para o filho, que ele chama para avisar o pai de um evento.", "A function passed to the child, which it calls to tell the parent about an event."))],
  [lab(L("Faça o contador mostrar 3 depois de três toques.", "Make the counter show 3 after three taps."),
     "estado", ["onde", "atualiza"], {"onde": "build", "atualiza": "nao"}, ["compila", "mostra_3"], {"onde": "state", "atualiza": "setState"},
     L("A variável dentro do build renasce a cada build; o campo de um StatelessWidget é final; e um campo do State sem setState muda por dentro mas não redesenha. Só **campo do State + setState** mostra 3.", "A variable inside build is reborn on every build; a StatelessWidget's field is final; and a State field without setState changes inside but doesn't redraw. Only **State field + setState** shows 3."),
     [L("Primeiro: onde o número sobrevive de um build para o outro?", "First: where does the number survive from one build to the next?"), L("Depois: quem avisa o Flutter que precisa redesenhar?", "Then: who tells Flutter it needs to redraw?")]),
   dart(L("O carrinho vai ter um dono só. Escreva a função que recebe o estado e um evento da tela e devolve o próximo estado, sem alterar o anterior. Hoje ela muda o mapa por dentro, e o \"desfazer\" do Pipo, que guarda o estado antigo, desfaz para o estado errado.",
          "The cart will have a single owner. Write the function that takes the state and an event from the screen and returns the next state, without changing the previous one. Today it changes the map in place, and Pipo's \"undo\", which keeps the old state, undoes to the wrong state."),
     RED_INI,
     [teste(L("Adicionar um sonho", "Add a doughnut"), 'reduzir(EstadoCompra({}), Adicionou("sonho")).quantidades', "{sonho: 1}"),
      teste(L("Adicionar duas vezes soma", "Adding twice adds up"), 'reduzir(reduzir(EstadoCompra({}), Adicionou("sonho")), Adicionou("sonho")).quantidades', "{sonho: 2}"),
      teste(L("O estado antigo não muda (o desfazer depende disso)", "The old state doesn't change (undo depends on it)"), '(() { final antes = EstadoCompra({"sonho": 1}); reduzir(antes, Adicionou("sonho")); return antes.quantidades; })()', "{sonho: 1}"),
      teste(L("Remover tira uma unidade", "Removing takes off one unit"), 'reduzir(EstadoCompra({"sonho": 2}), Removeu("sonho")).quantidades', "{sonho: 1}"),
      teste(L("Na última unidade, o produto sai", "On the last unit, the product goes"), 'reduzir(EstadoCompra({"sonho": 1, "broa": 1}), Removeu("sonho")).quantidades', "{broa: 1}"),
      teste(L("Remover o que não está no carrinho não muda nada", "Removing what isn't in the cart changes nothing"), 'reduzir(EstadoCompra({"broa": 1}), Removeu("sonho")).quantidades', "{broa: 1}"),
      teste(L("Limpar esvazia", "Clearing empties it"), 'reduzir(EstadoCompra({"broa": 3}), Limpou()).itens', "0")],
     RED_SOL,
     L("O estado novo nasce de uma **cópia** ({...s.quantidades}) e o antigo fica intacto: o desfazer, a comparação \"mudou ou não?\" e os testes dependem disso. O **switch** sobre a classe sealed obriga a tratar todo evento; se alguém criar um evento novo, o compilador aponta onde falta. Num StatefulWidget, a tela faz setState(() => estado = reduzir(estado, evento)); num ViewModel, o mesmo, com notifyListeners.",
       "The new state is born from a **copy** ({...s.quantidades}) and the old one stays intact: undo, the \"did it change?\" comparison and the tests depend on it. The **switch** over the sealed class forces every event to be handled; if someone adds a new event, the compiler points out where it's missing. In a StatefulWidget, the screen does setState(() => estado = reduzir(estado, evento)); in a ViewModel, the same, with notifyListeners."),
     [L("Se o estado novo e o antigo dividem o mesmo mapa, a comparação vê alguma diferença?", "If the new and old states share the same map, does the comparison see any difference?"),
      L("Mexa só na cópia. Remover tem três casos: o produto não está no carrinho, está com uma unidade ou com mais de uma.", "Change only the copy. Removing has three cases: the product isn't in the cart, it has one unit or more than one.")]),
   escolha(L("O Pipo mudou a lista fora do setState e chamou setState vazio logo depois. O carrinho atualiza?", "Pipo changed the list outside setState and called an empty setState right after. Does the cart update?"),
     [(L("Não: a mudança tem que acontecer dentro da função passada ao setState, senão é ignorada", "No: the change has to happen inside the function passed to setState, otherwise it's ignored"), False, L("setState não olha o que a função faz; só marca o State como sujo.", "setState doesn't look at what the function does; it only marks the State dirty.")),
      (L("Sim: setState só marca o State como sujo, e o build novo lê a lista já com o item", "Yes: setState only marks it dirty, and the new build reads the list with the item"), True, L("Isso: funciona. Pôr a mudança dentro do setState é convenção para deixar claro o que mudou.", "Right: it works. Putting the change inside setState is a convention to make clear what changed.")),
      (L("Atualiza, mas só no próximo toque, porque o setState vazio é adiado um quadro inteiro", "It updates, but only on the next tap, because an empty setState is put off a whole frame"), False, L("setState vazio agenda o build do próximo quadro como qualquer outro; não espera toque nenhum.", "An empty setState schedules the next frame's build like any other; it waits for no tap."))],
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
   ETAPA_IRMAOS,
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
  [escolha(L("Na tela de remarcar consulta do posto, o Pipo faz _horarios.add(novo) num callback e esquece o setState. A pessoa toca em \"Mais horários\" e nada aparece; aí ela gira o celular e os horários surgem. Por quê?", "On the health post's reschedule screen, Pipo does _horarios.add(novo) in a callback and forgets setState. The person taps \"More times\" and nothing shows; then they rotate the phone and the times appear. Why?"),
     [(L("Girar o celular recarrega a lista do servidor, que já tinha os horários novos", "Rotating the phone reloads the list from the server, which already had the new times"), False, L("Nada foi buscado de novo; o dado já estava no State.", "Nothing was fetched again; the data was already in the State.")),
      (L("O dado mudou no State, mas só um build novo o mostra, e girar dispara um build", "The data changed in the State, but only a new build shows it, and rotating triggers one"), True, L("Isso: faltava avisar; a rotação avisou por acaso.", "Right: the notice was missing; the rotation gave it by chance.")),
      (L("A lista só aceita itens novos depois de um rebuild completo do MaterialApp", "The list only accepts new items after a full rebuild of the MaterialApp"), False, L("A lista aceitou o item na hora; faltou o redesenho.", "The list took the item immediately; the redraw was missing."))],
     L("Mudar um campo não redesenha nada; **setState** agenda o build. Quando \"aparece só depois de girar\", desconfie de setState esquecido.", "Changing a field redraws nothing; **setState** schedules the build. When it \"only shows after rotating\", suspect a forgotten setState."),
     [L("O que a rotação dispara?", "What does rotating trigger?"), L("O dado estava lá o tempo todo.", "The data was there all along.")]),
   REV_M05A],
  resumo=L("O carrinho da Dona Lurdes fica em zero depois de três toques, e o ícone da AppBar não acompanha o botão.", "Dona Lurdes's cart stays at zero after three taps, and the AppBar icon doesn't follow the button.")))

CICLO_BASE = r"""import 'dart:async';

// Uma imitação pequena do State do Flutter, para treinar o ciclo de vida sem celular.
abstract class StateDeTreino {
  bool _montado = true;
  bool get mounted => _montado;
  final List<String> log = [];

  void setState(void Function() mudar) {
    if (!_montado) {
      log.add('ERRO setState() called after dispose()');
      return;
    }
    mudar();
    log.add('build');
  }

  void initState() {}
  void dispose() {
    _montado = false;
  }
}
"""

CICLO_INI = CICLO_BASE + r"""
class AcompanharPedidoState extends StateDeTreino {
  AcompanharPedidoState(this.buscarStatus);
  final Future<String> Function() buscarStatus;
  String status = 'Carregando...';
  Timer? _consulta;

  @override
  void initState() {
    super.initState();
    _carregar();
    // No app, de 30 em 30 segundos; aqui, de 10 em 10 ms.
    _consulta = Timer.periodic(const Duration(milliseconds: 10), (_) => _carregar());
  }

  Future<void> _carregar() async {
    final s = await buscarStatus();
    setState(() => status = s);
  }

  @override
  void dispose() {
    super.dispose();
  }
}
"""

CICLO_SOL = CICLO_BASE + r"""
class AcompanharPedidoState extends StateDeTreino {
  AcompanharPedidoState(this.buscarStatus);
  final Future<String> Function() buscarStatus;
  String status = 'Carregando...';
  Timer? _consulta;

  @override
  void initState() {
    super.initState();
    _carregar();
    _consulta = Timer.periodic(const Duration(milliseconds: 10), (_) => _carregar());
  }

  Future<void> _carregar() async {
    final s = await buscarStatus();
    if (!mounted) return;
    setState(() => status = s);
  }

  @override
  void dispose() {
    _consulta?.cancel();
    super.dispose();
  }
}
"""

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
   dart(L("Agora no código. Esta é a tela \"Acompanhar pedido\" do Pipo, num State de treino que registra cada build e cada erro. Faça a tela sobreviver a quem sai antes da resposta e parar de consultar a API depois de fechada.",
          "Now in code. This is Pipo's \"Track order\" screen, in a training State that logs every build and every error. Make the screen survive people who leave before the answer, and stop polling the API once it's closed."),
     CICLO_INI,
     [teste(L("Com a rede respondendo, o status aparece", "With the network answering, the status shows"), 'await (() async { final s = AcompanharPedidoState(() async => "Saiu para entrega"); s.initState(); await Future.delayed(const Duration(milliseconds: 2)); s.dispose(); return s.status; })()', "Saiu para entrega"),
      teste(L("Saiu antes da resposta: nenhum setState depois do dispose", "Left before the answer: no setState after dispose"), 'await (() async { final c = Completer<String>(); final s = AcompanharPedidoState(() => c.future); s.initState(); s.dispose(); c.complete("Embalando"); await Future.delayed(const Duration(milliseconds: 30)); return s.log.where((l) => l.startsWith("ERRO")).length; })()', "0"),
      teste(L("Depois de fechar, ninguém mais consulta a API", "After closing, nobody polls the API any more"), 'await (() async { var n = 0; final s = AcompanharPedidoState(() async { n++; return "Embalando"; }); s.initState(); await Future.delayed(const Duration(milliseconds: 25)); s.dispose(); final antes = n; await Future.delayed(const Duration(milliseconds: 40)); return n - antes; })()', "0")],
     CICLO_SOL,
     L("Duas linhas resolvem os dois relatórios de falha. **if (!mounted) return;** logo depois do await: se a pessoa saiu durante a espera, a resposta é descartada. **_consulta?.cancel()** no dispose, antes do super.dispose(): sem isso, o Timer continua vivo, consultando a API e gastando bateria e dados de uma tela que ninguém vê.",
       "Two lines fix both crash reports. **if (!mounted) return;** right after the await: if the person left during the wait, the answer is dropped. **_consulta?.cancel()** in dispose, before super.dispose(): without it, the Timer stays alive, polling the API and burning battery and data for a screen nobody sees."),
     [L("Um conserto vai depois do await; o outro vai no dispose.", "One fix goes after the await; the other goes in dispose."),
      L("Depois da espera, pergunte se a tela ainda existe; e o que o initState liga, o dispose desliga antes do super.", "After the wait, ask whether the screen still exists; and whatever initState switches on, dispose switches off before super.")]),
   linha(L("O analisador avisa use_build_context_synchronously neste código. Qual linha é o problema?", "The analyser warns use_build_context_synchronously on this code. Which line is the problem?"),
     SALVAR, 11,
     L("Depois do await, a tela pode ter fechado e o context não vale mais. Antes de usar o context: **if (!context.mounted) return;**", "After the await, the screen may have closed and the context is no longer valid. Before using the context: **if (!context.mounted) return;**"),
     [L("O que pode acontecer enquanto api.salvar espera a rede?", "What can happen while api.salvar waits on the network?"), L("Procure o uso do context depois do await.", "Look for the use of context after the await.")],
     porques={10: L("O await em si está certo; o risco é o que vem depois dele.", "The await itself is fine; the risk is what comes after it."),
              9: L("Um callback async é permitido; o problema é usar o context depois do await sem conferir.", "An async callback is allowed; the problem is using context after the await without checking.")}),
   escolha(L("A Dona Lurdes troca do pedido 12 para o 15 na mesma tela, e ela continua mostrando o status do 12. O que falta no State?", "Dona Lurdes switches from order 12 to 15 on the same screen, and it keeps showing order 12's status. What's missing from the State?"),
     [(L("Chamar initState de novo dentro do build quando o pedidoId for diferente do anterior", "Call initState again inside build when pedidoId differs from the previous one"), False, L("initState é do framework e roda uma vez; chamar no build quebra o ciclo de vida.", "initState belongs to the framework and runs once; calling it in build breaks the lifecycle.")),
      (L("Em didUpdateWidget, se o pedidoId mudou, cancelar a assinatura antiga e assinar o pedido novo", "In didUpdateWidget, if pedidoId changed, cancel the old subscription and subscribe to the new one"), True, L("Isso: o State fica, a configuração mudou, e a assinatura precisa acompanhar.", "Right: the State stays, the configuration changed, and the subscription has to follow.")),
      (L("Trocar o StatefulWidget por um StatelessWidget, para ele ser recriado a cada pedido novo que chega", "Swap the StatefulWidget for a StatelessWidget, so that it gets recreated for each new order that arrives"), False, L("Sem State não há onde guardar a assinatura nem o status recebido.", "Without a State there's nowhere to keep the subscription or the received status."))],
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
  [escolha(L("Na farmácia, a tela de receita faz await api.enviarReceita(foto) e depois ScaffoldMessenger.of(context).showSnackBar(...). No Wi-Fi tudo bem; no 3G, quem volta antes do envio terminar vê o app fechar. Qual conserto você faz?", "At the pharmacy, the prescription screen does await api.enviarReceita(foto) and then ScaffoldMessenger.of(context).showSnackBar(...). On Wi-Fi it's fine; on 3G, whoever goes back before the upload finishes sees the app close. Which fix do you make?"),
     [(L("Pôr o envio dentro de um setState, para o Flutter esperar a resposta antes de deixar a tela sair", "Put the upload inside a setState, so Flutter waits for the answer before letting the screen leave"), False, L("setState não espera nada nem segura a tela; e não aceita função async.", "setState waits for nothing and holds no screen; and it doesn't take an async function.")),
      (L("Conferir if (!context.mounted) return; depois do await e antes de usar o context", "Check if (!context.mounted) return; after the await and before using the context"), True, L("Isso: a tela pode ter saído durante a espera.", "Right: the screen may have left during the wait.")),
      (L("Trocar o await por then(), porque o then roda só se a tela ainda estiver aberta", "Swap the await for then(), because then only runs if the screen is still open"), False, L("then roda do mesmo jeito; o context continua inválido.", "then runs just the same; the context is still invalid."))],
     L("Todo **await** abre um intervalo em que a pessoa pode sair. Depois dele, confira **mounted** (num State) ou **context.mounted** antes de tocar no context.", "Every **await** opens a gap in which the person can leave. After it, check **mounted** (in a State) or **context.mounted** before touching the context."),
     [L("O que a pessoa fez enquanto a foto subia?", "What did the person do while the photo was uploading?"), L("O context depois do await pode não valer mais.", "The context after the await may no longer be valid.")]),
   REV_M05B],
  resumo=L("A tela de acompanhar pedido quebra no 3G, gasta bateria e não troca de pedido.", "The track-order screen breaks on 3G, drains the battery and won't switch orders.")))

VM_BASE = r"""import 'dart:async';

// ---------- Já pronto: no app de verdade, vem do Flutter e do domínio ----------
class ChangeNotifier {
  final List<void Function()> _ouvintes = [];
  void addListener(void Function() f) => _ouvintes.add(f);
  void removeListener(void Function() f) => _ouvintes.remove(f);
  void notifyListeners() {
    for (final f in List.of(_ouvintes)) {
      f();
    }
  }
}

class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({required this.id, required this.nome, required this.precoCentavos});
}

sealed class Carga<T> {}
class Carregando<T> extends Carga<T> {}
class Falhou<T> extends Carga<T> { final String mensagem; Falhou(this.mensagem); }
class Vazio<T> extends Carga<T> {}
class Pronto<T> extends Carga<T> { final T dados; Pronto(this.dados); }

class ApiException implements Exception {
  final int status;
  ApiException(this.status);
  @override
  String toString() => 'ApiException: HTTP $status';
}

abstract interface class RepositorioCardapio {
  Future<List<Produto>> cardapioDoDia();
}
"""

VM_TESTE = r"""
// ---------- Usado pelos testes: um repositório falso e um ouvinte ----------
class RepoFalso implements RepositorioCardapio {
  RepoFalso(this.resposta, {this.erro = false});
  final List<Produto> resposta;
  bool erro;
  int chamadas = 0;

  @override
  Future<List<Produto>> cardapioDoDia() async {
    chamadas++;
    await Future.delayed(const Duration(milliseconds: 5));
    if (erro) throw ApiException(503);
    return resposta;
  }
}

const doDia = [
  Produto(id: 'p1', nome: 'Pão de queijo', precoCentavos: 450),
  Produto(id: 'p2', nome: 'Sonho', precoCentavos: 600),
];

String descrever(Carga<List<Produto>> c) => switch (c) {
  Carregando() => 'Carregando',
  Falhou(:final mensagem) => 'Falhou: $mensagem',
  Vazio() => 'Vazio',
  Pronto(:final dados) => 'Pronto (${dados.length})',
};

List<String> gravar(CardapioViewModel vm) {
  final vistos = <String>[];
  vm.addListener(() => vistos.add(switch (vm.estado) {
        Carregando() => 'Carregando',
        Falhou() => 'Falhou',
        Vazio() => 'Vazio',
        Pronto() => 'Pronto',
      }));
  return vistos;
}
"""

VM_INI = VM_BASE + r"""
// ---------- Sua parte ----------
// A View só desenha `estado` e chama `carregar()`. Regras:
// 1. carregar() avisa Carregando e, no fim, Pronto, Vazio ou Falhou,
//    com uma mensagem para gente (nunca o texto da exceção).
// 2. Enquanto uma busca está em andamento, chamar carregar() de novo não vai à rede.
// 3. O repositório entra pelo construtor: o teste passa um falso.
class CardapioViewModel extends ChangeNotifier {
  CardapioViewModel(this._repositorio);
  final RepositorioCardapio _repositorio;

  Carga<List<Produto>> estado = Carregando();

  Future<void> carregar() async {
    final produtos = await _repositorio.cardapioDoDia();
    estado = Pronto(produtos);
  }
}
""" + VM_TESTE

VM_SOL = VM_BASE + r"""
class CardapioViewModel extends ChangeNotifier {
  CardapioViewModel(this._repositorio);
  final RepositorioCardapio _repositorio;

  Carga<List<Produto>> estado = Carregando();
  bool _buscando = false;

  Future<void> carregar() async {
    if (_buscando) return;
    _buscando = true;
    estado = Carregando();
    notifyListeners();
    try {
      final produtos = await _repositorio.cardapioDoDia();
      estado = produtos.isEmpty ? Vazio() : Pronto(produtos);
    } on ApiException {
      estado = Falhou('Não deu para carregar o cardápio. Confira a internet e tente de novo.');
    } finally {
      _buscando = false;
    }
    notifyListeners();
  }
}
""" + VM_TESTE

VM_NAVEGA = r"""final rotas = GlobalKey<NavigatorState>();

class PedidoViewModel extends ChangeNotifier {
  PedidoViewModel(this._repositorio);
  final RepositorioPedidos _repositorio;

  Carga<Recibo> estado = Carregando();

  Future<void> confirmar(Pedido pedido) async {
    estado = Carregando();
    notifyListeners();
    final recibo = await _repositorio.confirmar(pedido);
    estado = Pronto(recibo);
    notifyListeners();
    rotas.currentState!.pushNamed('/recibo');
  }
}"""

COPYWITH = r"""class EstadoCadastro {
  const EstadoCadastro({this.nome = '', this.erro});
  final String nome;
  final String? erro;

  EstadoCadastro copyWith({String? nome, String? erro}) =>
      EstadoCadastro(nome: nome ?? this.nome, erro: erro ?? this.erro);
}

// No ViewModel, quando a pessoa corrige o nome:
void corrigirNome(String novo) {
  estado = estado.copyWith(nome: novo, erro: null);
  notifyListeners();
}"""

# ---------- m05c: arquitetura de app grande ----------
FREEZED_FONTE = r"""// estado_agenda.dart, com freezed 3 (o build_runner gera estado_agenda.freezed.dart)
@freezed
abstract class EstadoAgenda with _$EstadoAgenda {
  const factory EstadoAgenda({
    @Default([]) List<String> consultas,
    @Default(false) bool carregando,
    String? erro,
  }) = _EstadoAgenda;
}"""

FREEZED_INI = r"""// Sem build_runner aqui: escreva à mão o que o freezed geraria.
class EstadoAgenda {
  const EstadoAgenda({List<String> consultas = const [], this.carregando = false, this.erro})
      : _consultas = consultas;

  final List<String> _consultas;
  final bool carregando;
  final String? erro;

  List<String> get consultas => _consultas;

  EstadoAgenda copyWith({List<String>? consultas, bool? carregando, String? erro}) => EstadoAgenda(
        consultas: consultas ?? _consultas,
        carregando: carregando ?? this.carregando,
        erro: erro ?? this.erro,
      );
}"""

FREEZED_SOL = r"""// Sem build_runner aqui: escreva à mão o que o freezed geraria.
const Object _naoMexa = Object();

class EstadoAgenda {
  const EstadoAgenda({List<String> consultas = const [], this.carregando = false, this.erro})
      : _consultas = consultas;

  final List<String> _consultas;
  final bool carregando;
  final String? erro;

  List<String> get consultas => List.unmodifiable(_consultas);

  EstadoAgenda copyWith({List<String>? consultas, bool? carregando, Object? erro = _naoMexa}) => EstadoAgenda(
        consultas: consultas ?? _consultas,
        carregando: carregando ?? this.carregando,
        erro: erro == _naoMexa ? this.erro : erro as String?,
      );

  @override
  bool operator ==(Object other) =>
      other is EstadoAgenda &&
      other.carregando == carregando &&
      other.erro == erro &&
      other._consultas.length == _consultas.length &&
      [for (var i = 0; i < _consultas.length; i++) other._consultas[i] == _consultas[i]].every((b) => b);

  @override
  int get hashCode => Object.hash(Object.hashAll(_consultas), carregando, erro);

  @override
  String toString() => 'EstadoAgenda(consultas: $_consultas, carregando: $carregando, erro: $erro)';
}"""

FREEZED_PRE = r"""// Já pronto: nada além do Dart puro. O freezed não roda no jogo, então a classe
// que ele geraria é você quem escreve. A declaração original está no contexto."""

UNIAO_GERADA = r"""// resultado_envio.dart
@freezed
sealed class ResultadoEnvio with _$ResultadoEnvio {
  const factory ResultadoEnvio.enviado(int pedido) = Enviado;
  const factory ResultadoEnvio.recusado(String motivo) = Recusado;
}

// trecho de resultado_envio.freezed.dart (gerado)
class Enviado implements ResultadoEnvio {
  const Enviado(this.pedido);
  final int pedido;
  @override
  bool operator ==(Object other) =>
      identical(this, other) ||
      (other.runtimeType == runtimeType && other is Enviado && other.pedido == pedido);
  @override
  int get hashCode => Object.hash(runtimeType, pedido);
}

// na tela
final texto = switch (resultado) {
  Enviado(:final pedido) => 'Pedido $pedido enviado',
  Recusado(:final motivo) => 'Não foi: $motivo',
};"""

ETAPAS_ARQ = [
  dart(L("O app da agenda usa freezed, mas aqui não há build_runner. Escreva à mão o que ele geraria para a EstadoAgenda do contexto: um copyWith que distingue \"não mexa\" de \"ponha null\", igualdade por valor (a lista comparada item a item), um hashCode coerente com ela, uma lista que ninguém altera por fora e o toString no formato do freezed.",
         "The agenda app uses freezed, but there's no build_runner here. Write by hand what it would generate for the EstadoAgenda in the context: a copyWith that tells \"leave it\" from \"set null\", value equality (the list compared item by item), a hashCode consistent with it, a list nobody can change from outside and the toString in freezed's format."),
    FREEZED_INI,
    [teste(L("copyWith sem argumentos mantém tudo", "copyWith with no arguments keeps everything"), "const EstadoAgenda(consultas: ['8h'], erro: 'sem rede').copyWith().toString()", "EstadoAgenda(consultas: [8h], carregando: false, erro: sem rede)"),
     teste(L("copyWith(erro: null) limpa o erro", "copyWith(erro: null) clears the error"), "const EstadoAgenda(erro: 'sem rede').copyWith(erro: null).erro", "null"),
     teste(L("Mudar um campo não mexe nos outros", "Changing one field leaves the others alone"), "const EstadoAgenda(consultas: ['8h'], erro: 'x').copyWith(carregando: true).toString()", "EstadoAgenda(consultas: [8h], carregando: true, erro: x)"),
     teste(L("Listas iguais, estados iguais", "Equal lists, equal states"), "EstadoAgenda(consultas: ['8h', '9h']) == EstadoAgenda(consultas: ['8h', '9h'])", "true"),
     teste(L("Listas diferentes, estados diferentes", "Different lists, different states"), "EstadoAgenda(consultas: ['8h']) == EstadoAgenda(consultas: ['9h'])", "false"),
     teste(L("Erro diferente, estados diferentes", "Different error, different states"), "const EstadoAgenda(erro: 'a') == const EstadoAgenda()", "false"),
     teste(L("Um Set guarda só um de dois estados iguais", "A Set keeps only one of two equal states"), "{EstadoAgenda(consultas: ['8h']), EstadoAgenda(consultas: ['8h'])}.length", "1"),
     teste(L("A lista exposta não aceita mudança", "The exposed list refuses changes"), "(() { try { EstadoAgenda(consultas: ['8h']).consultas.add('9h'); return 'mudou'; } catch (_) { return 'protegida'; } })()", "protegida")],
    FREEZED_SOL,
    L("É isso que mora no **.freezed.dart**. O **copyWith** recebe Object? com um valor sentinela como padrão (o freezed usa a constante freezed): se a pessoa não passou nada, chega o sentinela e o campo fica; se passou null, chega null e o campo é limpo. O **==** compara a lista item a item, e o **hashCode** usa os mesmos campos, senão Set e Map se perdem. A lista sai **imutável** (o freezed usa EqualUnmodifiableListView), então um add por fora estoura em vez de mudar o estado escondido. Ler o gerado ajuda a entender um defeito: se o copyWith não limpa, alguém escreveu o próprio em vez de usar o gerado.",
      "This is what lives in **.freezed.dart**. **copyWith** takes Object? with a sentinel default (freezed uses the freezed constant): if nothing was passed, the sentinel arrives and the field stays; if null was passed, null arrives and the field is cleared. **==** compares the list item by item, and **hashCode** uses the same fields, otherwise Set and Map get lost. The list comes out **unmodifiable** (freezed uses EqualUnmodifiableListView), so an add from outside throws instead of changing hidden state. Reading the generated code helps with bugs: if copyWith won't clear, someone wrote their own instead of using the generated one."),
    [L("Como o copyWith sabe a diferença entre receber null e não receber nada, se os dois chegam como ausência de valor?", "How can copyWith tell receiving null from receiving nothing, if both look like no value?"),
     L("Um padrão que ninguém passaria de propósito resolve a primeira parte; igualdade e hash precisam olhar os mesmos campos, e a lista precisa sair protegida.", "A default nobody would pass on purpose solves the first part; equality and hash must look at the same fields, and the list must come out protected.")],
    contexto=codigo(FREEZED_FONTE, L("estado_agenda.dart", "estado_agenda.dart")),
    exige=[regra_codigo(r"operator\s*==", "A classe define ==.", "The class defines ==."),
           regra_codigo(r"hashCode", "A classe define hashCode.", "The class defines hashCode.")],
    preludio=FREEZED_PRE),
  escolha(L("No app de pedidos, ResultadoEnvio é uma união do freezed. Lendo o código gerado e o switch da tela, o que acontece quando alguém acrescenta um terceiro caso, ResultadoEnvio.agendado?", "In the orders app, ResultadoEnvio is a freezed union. Reading the generated code and the screen's switch, what happens when someone adds a third case, ResultadoEnvio.agendado?"),
    [(L("O switch da tela deixa de compilar até ganhar o caso Agendado, porque a classe é sealed", "The screen's switch stops compiling until it gets an Agendado case, because the class is sealed"), True, L("Isso: sealed torna o switch exaustivo, e o compilador aponta cada lugar que falta.", "Right: sealed makes the switch exhaustive, and the compiler points to each place that's missing.")),
     (L("O switch compila, e na hora de rodar o caso novo cai no primeiro braço, o de Enviado", "The switch compiles, and at runtime the new case falls into the first arm, the Enviado one"), False, L("Padrões de tipo não casam com outro tipo; e com sealed nem chega a compilar.", "Type patterns don't match another type; and with sealed it doesn't even compile.")),
     (L("O build_runner acrescenta sozinho o caso novo ao switch da tela quando gera de novo", "build_runner adds the new case to the screen's switch on its own when it generates again"), False, L("O gerador só escreve o .freezed.dart; o seu código continua sendo seu.", "The generator only writes the .freezed.dart; your code is still yours."))],
    L("Uma união do freezed 3 é uma **sealed class** com uma subclasse gerada por caso (Enviado, Recusado), cada uma com **==** por valor. O **switch** com padrões como Enviado(:final pedido) é exaustivo: caso novo vira erro de compilação em cada tela que esqueceu dele, em vez de um defeito em produção.", "A freezed 3 union is a **sealed class** with one generated subclass per case (Enviado, Recusado), each with value **==**. The **switch** with patterns like Enviado(:final pedido) is exhaustive: a new case becomes a compile error in every screen that forgot it, instead of a bug in production."),
    [L("O que a palavra sealed promete ao compilador sobre as subclasses?", "What does the word sealed promise the compiler about the subclasses?"), L("Pense em quem descobre o caso esquecido: o compilador, o teste ou a pessoa usando o app.", "Think about who finds the forgotten case: the compiler, the test or the person using the app.")],
    contexto=codigo(UNIAO_GERADA, L("resultado_envio.dart", "resultado_envio.dart"))),
  classificar(L("O app da cooperativa cresceu e virou um monorepo com pacotes. Onde fica cada coisa?", "The cooperative app grew into a monorepo with packages. Where does each thing go?"),
    [("app", L("app (a casca)", "app (the shell)")), ("feat", L("pacote de funcionalidade", "feature package")), ("core", L("pacote core", "core package")), ("raiz", L("pubspec da raiz", "root pubspec"))],
    [(L("A composição que monta repositórios e ViewModels e escolhe a URL da API", "The composition that wires repositories and ViewModels and picks the API URL"), "app"),
     (L("O GoRouter com as rotas de todas as funcionalidades", "The GoRouter with every feature's routes"), "app"),
     (L("As telas, o ViewModel e o repositório da agenda do posto", "The health post agenda's screens, ViewModel and repository"), "feat"),
     (L("O cliente HTTP com o token, usado por pedidos e pela agenda", "The HTTP client with the token, used by orders and by the agenda"), "core"),
     (L("Os tokens de cor e os widgets base que todas as telas usam", "The colour tokens and base widgets every screen uses"), "core"),
     (L("A lista workspace: com o caminho de cada pacote do repositório", "The workspace: list with the path of each package in the repo"), "raiz")],
    L("As dependências apontam para dentro: **funcionalidades dependem do core**, e o core não conhece nenhuma funcionalidade; uma funcionalidade também não importa a outra. Quem junta tudo é o **app**, com a composição e o roteador. Com **pub workspaces** (Dart 3.6 em diante), o pubspec da raiz lista os pacotes em workspace: e cada pacote declara resolution: workspace, então um único pub get resolve tudo com as mesmas versões. O **melos** (a partir da 7) roda em cima disso para scripts, versões e publicação.", "Dependencies point inwards: **features depend on core**, and core knows no feature; one feature doesn't import another either. The **app** puts everything together, with the composition and the router. With **pub workspaces** (Dart 3.6 onwards), the root pubspec lists the packages under workspace: and each package declares resolution: workspace, so a single pub get resolves everything with the same versions. **melos** (from version 7) runs on top of that for scripts, versions and publishing."),
    [L("Pergunte: quem precisa conhecer todos os outros, e quem não deveria conhecer ninguém?", "Ask: who needs to know all the others, and who should know nobody?"), L("Algo usado por duas funcionalidades não pode morar dentro de uma delas.", "Something used by two features can't live inside one of them.")]),
  escolha(L("Na revisão do monorepo, três propostas para entregar o RepositorioAgenda ao AgendaViewModel. Qual mantém o teste simples e o acoplamento visível?", "In the monorepo review, three proposals for handing RepositorioAgenda to AgendaViewModel. Which keeps the test simple and the coupling visible?"),
    [(L("O ViewModel chama GetIt.I<RepositorioAgenda>() dentro de carregar(), e o teste registra um falso antes", "The ViewModel calls GetIt.I<RepositorioAgenda>() inside carregar(), and the test registers a fake first"), False, L("Funciona, mas a dependência fica escondida no corpo e o teste precisa lembrar de registrar e limpar o localizador.", "It works, but the dependency is hidden in the body and the test must remember to register and reset the locator.")),
     (L("O ViewModel cria o próprio RepositorioAgenda(ClienteHttp()) no construtor, sem nada vindo de fora", "The ViewModel creates its own RepositorioAgenda(ClienteHttp()) in the constructor, with nothing from outside"), False, L("Aí não há como trocar por um falso: o teste vai à rede.", "Then there's no way to swap in a fake: the test hits the network.")),
     (L("O construtor recebe o repositório; o app passa o real na composição e o teste passa um falso", "The constructor takes the repository; the app passes the real one in the composition and the test a fake"), True, L("Isso: a dependência aparece na assinatura e cada teste monta o que precisa.", "Right: the dependency shows in the signature and each test builds what it needs."))],
    L("**Injeção pelo construtor** deixa a dependência na assinatura. Um localizador como **get_it** e os **overrides** do Riverpod são formas de fazer a composição no topo; o problema é buscar a peça escondido no meio do código, longe do construtor.", "**Constructor injection** keeps the dependency in the signature. A locator like **get_it** and Riverpod **overrides** are ways of doing the composition at the top; the trouble is fetching the piece hidden in the middle of the code, far from the constructor."),
    [L("Em qual proposta dá para ver, só pela assinatura, do que o ViewModel precisa?", "In which proposal can you tell, from the signature alone, what the ViewModel needs?"), L("Pense no que o teste precisa preparar e desfazer em cada caso.", "Think about what the test must set up and undo in each case.")]),
]


M.append(missao("m05c", 5, L("A tela de 300 linhas", "The 300-line screen"), "koala",
  L("A TelaCardapio do Pipo tem 300 linhas: faz o GET na API, lê o JSON, calcula o desconto da broa, grava favoritos, decide quando mostrar \"Nenhum pão hoje\" e ainda abre SnackBar. Para testar a mensagem de cardápio vazio, ele desliga o Wi-Fi da padaria. \"E para testar o erro 503?\", pergunta a Koala. O Pipo fica quieto. Ela pega a tesoura: a tela vai virar quatro peças com uma responsabilidade cada.",
    "Pipo's TelaCardapio has 300 lines: it does the GET on the API, reads the JSON, works out the cornbread discount, saves favourites, decides when to show \"No bread today\" and even opens SnackBars. To test the empty menu message, he switches off the bakery Wi-Fi. \"And to test the 503 error?\", Koala asks. Pipo goes quiet. She picks up the scissors: the screen will become four pieces with one responsibility each."),
  L("O guia de arquitetura do Flutter (docs.flutter.dev/app-architecture) separa o app em duas camadas. Na de **interface**, a **View** (os widgets) só desenha o estado e repassa eventos, e o **ViewModel** guarda o estado daquela tela, transforma dados no que ela mostra e expõe comandos como carregar(). Ele estende **ChangeNotifier**, e a View escuta com **ListenableBuilder**. Na camada de **dados**, o **Repository** é a fonte da verdade de um tipo de dado (cache, nova tentativa, conversão do JSON para Produto) e o **Service** só conversa com o mundo de fora (HTTP, plugin da plataforma), sem guardar estado. As dependências entram pelo **construtor**: no app, uma composição no topo (ou o pacote provider) monta as peças; no teste, você passa um repositório falso. O fluxo é de mão única: eventos descem da View para os dados, e o estado novo sobe. O ViewModel não conhece BuildContext: navegar e mostrar SnackBar é a View reagindo ao estado.",
    "Flutter's architecture guide (docs.flutter.dev/app-architecture) splits the app into two layers. In the **UI** layer, the **View** (the widgets) only draws the state and forwards events, and the **ViewModel** holds that screen's state, turns data into what it shows and exposes commands such as carregar(). It extends **ChangeNotifier**, and the View listens with **ListenableBuilder**. In the **data** layer, the **Repository** is the source of truth for one kind of data (caching, retrying, turning JSON into Produto) and the **Service** only talks to the outside world (HTTP, a platform plugin), holding no state. Dependencies come in through the **constructor**: in the app, a composition at the top (or the provider package) wires the pieces; in a test, you pass a fake repository. The flow is one-way: events go from the View towards the data, and the new state comes back up. The ViewModel doesn't know BuildContext: navigating and showing a SnackBar is the View reacting to state."),
  [termo(L("ViewModel", "ViewModel"), L("Guarda o estado de uma tela e os comandos que a mudam; testável sem Flutter.", "Holds a screen's state and the commands that change it; testable without Flutter.")),
   termo(L("Repository", "Repository"), L("Fonte da verdade de um tipo de dado: busca, guarda em cache e entrega modelos do domínio.", "The source of truth for one kind of data: fetches, caches and hands out domain models.")),
   termo(L("Injeção de dependência", "Dependency injection"), L("Receber as peças de que precisa pelo construtor, em vez de criá-las por dentro.", "Receiving the pieces you need through the constructor, instead of creating them inside."))],
  [classificar(L("Os pedaços da tela de 300 linhas vão para qual peça?", "Which piece does each part of the 300-line screen go to?"),
     [("view", L("View", "View")), ("vm", L("ViewModel", "ViewModel")), ("repo", L("Repository", "Repository")), ("serv", L("Service", "Service"))],
     [(L("Um ListView.builder com um CartaoProduto para cada pão", "A ListView.builder with a CartaoProduto for each loaf"), "view"),
      (L("Desenhar \"Nenhum pão hoje\" com um botão Atualizar", "Drawing \"No bread today\" with a Refresh button"), "view"),
      (L("Decidir que o estado é Vazio quando a lista chega sem itens", "Deciding the state is Vazio when the list arrives with no items"), "vm"),
      (L("Ignorar o segundo toque em Atualizar enquanto a busca anda", "Ignoring the second tap on Refresh while the fetch is running"), "vm"),
      (L("Converter a resposta da API em Produto, com preço em centavos", "Turning the API response into Produto, with the price in cents"), "repo"),
      (L("Devolver o cardápio da manhã guardado quando a rede cai", "Returning the morning's saved menu when the network drops"), "repo"),
      (L("Fazer o GET em /cardapio com o token e devolver o JSON cru", "Doing the GET on /cardapio with the token and returning the raw JSON"), "serv")],
     L("**View** desenha; **ViewModel** decide o que a tela mostra e controla os comandos; **Repository** entrega dados do domínio e cuida de cache; **Service** só fala com o mundo de fora.", "The **View** draws; the **ViewModel** decides what the screen shows and controls commands; the **Repository** delivers domain data and handles caching; the **Service** only talks to the outside world."),
     [L("Pergunte: isso é desenho, decisão da tela, dado do app ou conversa com fora?", "Ask: is this drawing, a screen decision, app data or talking to the outside?"),
      L("JSON cru é do Service; Produto pronto é do Repository.", "Raw JSON belongs to the Service; a finished Produto belongs to the Repository.")]),
   dart(L("Escreva o CardapioViewModel. O repositório entra pelo construtor, e os testes passam um falso que demora 5 ms, devolve o que você quiser ou falha com HTTP 503. Cumpra as três regras do comentário.",
          "Write CardapioViewModel. The repository comes in through the constructor, and the tests pass a fake that takes 5 ms, returns whatever you like or fails with HTTP 503. Meet the three rules in the comment."),
     VM_INI,
     [teste(L("Dois pães: Pronto (2)", "Two loaves: Pronto (2)"), 'await (() async { final vm = CardapioViewModel(RepoFalso(doDia)); await vm.carregar(); return descrever(vm.estado); })()', "Pronto (2)"),
      teste(L("Lista vazia vira Vazio", "An empty list becomes Vazio"), 'await (() async { final vm = CardapioViewModel(RepoFalso([])); await vm.carregar(); return descrever(vm.estado); })()', "Vazio"),
      teste(L("Erro 503 vira Falhou, sem exceção escapando", "A 503 error becomes Falhou, with no exception escaping"), 'await (() async { final vm = CardapioViewModel(RepoFalso([], erro: true)); await vm.carregar(); return vm.estado is Falhou; })()', "true"),
      teste(L("A mensagem é para gente, não o texto técnico", "The message is for people, not the technical text"), 'await (() async { final vm = CardapioViewModel(RepoFalso([], erro: true)); await vm.carregar(); final e = vm.estado; return e is Falhou && !(e as Falhou).mensagem.contains("503") && !(e as Falhou).mensagem.contains("Exception"); })()', "true"),
      teste(L("Quem escuta vê Carregando e depois Pronto", "Listeners see Carregando and then Pronto"), 'await (() async { final vm = CardapioViewModel(RepoFalso(doDia)); final vistos = gravar(vm); await vm.carregar(); return vistos; })()', "[Carregando, Pronto]"),
      teste(L("Tentar de novo depois da falha", "Retrying after the failure"), 'await (() async { final r = RepoFalso(doDia, erro: true); final vm = CardapioViewModel(r); await vm.carregar(); r.erro = false; final vistos = gravar(vm); await vm.carregar(); return vistos; })()', "[Carregando, Pronto]"),
      teste(L("Dois toques seguidos em Atualizar: uma ida à rede", "Two quick taps on Refresh: one trip to the network"), 'await (() async { final r = RepoFalso(doDia); final vm = CardapioViewModel(r); await Future.wait([vm.carregar(), vm.carregar()]); return r.chamadas; })()', "1"),
      teste(L("Terminada a busca, atualizar de novo vai à rede", "Once the fetch ends, refreshing again goes to the network"), 'await (() async { final r = RepoFalso(doDia, erro: true); final vm = CardapioViewModel(r); await vm.carregar(); await vm.carregar(); return r.chamadas; })()', "2")],
     VM_SOL,
     L("Um campo **_buscando** barra a segunda chamada; o **finally** o libera mesmo quando dá erro (sem isso, depois de uma falha a tela nunca mais atualiza). O estado passa por Carregando com **notifyListeners**, e a resposta vira Vazio, Pronto ou Falhou com uma mensagem que a Dona Lurdes entende. Pegue a exceção que você espera (**on ApiException**); um erro de programação deve continuar aparecendo no relatório de falhas. Nada disso precisou de Flutter, de rede ou de Wi-Fi desligado: é o ganho da injeção pelo construtor.",
       "A **_buscando** field blocks the second call; **finally** releases it even when there's an error (without it, after one failure the screen never refreshes again). The state goes through Carregando with **notifyListeners**, and the answer becomes Vazio, Pronto or Falhou with a message Dona Lurdes understands. Catch the exception you expect (**on ApiException**); a programming error should still show up in the crash report. None of this needed Flutter, a network or the Wi-Fi switched off: that's the payoff of constructor injection."),
     [L("Quem escuta precisa ver a tela esperando antes da resposta chegar; e a espera pode terminar em exceção.", "Listeners need to see the screen waiting before the answer arrives; and the wait may end in an exception."),
      L("Uma marca diz se já há busca em andamento e precisa ser liberada mesmo quando dá erro; lista vazia não é erro, e só a exceção esperada vira mensagem.", "A flag says whether a fetch is already running and must be released even on error; an empty list isn't an error, and only the expected exception becomes a message.")]),
   ETAPA_ESTADOS,
   linha(L("Este ViewModel funciona, mas os testes dele quebram com \"Null check operator used on a null value\" e ele decide uma coisa que é da tela. Qual linha?", "This ViewModel works, but its tests crash with \"Null check operator used on a null value\" and it decides something that belongs to the screen. Which line?"),
     VM_NAVEGA, 15,
     L("Navegar é **reação da View** ao estado: quando ele vira Pronto, a View faz context.go('/recibo'). Com a navegação dentro do ViewModel, ele depende de um navegador global que não existe no teste (currentState é null) e esconde o fluxo de quem lê a tela.", "Navigating is the **View reacting** to state: when it becomes Pronto, the View does context.go('/recibo'). With navigation inside the ViewModel, it depends on a global navigator that doesn't exist in the test (currentState is null) and hides the flow from whoever reads the screen."),
     [L("O que no ViewModel só existe quando há um app Flutter rodando?", "What in the ViewModel only exists when a Flutter app is running?"), L("Procure o operador ! num objeto global.", "Look for the ! operator on a global object.")],
     porques={1: L("Declarar a key não quebra nada sozinho; o problema é o ViewModel usá-la.", "Declaring the key breaks nothing on its own; the problem is the ViewModel using it."),
              12: L("Esperar o repositório é papel do ViewModel; ele foi injetado e o teste passa um falso.", "Awaiting the repository is the ViewModel's job; it was injected and the test passes a fake.")}),
   escolha(L("Dona Lurdes corrige o nome no cadastro, mas a mensagem \"Nome obrigatório\" não some. O ViewModel usa este copyWith. Por quê?", "Dona Lurdes corrects the name on the sign-up form, but the \"Name required\" message won't go away. The ViewModel uses this copyWith. Why?"),
     [(L("O notifyListeners não avisa os ouvintes quando o único campo que mudou é um campo que aceita nulo", "notifyListeners doesn't notify listeners when the only field that changed is a nullable one"), False, L("notifyListeners avisa sempre; o estado novo é que veio com o erro antigo.", "notifyListeners always notifies; the new state is what came with the old error.")),
      (L("Com erro ?? this.erro, passar null é igual a não passar, e o erro antigo é copiado", "With erro ?? this.erro, passing null is the same as not passing it, so the old error is copied"), True, L("Isso: o copyWith ingênuo não sabe limpar um campo.", "Right: the naive copyWith can't clear a field.")),
      (L("Classes const não podem ter campos String? que mudam de valor depois de criadas", "Const classes can't have String? fields whose value is meant to change after the object is created"), False, L("Nada muda depois de criado: cada copyWith cria um objeto novo.", "Nothing changes after creation: every copyWith creates a new object."))],
     L("O copyWith com **??** não distingue \"não mexa\" de \"ponha null\". Dê um jeito explícito de limpar: um parâmetro bool limparErro, ou receber o campo como função (String? Function()? erro). Pacotes de geração como freezed resolvem isso por você.", "A copyWith with **??** can't tell \"leave it\" from \"set null\". Give an explicit way to clear: a bool limparErro parameter, or take the field as a function (String? Function()? erro). Code generators like freezed solve this for you."),
     [L("O que null ?? this.erro devolve?", "What does null ?? this.erro return?"), L("Passar null e não passar nada caem no mesmo lugar.", "Passing null and passing nothing end up in the same place.")],
     contexto=codigo(COPYWITH, L("cadastro_view_model.dart", "cadastro_view_model.dart"))),
   escolha(L("O Pipo quer testar a mensagem \"Nenhum pão hoje\" sem desligar o Wi-Fi. Como você monta isso com o CardapioViewModel?", "Pipo wants to test the \"No bread today\" message without switching off the Wi-Fi. How do you set that up with CardapioViewModel?"),
     [(L("Criar o ViewModel com um repositório falso que devolve lista vazia, e conferir o estado", "Create the ViewModel with a fake repository returning an empty list, and check the state"), True, L("Isso: rápido, sem rede e repetível.", "Right: fast, network-free and repeatable.")),
      (L("Rodar o teste num emulador em modo avião, com o repositório de verdade apontando para a API", "Run the test on an emulator in flight mode, with the real repository pointing at the API"), False, L("Testa erro de rede, não lista vazia; e é lento e instável.", "It tests a network error, not an empty list; and it's slow and flaky.")),
      (L("Trocar o repositório global por um vazio no começo do teste e voltar o original no fim", "Swap the global repository for an empty one at the start of the test and restore it at the end"), False, L("Estado global escondido: um teste vaza no outro quando rodam juntos.", "Hidden global state: one test leaks into another when they run together."))],
     L("Com **injeção pelo construtor**, cada teste monta o ViewModel com o falso de que precisa: vazio, lento, com 503. Nada global para trocar e destrocar.", "With **constructor injection**, each test builds the ViewModel with the fake it needs: empty, slow, with a 503. Nothing global to swap and swap back."),
     [L("Qual opção não depende de rede nenhuma?", "Which option depends on no network at all?"), L("O construtor já recebe o repositório.", "The constructor already takes the repository.")])] + ETAPAS_ARQ,
  escolha(L("No app do posto, a aba Agenda e o aviso da tela inicial mostram a próxima consulta, cada um com o seu ViewModel. A pessoa remarca na Agenda e o aviso continua com o horário antigo. Onde você corrige?", "In the health post app, the Agenda tab and the home screen notice both show the next appointment, each with its own ViewModel. The person reschedules in Agenda and the notice keeps the old time. Where do you fix it?"),
     [(L("No ViewModel da Agenda, que chama o ViewModel do Início e manda ele recarregar depois de remarcar", "In the Agenda ViewModel, which calls the Home ViewModel and tells it to reload after rescheduling"), False, L("ViewModels presos um ao outro: cada tela nova que mostrar consultas vira mais uma chamada.", "ViewModels tied to each other: every new screen showing appointments becomes one more call.")),
      (L("No repositório de consultas, como fonte única: ele avisa a mudança e os dois ViewModels escutam", "In the appointments repository, the single source: it announces changes and both ViewModels listen"), True, L("Isso: uma fonte da verdade, e cada tela reage a ela.", "Right: one source of truth, and each screen reacts to it.")),
      (L("Num ViewModel único para o app inteiro, guardando consultas, carrinho, login e todas as telas", "In a single ViewModel for the whole app, holding appointments, cart, login and every screen"), False, L("Vira a tela de 300 linhas de novo, só que maior.", "It becomes the 300-line screen again, only bigger."))],
     L("Dado compartilhado mora no **Repository**, a fonte da verdade. Ele expõe as mudanças (um Stream ou um Listenable) e cada ViewModel escuta e monta o estado da sua tela.", "Shared data lives in the **Repository**, the source of truth. It exposes changes (a Stream or a Listenable) and each ViewModel listens and builds its own screen's state."),
     [L("Quem é a fonte da verdade das consultas?", "Who is the source of truth for appointments?"), L("Evite que ViewModels conversem entre si.", "Avoid ViewModels talking to each other.")]),
  L("**View** desenha e repassa eventos; **ViewModel** guarda o estado da tela e os comandos; **Repository** é a fonte da verdade; **Service** fala com fora. Tudo entra pelo **construtor**, e o teste passa falsos.", "The **View** draws and forwards events; the **ViewModel** holds the screen's state and commands; the **Repository** is the source of truth; the **Service** talks to the outside. Everything comes in through the **constructor**, and tests pass fakes."),
  [escolha(L("Os testes do ViewModel de horários do ônibus levam 4 s cada, porque o repositório verdadeiro chama a API de homologação, e às vezes falham sozinhos. O que muda?", "The bus timetable ViewModel's tests take 4 s each, because the real repository calls the staging API, and they sometimes fail on their own. What changes?"),
     [(L("Aumentar o tempo limite dos testes para 30 s, para a API lenta ter tempo de responder", "Raise the test timeout to 30 s, so the slow API has time to answer"), False, L("Fica mais lento e continua dependendo de uma API que oscila.", "It gets slower and still depends on an API that wobbles.")),
      (L("Passar ao ViewModel um repositório falso que responde na hora, um para cada cenário", "Pass the ViewModel a fake repository that answers at once, one per scenario"), True, L("Isso: o teste do ViewModel testa o ViewModel, não a rede.", "Right: the ViewModel test tests the ViewModel, not the network.")),
      (L("Rodar esses testes só uma vez por semana, à noite, quando a API está mais livre", "Run those tests only once a week, at night, when the API is less busy"), False, L("Defeito novo passa a semana inteira escondido.", "A new bug stays hidden for a whole week."))],
     L("Injeção pelo construtor deixa o teste **rápido e determinístico**. A API de verdade fica para poucos testes de integração.", "Constructor injection makes the test **fast and deterministic**. The real API is left for a few integration tests."),
     [L("O que o teste do ViewModel deveria conferir?", "What should the ViewModel test check?"), L("O repositório é um parâmetro.", "The repository is a parameter.")]),
   REV_M05C],
  resumo=L("A tela de 300 linhas do Pipo mistura HTTP, regras e widgets, e não dá para testar o cardápio vazio sem desligar o Wi-Fi.", "Pipo's 300-line screen mixes HTTP, rules and widgets, and the empty menu can't be tested without switching off the Wi-Fi.")))

M.append(M05D)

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

PILHA_BASE = r"""import 'dart:async';

// Uma pilha de rotas de treino, com as regras do Navigator:
// push põe por cima e devolve um Future que só termina quando ESSA rota sai;
// pop tira a de cima e entrega o resultado (null se veio do voltar do sistema).
class Rota {
  Rota(this.nome);
  final String nome;
  final Completer<Object?> fim = Completer<Object?>();
}
"""

PILHA_INI = PILHA_BASE + r"""
class Pilha {
  final List<Rota> _rotas = [Rota('inicio')];

  List<String> get nomes => [for (final r in _rotas) r.nome];
  bool get podeVoltar => _rotas.length > 1;

  Future<T?> push<T>(String nome) async {
    _rotas.add(Rota(nome));
    return null;
  }

  // Na primeira rota, pop não faz nada (no app, quem decide sair é o sistema).
  void pop([Object? resultado]) {
    _rotas.removeLast();
  }

  // O gesto ou o botão voltar do sistema: um pop sem resultado.
  void voltarDoSistema() => pop();

  // Pedido concluído: tira tudo até sobrar a primeira rota e põe `nome` por cima,
  // como pushAndRemoveUntil(..., (rota) => rota.isFirst).
  void concluirCom(String nome) {
    _rotas.add(Rota(nome));
  }
}
"""

PILHA_SOL = PILHA_BASE + r"""
class Pilha {
  final List<Rota> _rotas = [Rota('inicio')];

  List<String> get nomes => [for (final r in _rotas) r.nome];
  bool get podeVoltar => _rotas.length > 1;

  Future<T?> push<T>(String nome) async {
    final rota = Rota(nome);
    _rotas.add(rota);
    final resultado = await rota.fim.future;
    return resultado as T?;
  }

  void pop([Object? resultado]) {
    if (!podeVoltar) return;
    final rota = _rotas.removeLast();
    rota.fim.complete(resultado);
  }

  void voltarDoSistema() => pop();

  void concluirCom(String nome) {
    while (podeVoltar) {
      pop();
    }
    _rotas.add(Rota(nome));
  }
}
"""

# ---------- m06a: abas com go_router ----------
_ABAS_PRE = r"""// Já pronto: as telas de cada aba. O Contador de pães guarda estado (um State);
// se a aba for desmontada, ele volta a zero.
class ContadorPaes extends StatefulWidget {
  const ContadorPaes({super.key});
  @override
  State<ContadorPaes> createState() => _ContadorPaesState();
}

class _ContadorPaesState extends State<ContadorPaes> {
  int _n = 0;
  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Text('$_n no carrinho'),
        FilledButton(onPressed: () => setState(() => _n++), child: const Text('Somar pão')),
      ],
    );
  }
}

class ListaPedidos extends StatelessWidget {
  const ListaPedidos({super.key});
  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        ListTile(title: const Text('Pedido 12'), onTap: () => context.go('/pedidos/12')),
        ListTile(title: const Text('Pedido 15'), onTap: () => context.go('/pedidos/15')),
      ],
    );
  }
}

class DetalhePedido extends StatelessWidget {
  const DetalhePedido({super.key, required this.id});
  final String id;
  @override
  Widget build(BuildContext context) => Text('Pedido $id: saiu para entrega');
}"""

_ABAS_INI = r"""import 'package:material_ui/material_ui.dart';

// Hoje cada aba é uma rota solta: trocar de aba troca a tela inteira,
// o contador volta a zero e o detalhe aberto se perde.
Widget casca(Widget corpo, int aba) {
  return Scaffold(
    body: corpo,
    bottomNavigationBar: NavigationBar(
      selectedIndex: aba,
      onDestinationSelected: (i) => roteador.go(i == 0 ? '/inicio' : '/pedidos'),
      destinations: const [
        NavigationDestination(icon: Icon(Icons.bakery_dining), label: 'Início'),
        NavigationDestination(icon: Icon(Icons.shopping_cart), label: 'Pedidos'),
      ],
    ),
  );
}

final roteador = GoRouter(
  initialLocation: '/inicio',
  routes: [
    GoRoute(path: '/inicio', builder: (context, state) => casca(const ContadorPaes(), 0)),
    GoRoute(path: '/pedidos', builder: (context, state) => casca(const ListaPedidos(), 1)),
    GoRoute(path: '/pedidos/:id', builder: (context, state) => casca(DetalhePedido(id: state.pathParameters['id']!), 1)),
  ],
);

class AppKora extends StatelessWidget {
  const AppKora({super.key});
  @override
  Widget build(BuildContext context) => MaterialApp.router(routerConfig: roteador);
}"""

_ABAS_SOL = r"""import 'package:material_ui/material_ui.dart';

final roteador = GoRouter(
  initialLocation: '/inicio',
  routes: [
    StatefulShellRoute.indexedStack(
      builder: (context, state, shell) => Scaffold(
        body: shell,
        bottomNavigationBar: NavigationBar(
          selectedIndex: shell.currentIndex,
          onDestinationSelected: (i) => shell.goBranch(i),
          destinations: const [
            NavigationDestination(icon: Icon(Icons.bakery_dining), label: 'Início'),
            NavigationDestination(icon: Icon(Icons.shopping_cart), label: 'Pedidos'),
          ],
        ),
      ),
      branches: [
        StatefulShellBranch(routes: [
          GoRoute(path: '/inicio', builder: (context, state) => const ContadorPaes()),
        ]),
        StatefulShellBranch(routes: [
          GoRoute(
            path: '/pedidos',
            builder: (context, state) => const ListaPedidos(),
            routes: [
              GoRoute(path: ':id', builder: (context, state) => DetalhePedido(id: state.pathParameters['id']!)),
            ],
          ),
        ]),
      ],
    ),
  ],
);

class AppKora extends StatelessWidget {
  const AppKora({super.key});
  @override
  Widget build(BuildContext context) => MaterialApp.router(routerConfig: roteador);
}"""

ETAPA_ABAS = tela(L("Agora com o go_router. O app ganhou duas abas, Início (com o contador de pães) e Pedidos (lista e detalhe), mas cada aba é uma rota solta: trocar de aba desmonta a outra, o contador volta a zero e o detalhe aberto some. Reescreva o roteador com StatefulShellRoute.indexedStack, um ramo por aba, e o detalhe como rota filha :id dos pedidos (o mesmo endereço que um link /pedidos/12 abriria). O jogo toca em \"Somar pão\", \"Pedidos\", \"Pedido 12\", \"Início\" e \"Pedidos\" antes de conferir: no fim, o detalhe do 12 continua aberto e o contador escondido continua em 1.",
                    "Now with go_router. The app got two tabs, Início (with the bread counter) and Pedidos (list and detail), but each tab is a loose route: switching tabs unmounts the other one, the counter goes back to zero and the open detail disappears. Rewrite the router with StatefulShellRoute.indexedStack, one branch per tab, and the detail as a :id child route of orders (the same address a /pedidos/12 link would open). The game taps \"Somar pão\", \"Pedidos\", \"Pedido 12\", \"Início\" and \"Pedidos\" before checking: at the end, order 12's detail is still open and the hidden counter is still at 1."),
    _ABAS_INI, "AppKora",
    [{"tipo": "textos", "textos": ["1 no carrinho"], "rotulo": L("Depois de ir e voltar duas vezes, o Início ainda mostra 1 no carrinho.", "After going back and forth twice, Home still shows 1 in the cart.")},
     {"tipo": "existe", "filtro": {"w": "IndexedStack"}, "rotulo": L("As abas ficam montadas lado a lado (indexedStack).", "The tabs stay mounted side by side (indexedStack).")},
     {"tipo": "existe", "filtro": {"w": "NavigationBar"}, "rotulo": L("A barra de navegação continua embaixo.", "The navigation bar stays at the bottom.")},
     {"tipo": "sem_estouro", "larguras": [320, 412]}],
    _ABAS_SOL,
    L("Com **StatefulShellRoute.indexedStack**, cada aba é um **ramo** com a própria pilha, e as abas escondidas continuam **montadas**: o State do contador não morre e o ramo de Pedidos lembra que estava no detalhe do 12. **shell.goBranch(i)** troca de aba sem recriar nada; **shell.currentIndex** diz qual está à vista. O detalhe como rota filha **:id** faz o link /pedidos/12 abrir já dentro da aba certa. O custo: tudo o que está montado fica na memória, então abas pesadas pedem cuidado.",
      "With **StatefulShellRoute.indexedStack**, each tab is a **branch** with its own stack, and hidden tabs stay **mounted**: the counter's State doesn't die and the Orders branch remembers it was on order 12's detail. **shell.goBranch(i)** switches tabs without rebuilding anything; **shell.currentIndex** says which one is showing. The detail as a **:id** child route makes the /pedidos/12 link open right inside the correct tab. The cost: everything mounted stays in memory, so heavy tabs need care."),
    [L("Quem guarda o estado de uma aba escondida, se a rota dela sai da árvore?", "Who keeps a hidden tab's state, if its route leaves the tree?"),
     L("Procure a rota de casca que dá uma pilha para cada aba e deixa as escondidas montadas; a barra troca de aba pela própria casca.", "Look for the shell route that gives each tab its own stack and keeps hidden ones mounted; the bar switches tabs through the shell itself.")],
    toques=["Somar pão", "Pedidos", "Pedido 12", "Início", "Pedidos", "Início"],
    exige=[regra_codigo(r"StatefulShellRoute\.indexedStack", "O roteador usa StatefulShellRoute.indexedStack.", "The router uses StatefulShellRoute.indexedStack."),
           regra_codigo(r"goBranch\(", "A barra troca de aba com goBranch.", "The bar switches tabs with goBranch.")],
    preludio=_ABAS_PRE)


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
   dart(L("Escreva a pilha de rotas por dentro. O push precisa devolver um Future que só termina quando aquela rota sai, com o valor do pop. Os testes repetem a Dona Lurdes: escolher o pão, voltar pelo gesto, voltar na primeira tela e concluir o pedido.",
          "Write the route stack from the inside. push must return a Future that only finishes when that route leaves, with the pop's value. The tests replay Dona Lurdes: picking the loaf, going back by gesture, going back on the first screen and finishing the order."),
     PILHA_INI,
     [teste(L("push põe por cima e a lista continua embaixo", "push goes on top and the list stays underneath"), '(() { final p = Pilha(); p.push<String>("cardapio"); p.push<String>("detalhe"); return p.nomes; })()', "[inicio, cardapio, detalhe]"),
      teste(L("O pão escolhido no detalhe chega a quem abriu", "The loaf picked in the detail reaches whoever opened it"), 'await (() async { final p = Pilha(); final f = p.push<String>("detalhe"); p.pop("centeio"); return await f; })()', "centeio"),
      teste(L("Voltar pelo gesto do sistema entrega null", "Going back by system gesture gives null"), 'await (() async { final p = Pilha(); final f = p.push<String>("detalhe"); p.voltarDoSistema(); return await f; })()', "null"),
      teste(L("Resultado tipado: a dose volta como int", "Typed result: the dose comes back as int"), 'await (() async { final p = Pilha(); final f = p.push<int>("dose"); p.pop(10); final d = await f; return d! + 5; })()', "15"),
      teste(L("Na primeira tela, pop não esvazia a pilha", "On the first screen, pop doesn't empty the stack"), '(() { final p = Pilha(); p.pop(); return p.nomes; })()', "[inicio]"),
      teste(L("Pedido concluído: sobra [inicio, recibo]", "Order finished: [inicio, recibo] remains"), '(() { final p = Pilha(); p.push<void>("cardapio"); p.push<void>("detalhe"); p.push<void>("carrinho"); p.concluirCom("recibo"); return p.nomes; })()', "[inicio, recibo]"),
      teste(L("Quem esperava o carrinho removido recebe null", "Whoever awaited the removed cart gets null"), 'await (() async { final p = Pilha(); final f = p.push<String>("carrinho"); p.concluirCom("recibo"); return await f; })()', "null")],
     PILHA_SOL,
     L("Cada rota carrega um **Completer**: o push devolve o future dele e o pop o completa com o resultado. Por isso **await Navigator.push** \"dorme\" até a tela de cima sair, e por isso o voltar do sistema dá **null**: é um pop sem valor. Quem é removido por pushAndRemoveUntil também recebe null. Na primeira rota, pop não faz nada: no app de verdade, quem decide fechar o app é o sistema.",
       "Each route carries a **Completer**: push returns its future and pop completes it with the result. That's why **await Navigator.push** \"sleeps\" until the top screen leaves, and why the system back gives **null**: it's a pop with no value. Routes removed by pushAndRemoveUntil also get null. On the first route, pop does nothing: in the real app, closing the app is the system's call."),
     [L("A classe Rota já tem um Completer chamado fim. Quem espera por ele e quem o completa?", "The Rota class already has a Completer called fim. Who waits for it and who completes it?"),
      L("Quem chama push espera a promessa da rota de cima; quem tira a rota cumpre a promessa, com o resultado. A primeira rota nunca sai.", "Whoever calls push waits on the top route's promise; whoever removes the route fulfils it, with the result. The first route never leaves.")]),
   ETAPA_FILTRO,
   ETAPA_ABAS,
   escolha(L("O Pipo tinha um WillPopScope que decidia, no instante do voltar, se a tela podia sair. Com o app mirando o Android 16, o voltar preditivo vem ligado e esse widget já foi trocado por PopScope. Por que o PopScope pede canPop antes?", "Pipo had a WillPopScope that decided, at the moment of going back, whether the screen could leave. With the app targeting Android 16, predictive back is on and that widget has been replaced by PopScope. Why does PopScope ask for canPop up front?"),
     [(L("Porque o Android 16 não deixa mais os apps barrarem o voltar, e PopScope só registra a saída", "Because Android 16 no longer lets apps block back, and PopScope only logs the exit"), False, L("Barrar continua possível: é para isso que existe canPop: false.", "Blocking is still possible: that's what canPop: false is for.")),
      (L("Para mostrar a prévia do gesto, o sistema precisa saber antes se a tela vai sair", "To show the gesture preview, the system has to know in advance whether the screen will leave"), True, L("Isso: a decisão não pode esperar um Future no meio do gesto.", "Right: the decision can't wait for a Future in the middle of the gesture.")),
      (L("Porque WillPopScope só funcionava no iOS, e o PopScope nasceu para dar suporte ao Android", "Because WillPopScope only worked on iOS, and PopScope was born to support Android"), False, L("WillPopScope funcionava nos dois; o problema é decidir tarde demais.", "WillPopScope worked on both; the problem is deciding too late."))],
     L("No **voltar preditivo**, o sistema mostra a tela de baixo (ou a tela inicial) enquanto o dedo ainda arrasta, então precisa saber **antes** se o voltar vai sair. Apps que miram o Android 16 têm essas animações ligadas e não recebem mais onBackPressed. Por isso **canPop** é um valor declarado no build, e a pergunta \"quer mesmo sair?\" vai no **onPopInvokedWithResult**, depois que o voltar foi barrado.", "With **predictive back**, the system shows the screen below (or the home screen) while the finger is still dragging, so it needs to know **in advance** whether back will leave. Apps targeting Android 16 have those animations on and no longer get onBackPressed. That's why **canPop** is a value declared in build, and the \"are you sure?\" question goes in **onPopInvokedWithResult**, after back has been blocked."),
     [L("O que o sistema mostra enquanto o dedo ainda está arrastando?", "What does the system show while the finger is still dragging?"), L("Um Future não cabe no meio de uma animação de gesto.", "A Future doesn't fit in the middle of a gesture animation.")]),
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
     [(L("Pelo construtor: DetalhePao(pao: p), com o campo pao declarado como final e obrigatório", "Through the constructor: DetalhePao(pao: p), with the pao field declared final and required"), True, L("Isso: explícito, tipado e testável.", "Right: explicit, typed and testable.")),
      (L("Numa variável global paoSelecionado, que a lista preenche antes de chamar o push de navegação", "In a global paoSelecionado variable, which the list fills in before calling push to navigate"), False, L("Fica escondido e quebra com duas telas abertas ou em testes.", "It's hidden and breaks with two screens open or in tests.")),
      (L("Pelo nome da rota em texto, com o pão inteiro convertido em JSON dentro da string", "Through the route name as text, with the whole loaf turned into JSON inside the string"), False, L("Frágil e grande; nome de rota leva identificadores, não objetos.", "Fragile and bulky; route names carry identifiers, not objects."))],
     L("Com o Navigator imperativo, **o construtor é o contrato** da tela: o que ela precisa fica escrito e o compilador confere.", "With the imperative Navigator, **the constructor is the screen's contract**: what it needs is written down and the compiler checks it."),
     [L("Qual opção o compilador consegue conferir?", "Which option can the compiler check?"), L("Evite estado escondido.", "Avoid hidden state.")])],
  escolha(L("Na farmácia, a tela da receita abre uma tela para escolher a dosagem do remédio (5 mg, 10 mg ou 20 mg). O que a tela da receita deve fazer para usar a dosagem escolhida?", "At the pharmacy, the prescription screen opens a screen to choose the medicine's dose (5 mg, 10 mg or 20 mg). What should the prescription screen do to use the chosen dose?"),
     [(L("Ler a dosagem no initState da própria tela da receita, logo depois de abrir a de dosagem", "Read the dose in the prescription screen's own initState, right after opening the dose screen"), False, L("initState já rodou; ele não espera a outra tela.", "initState has already run; it doesn't wait for the other screen.")),
      (L("Fazer await Navigator.push<int>(...) e tratar null como \"a pessoa desistiu de escolher\"", "Do await Navigator.push<int>(...) and treat null as \"the person gave up on choosing a dose\""), True, L("Isso: resultado tipado e o caso de desistir tratado.", "Right: a typed result and the give-up case handled.")),
      (L("Usar pushReplacement para a dosagem e abrir a receita de novo quando a pessoa escolher", "Use pushReplacement for the dose and reopen the prescription when the person chooses"), False, L("A receita original some, com tudo o que já estava preenchido.", "The original prescription disappears, with everything already filled in."))],
     L("O padrão se repete: **push tipado + await + tratar null**. A tela de baixo continua viva e recebe a escolha.", "The pattern repeats: **typed push + await + handle null**. The screen below stays alive and receives the choice."),
     [L("Mesmo padrão da lista de pães.", "Same pattern as the bread list."), L("E se a pessoa voltar sem escolher?", "What if the person goes back without choosing?")]),
  L("O Navigator é uma **pilha**: push mantém a tela de baixo viva, pop devolve resultado, e **voltar pelo sistema devolve null**. Dados entram pelo construtor.", "The Navigator is a **stack**: push keeps the screen below alive, pop returns a result, and **going back through the system returns null**. Data comes in through the constructor."),
  [escolha(L("Na farmácia, depois do login o app faz Navigator.push(Inicio). No início, a pessoa aperta voltar e cai de novo na tela de login, já logada. O que você troca?", "At the pharmacy, after login the app does Navigator.push(Inicio). On the home screen, the person presses back and lands on the login screen again, already logged in. What do you change?"),
     [(L("Pôr PopScope(canPop: false) no início, para o voltar não sair dele", "Put PopScope(canPop: false) on home, so back can't leave it"), False, L("A pessoa não consegue mais sair do app pelo voltar, e o login continua na pilha.", "The person can no longer leave the app with back, and the login is still on the stack.")),
      (L("Abrir o início com pushReplacement, para o login sair da pilha de vez", "Open home with pushReplacement, so the login screen leaves the stack"), True, L("Isso: o login é trocado pelo início, e voltar fecha o app como esperado.", "Right: the login is swapped for home, and back closes the app as expected.")),
      (L("Limpar os campos do login no dispose, para ele aparecer vazio na volta", "Clear the login fields in dispose, so it shows up empty on the way back"), False, L("O login continua aparecendo; só fica vazio.", "The login still shows up; it's just empty."))],
     L("Tela que não deve voltar a aparecer **sai da pilha**: pushReplacement depois do login, pushAndRemoveUntil depois do pagamento.", "A screen that shouldn't reappear **leaves the stack**: pushReplacement after login, pushAndRemoveUntil after payment."),
     [L("O que ficou embaixo do início na pilha?", "What was left under home on the stack?"), L("Mesma ideia do filtro do Pipo, ao contrário.", "Same idea as Pipo's filter, the other way round.")]),
   REV_M06A],
  resumo=L("A lista do Pipo perde o filtro e não diz o que foi adicionado; às vezes o app fecha.", "Pipo's list loses its filter and doesn't say what was added; sometimes the app closes.")))

ROTAS_BASE = r"""// O roteador da vila. Rotas: '/', '/produto/:id', '/consulta/:id/remarcar' (exige login)
// e '/login'. Ids são só dígitos. Qualquer outra coisa é NaoEncontrado.
sealed class Destino {}
class Inicio extends Destino {
  @override
  String toString() => 'inicio';
}
class DetalheProduto extends Destino {
  DetalheProduto(this.id);
  final int id;
  @override
  String toString() => 'produto $id';
}
class Remarcar extends Destino {
  Remarcar(this.consulta);
  final int consulta;
  @override
  String toString() => 'remarcar $consulta';
}
class Login extends Destino {
  @override
  String toString() => 'login';
}
class NaoEncontrado extends Destino {
  @override
  String toString() => 'nao encontrado';
}

bool exigeLogin(String caminho) => caminho.startsWith('/consulta/');
"""

ROTAS_INI = ROTAS_BASE + r"""
Destino resolver(String caminho) {
  final partes = Uri.parse(caminho).pathSegments;
  if (partes.isEmpty) return Inicio();
  if (partes[0] == 'produto') return DetalheProduto(int.parse(partes[1]));
  if (partes[0] == 'login') return Login();
  return NaoEncontrado();
}

// Como o redirect do go_router: devolve para onde ir, ou null para seguir.
// Quem não está logado vai para /login levando o destino em ?de=;
// depois do login, volta para esse destino.
String? redirecionar(String local, {required bool logado}) {
  final uri = Uri.parse(local);
  if (!logado && exigeLogin(uri.path)) return '/login?de=$local';
  if (logado && uri.path == '/login') return uri.queryParameters['de'] ?? '/';
  return null;
}
"""

ROTAS_SOL = ROTAS_BASE + r"""
final _numero = RegExp(r'^\d{1,9}$');

Destino resolver(String caminho) {
  final p = Uri.parse(caminho).pathSegments;
  if (p.isEmpty) return Inicio();
  if (p.length == 2 && p[0] == 'produto' && _numero.hasMatch(p[1])) {
    return DetalheProduto(int.parse(p[1]));
  }
  if (p.length == 3 && p[0] == 'consulta' && p[2] == 'remarcar' && _numero.hasMatch(p[1])) {
    return Remarcar(int.parse(p[1]));
  }
  if (p.length == 1 && p[0] == 'login') return Login();
  return NaoEncontrado();
}

// Só caminho do próprio app: começa com uma barra (não com duas nem com barra invertida)
// e não manda de volta para o login (senão, laço).
bool caminhoInterno(String? s) =>
    s != null && s.startsWith('/') && !s.startsWith('//') && !s.contains('\\') &&
    Uri.parse(s).path != '/login';

String? redirecionar(String local, {required bool logado}) {
  final uri = Uri.parse(local);
  if (!logado && exigeLogin(uri.path)) {
    return '/login?de=${Uri.encodeComponent(local)}';
  }
  if (logado && uri.path == '/login') {
    final de = uri.queryParameters['de'];
    return caminhoInterno(de) ? de : '/';
  }
  return null;
}
"""

PED_BASE = r"""import 'dart:async';

// ---------- Já pronto ----------
class ChangeNotifier {
  final List<void Function()> _ouvintes = [];
  bool _descartado = false;
  final List<String> erros = [];
  void addListener(void Function() f) => _ouvintes.add(f);
  void notifyListeners() {
    if (_descartado) {
      erros.add('A ChangeNotifier was used after being disposed.');
      return;
    }
    for (final f in List.of(_ouvintes)) {
      f();
    }
  }
  void dispose() {
    _descartado = true;
    _ouvintes.clear();
  }
}

class Pedido {
  const Pedido(this.id, this.status);
  final int id;
  final String status;
}

sealed class Carga<T> {}
class Carregando<T> extends Carga<T> {}
class Falhou<T> extends Carga<T> { final String mensagem; Falhou(this.mensagem); }
class Pronto<T> extends Carga<T> { final T dados; Pronto(this.dados); }

class ApiException implements Exception {
  ApiException(this.status);
  final int status;
  @override
  String toString() => 'ApiException: HTTP $status';
}

abstract interface class ApiPedidos {
  Future<Pedido> buscar(int id);
}

const msgNaoExiste = 'Este pedido não existe.';
const msgRede = 'Não deu para carregar o pedido. Tente de novo.';
"""

PED_TESTE = r"""
// ---------- Usado pelos testes: uma API que responde quando o teste mandar ----------
class ApiControlada implements ApiPedidos {
  final Map<String, Completer<String>> pendentes = {};
  int chamadas = 0;
  @override
  Future<Pedido> buscar(int id) async {
    chamadas++;
    final c = Completer<String>();
    pendentes['$id'] = c;
    final status = await c.future;
    if (status == '503') throw ApiException(503);
    return Pedido(id, status);
  }
  void responder(int id, String status) => pendentes['$id']!.complete(status);
  void falhar(int id) => pendentes['$id']!.complete('503');
}

Future<void> esperar() => Future.delayed(const Duration(milliseconds: 2));

String descrever(Carga<Pedido> c) => switch (c) {
  Carregando() => 'Carregando',
  Falhou(:final mensagem) => 'Falhou: $mensagem',
  Pronto(:final dados) => 'Pronto: ${dados.id} ${dados.status}',
};
"""

PED_INI = PED_BASE + r"""
// ---------- Sua parte ----------
// A notificação "seu pedido saiu" abre o link /pedido/:id nesta tela.
// abrirLink lê o id do caminho; abrir busca o pedido. Se a pessoa toca em outra
// notificação com a tela aberta, o pai chama abrir de novo com o id novo
// (é o didUpdateWidget). Quando ela volta, a View chama dispose().
class PedidoViewModel extends ChangeNotifier {
  PedidoViewModel(this._api);
  final ApiPedidos _api;

  Carga<Pedido> estado = Carregando();

  Future<void> abrirLink(String caminho) async {
    final id = int.parse(Uri.parse(caminho).pathSegments[1]);
    await abrir(id);
  }

  Future<void> abrir(int id) async {
    estado = Carregando();
    notifyListeners();
    final pedido = await _api.buscar(id);
    estado = Pronto(pedido);
    notifyListeners();
  }
}
""" + PED_TESTE

PED_SOL = PED_BASE + r"""
class PedidoViewModel extends ChangeNotifier {
  PedidoViewModel(this._api);
  final ApiPedidos _api;

  Carga<Pedido> estado = Carregando();
  int _pedidoDaVez = 0;
  bool _ativo = true;

  Future<void> abrirLink(String caminho) async {
    final p = Uri.parse(caminho).pathSegments;
    final id = p.length == 2 && p[0] == 'pedido' ? int.tryParse(p[1]) : null;
    if (id == null || id <= 0) {
      estado = Falhou(msgNaoExiste);
      notifyListeners();
      return;
    }
    await abrir(id);
  }

  Future<void> abrir(int id) async {
    final minha = ++_pedidoDaVez;
    estado = Carregando();
    notifyListeners();
    Carga<Pedido> novo;
    try {
      novo = Pronto(await _api.buscar(id));
    } on ApiException {
      novo = Falhou(msgRede);
    }
    if (!_ativo || minha != _pedidoDaVez) return;
    estado = novo;
    notifyListeners();
  }

  @override
  void dispose() {
    _ativo = false;
    super.dispose();
  }
}
""" + PED_TESTE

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
  L("Dona Lurdes mandou no grupo da vila o link kora.app/produto/42, o bolo de fubá da semana. Quem toca no link cai na tela inicial, ou num erro, ou numa tela de login que nunca termina de carregar. E quem está montando um pedido grande perde tudo ao encostar no gesto de voltar. E a notificação \"seu pedido saiu\" às vezes abre o pedido errado. \"Eu divulgo e o app me sabota\", ela resume. Este é o desafio do ato: estado, ciclo de vida e navegação no mesmo defeito, e você vai decidir e explicar.",
    "Dona Lurdes posted the link kora.app/produto/42, the week's cornmeal cake, in the village group. Whoever taps the link lands on the home screen, or an error, or a login screen that never finishes loading. And whoever is putting together a big order loses everything by brushing the back gesture. And the \"your order is out\" notification sometimes opens the wrong order. \"I promote it and the app sabotages me\", she sums up. This is the act's challenge: state, lifecycle and navigation in the same bug, and you'll decide and explain."),
  L("Com navegação **declarativa** (o pacote **go_router**, mantido pela equipe do Flutter e declarado completo em recursos: recebe correções, não grandes novidades), cada tela é um **endereço**: /produto/:id. Um link de fora (deep link) chega só com a URL, então a tela precisa se montar a partir do **id**, buscando os dados, e tratar id inexistente. O **redirect** decide, antes de montar a rota, se a pessoa precisa ir para outro lugar (login), e tem que devolver **null** quando nada precisa mudar, senão entra em laço. Para voltar ao destino depois do login, leve o endereço em /login?de=, codificado com **Uri.encodeComponent**, e na volta só aceite um **caminho interno** (começa com uma barra, não com duas); sem isso, o seu link vira um **open redirect**, que leva a pessoa a um site de golpe logo depois do login de verdade. Abas com barra inferior em que cada aba guarda a própria pilha são um **StatefulShellRoute**. Para o link abrir o app, o Android precisa de **App Links** (intent-filter + assetlinks.json no domínio) e o iOS de **Universal Links** (Associated Domains + apple-app-site-association). Para não perder o trabalho pela metade, **PopScope** com canPop: false bloqueia o voltar e **onPopInvokedWithResult** pergunta antes de sair.",
    "With **declarative** navigation (the **go_router** package, maintained by the Flutter team and declared feature-complete: it gets fixes, not big new features), every screen is an **address**: /produto/:id. An outside link (deep link) arrives with only the URL, so the screen has to build itself from the **id**, fetching the data, and handle a missing id. **redirect** decides, before building the route, whether the person needs to go elsewhere (login), and must return **null** when nothing needs to change, otherwise it loops. To return to the destination after login, carry the address in /login?de=, encoded with **Uri.encodeComponent**, and on the way back only accept an **internal path** (starting with one slash, not two); without that, your link becomes an **open redirect**, sending the person to a scam site right after the real login. Bottom-bar tabs where each tab keeps its own stack are a **StatefulShellRoute**. For the link to open the app, Android needs **App Links** (intent-filter + assetlinks.json on the domain) and iOS needs **Universal Links** (Associated Domains + apple-app-site-association). To avoid losing half-done work, **PopScope** with canPop: false blocks going back and **onPopInvokedWithResult** asks before leaving."),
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
   dart(L("Escreva o roteador da vila: resolver transforma o caminho no destino, e redirecionar faz o papel do redirect do go_router. Os testes trazem links quebrados, o laço do login, um destino com ? dentro e um golpe: um link de login que tenta mandar a pessoa para outro site depois de entrar.",
          "Write the village router: resolver turns the path into a destination, and redirecionar plays the part of go_router's redirect. The tests bring broken links, the login loop, a destination with a ? inside and a scam: a login link that tries to send the person to another site after signing in."),
     ROTAS_INI,
     [teste(L("/produto/42 abre o bolo", "/produto/42 opens the cake"), 'resolver("/produto/42")', "produto 42"),
      teste(L("/produto/abc não derruba o app", "/produto/abc doesn't crash the app"), 'resolver("/produto/abc")', "nao encontrado"),
      teste(L("/produto sem id", "/produto with no id"), 'resolver("/produto")', "nao encontrado"),
      teste(L("Remarcação da consulta 88", "Rescheduling appointment 88"), 'resolver("/consulta/88/remarcar")', "remarcar 88"),
      teste(L("Deslogado: vai ao login levando o destino inteiro, codificado", "Logged out: goes to login carrying the whole destination, encoded"), 'redirecionar("/consulta/88/remarcar?origem=zap", logado: false)', "/login?de=%2Fconsulta%2F88%2Fremarcar%3Forigem%3Dzap"),
      teste(L("Depois do login, volta ao destino", "After login, goes back to the destination"), 'redirecionar("/login?de=%2Fconsulta%2F88%2Fremarcar%3Forigem%3Dzap", logado: true)', "/consulta/88/remarcar?origem=zap"),
      teste(L("Golpe: de= aponta para outro site", "Scam: de= points to another site"), 'redirecionar("/login?de=https%3A%2F%2Fgolpe.example", logado: true)', "/"),
      teste(L("Golpe disfarçado: //golpe.example", "Disguised scam: //golpe.example"), 'redirecionar("/login?de=%2F%2Fgolpe.example", logado: true)', "/"),
      teste(L("Deslogado já no login: segue, sem laço", "Logged out already on login: carries on, no loop"), 'redirecionar("/login", logado: false)', "null"),
      teste(L("de= aponta para o próprio login: vai para o início, sem laço", "de= points to the login itself: goes home, no loop"), 'redirecionar("/login?de=%2Flogin%3Fde%3D%252Flogin", logado: true)', "/"),
      teste(L("Golpe com barra invertida: /\\golpe.example", "Scam with a backslash: /\\golpe.example"), 'redirecionar("/login?de=%2F%5Cgolpe.example", logado: true)', "/"),
      teste(L("Produto não exige login", "Products don't need login"), 'redirecionar("/produto/42", logado: false)', "null")],
     ROTAS_SOL,
     L("Um link é **texto vindo de fora**: valide antes de usar. O id passa por uma expressão regular, e o que não casa vira NaoEncontrado em vez de exceção. No redirect, **Uri.encodeComponent** protege o destino: sem ele, o ?origem=zap de dentro vira parâmetro do login e se perde. E o retorno só aceita **caminho interno**: começa com uma barra, não com duas (//golpe.example é outro domínio para o navegador). Sem essa checagem, o seu app vira um **open redirect**: o golpista manda kora.app/login?de=... e, depois do login de verdade, a pessoa cai numa página falsa com a cara da padaria.",
       "A link is **text from outside**: validate it before using it. The id goes through a regular expression, and whatever doesn't match becomes NaoEncontrado instead of an exception. In the redirect, **Uri.encodeComponent** protects the destination: without it, the inner ?origem=zap becomes a login parameter and gets lost. And the return only accepts an **internal path**: it starts with one slash, not two (//golpe.example is another domain to the browser). Without that check, your app becomes an **open redirect**: the scammer sends kora.app/login?de=... and, after the real login, the person lands on a fake page dressed up as the bakery."),
     [L("No resolver, desconfie do formato antes de converter qualquer parte. No redirect, o caminho de volta é texto de fora: proteja na ida e confira na volta.", "In resolver, distrust the shape before converting any part. In the redirect, the way back is outside text: protect it on the way out and check it on the way back."),
      L("O id é texto de fora: confira o formato antes de converter. O destino vai codificado na ida e, na volta, só vale se for um caminho interno do app.", "The id is outside text: check its shape before converting. The destination goes encoded on the way out and, on the way back, only counts if it's an internal app path.")]),
   escolha(L("Com itens no carrinho, a Dona Lurdes faz o gesto de voltar. O que acontece com este código?", "With items in the cart, Dona Lurdes does the back gesture. What happens with this code?"),
     [(L("A tela sai na hora e onPopInvokedWithResult recebe didPop verdadeiro, só para registrar", "The screen leaves at once and onPopInvokedWithResult receives didPop true, just to log it"), False, L("Com itens, canPop é falso: a tela não sai sozinha.", "With items, canPop is false: the screen doesn't leave on its own.")),
      (L("O voltar é barrado, o callback recebe didPop falso e a tela sai se ela confirmar no aviso", "Back is blocked, the callback gets didPop false and the screen leaves if she confirms in the dialog"), True, L("Isso: o PopScope segura e a decisão fica com a pessoa.", "Right: PopScope holds it and the decision stays with the person.")),
      (L("A tela fica parada e o aviso não aparece, porque canPop falso desliga o botão voltar", "The screen stays put and the dialog doesn't appear, because canPop false switches the back button off"), False, L("O voltar é interceptado e o callback roda; é ele que abre o diálogo.", "Back is intercepted and the callback runs; that's what opens the dialog."))],
     L("**canPop: false** impede a saída, mas o **onPopInvokedWithResult** é chamado com didPop falso: é o lugar de perguntar e, se a pessoa confirmar (e o context ainda estiver montado), fazer o pop.", "**canPop: false** prevents leaving, but **onPopInvokedWithResult** is called with didPop false: that's the place to ask and, if the person confirms (and the context is still mounted), do the pop."),
     [L("O que canPop diz quando o carrinho não está vazio?", "What does canPop say when the cart isn't empty?"), L("didPop falso quer dizer \"a tentativa foi barrada\".", "didPop false means \"the attempt was blocked\".")],
     contexto=codigo(POPSCOPE, L("tela_pedido.dart", "tela_pedido.dart"))),
   multipla(L("O que é preciso para o link kora.app/produto/42 abrir direto o bolo no app?", "What's needed for the link kora.app/produto/42 to open the cake straight in the app?"),
     [(L("App Links no Android: intent-filter com autoVerify e assetlinks.json publicado no domínio", "App Links on Android: intent-filter with autoVerify and assetlinks.json published on the domain"), True),
      (L("Universal Links no iOS: Associated Domains e apple-app-site-association no domínio", "Universal Links on iOS: Associated Domains and apple-app-site-association on the domain"), True),
      (L("Uma rota /produto/:id que monta a tela a partir do id, buscando os dados", "A /produto/:id route that builds the screen from the id, fetching the data"), True),
      (L("Passar o Produto inteiro no extra, para a tela não precisar buscar nada", "Passing the whole Produto in extra, so the screen doesn't need to fetch anything"), False),
      (L("Um esquema próprio kora:// registrado no app, para o WhatsApp abrir o link https", "A custom kora:// scheme registered in the app, so WhatsApp opens the https link"), False)],
     L("O sistema só entrega o link ao app se o **domínio provar** que o app é dele (assetlinks.json e apple-app-site-association). Dentro do app, a **rota com parâmetro** monta a tela pelo id.", "The system only hands the link to the app if the **domain proves** the app belongs to it (assetlinks.json and apple-app-site-association). Inside the app, the **route with a parameter** builds the screen from the id."),
     [L("Há uma parte em cada plataforma e uma parte dentro do app.", "There's a part on each platform and a part inside the app."), L("Um link https só abre o app quando o domínio confirma quem é o dono.", "An https link only opens the app when the domain confirms who owns it.")]),
   escolha(L("O app ganha barra inferior com Cardápio, Pedidos e Conta. A Dona Lurdes abre o detalhe de um pedido, troca para Cardápio e volta para Pedidos: o detalhe sumiu e a lista voltou ao topo. O que resolve no go_router?", "The app gets a bottom bar with Menu, Orders and Account. Dona Lurdes opens an order's detail, switches to Menu and comes back to Orders: the detail is gone and the list is back at the top. What fixes it in go_router?"),
     [(L("Um ShellRoute comum em volta das três abas, que já guarda a pilha de cada aba sozinho", "A plain ShellRoute around the three tabs, which already keeps each tab's stack by itself"), False, L("O ShellRoute comum divide um navegador só entre as abas: trocar de aba troca a pilha inteira.", "A plain ShellRoute shares a single navigator between the tabs: switching tabs swaps the whole stack.")),
      (L("StatefulShellRoute.indexedStack, com um ramo por aba, cada um com a sua pilha viva", "StatefulShellRoute.indexedStack, with one branch per tab, each with its own live stack"), True, L("Isso: cada aba tem navegador próprio e continua montada quando escondida.", "Right: each tab has its own navigator and stays mounted when hidden.")),
      (L("Trocar de aba com context.push em vez de context.go, empilhando uma aba sobre a outra", "Switch tabs with context.push instead of context.go, stacking one tab on top of another"), False, L("O voltar passaria a atravessar abas, e a pilha cresceria a cada troca.", "Back would start crossing tabs, and the stack would grow with every switch."))],
     L("**StatefulShellRoute** dá a cada aba um **ramo** (StatefulShellBranch) com navegador próprio; o indexedStack mantém as abas escondidas montadas, com rolagem e detalhe abertos. Custo: as abas abertas ficam na memória.", "**StatefulShellRoute** gives each tab a **branch** (StatefulShellBranch) with its own navigator; indexedStack keeps hidden tabs mounted, with scroll position and open detail. Cost: open tabs stay in memory."),
     [L("Quantos navegadores existem quando cada aba guarda a própria pilha?", "How many navigators are there when each tab keeps its own stack?"), L("Procure a rota de \"casca\" que guarda estado.", "Look for the \"shell\" route that keeps state.")]),
   escolha(L("Alguém compartilha kora.app/produto/9999, um produto que saiu do cardápio. O que o app deve mostrar?", "Someone shares kora.app/produto/9999, a product that left the menu. What should the app show?"),
     [(L("A tela inicial, sem aviso, para a pessoa não ver mensagem de erro", "The home screen, with no message, so the person doesn't see an error message"), False, L("A pessoa fica sem entender por que o link não levou ao bolo.", "The person is left not understanding why the link didn't lead to the cake.")),
      (L("A tela de detalhe vazia, com o nome e o preço em branco até o produto voltar", "The detail screen empty, with name and price blank until the product returns"), False, L("Parece travado; não diz que o produto acabou.", "It looks frozen; it doesn't say the product is gone.")),
      (L("Um aviso \"Este produto saiu do cardápio\" e um botão para o cardápio do dia", "A \"This product has left the menu\" screen with a button to see today's menu"), True, L("Isso: explica e oferece um caminho.", "Right: it explains and offers a way forward."))],
     L("Deep link tem que tratar **o id que não existe mais**: diga o que houve e ofereça a saída mais útil.", "A deep link has to handle **the id that no longer exists**: say what happened and offer the most useful way out."),
     [L("Pense em quem tocou no link: o que ela queria?", "Think of who tapped the link: what did they want?"), L("Explique e dê um caminho.", "Explain and give a way forward.")]),
   dart(L("Agora o defeito que junta o ato inteiro. A notificação \"seu pedido saiu\" abre /pedido/12. No 3G da vila, três coisas dão errado: quem volta antes da resposta gera \"A ChangeNotifier was used after being disposed\"; quem toca na notificação do pedido 15 com a tela aberta vê o 12, porque a resposta lenta do 12 chega depois; e um link /pedido/doze derruba o app. Conserte o PedidoViewModel.",
          "Now the bug that ties the whole act together. The \"your order is out\" notification opens /pedido/12. On the village's 3G, three things go wrong: whoever goes back before the answer triggers \"A ChangeNotifier was used after being disposed\"; whoever taps order 15's notification with the screen open sees 12, because 12's slow answer arrives later; and a /pedido/doze link crashes the app. Fix PedidoViewModel."),
     PED_INI,
     [teste(L("O link /pedido/12 mostra o pedido 12", "The /pedido/12 link shows order 12"), 'await (() async { final api = ApiControlada(); final vm = PedidoViewModel(api); final f = vm.abrirLink("/pedido/12"); await esperar(); api.responder(12, "Saiu para entrega"); await f; return descrever(vm.estado); })()', "Pronto: 12 Saiu para entrega"),
      teste(L("Link com id inválido: aviso e nenhuma ida à rede", "Link with an invalid id: a message and no trip to the network"), 'await (() async { final api = ApiControlada(); final vm = PedidoViewModel(api); await vm.abrirLink("/pedido/doze"); return "${descrever(vm.estado)} ${api.chamadas}"; })()', "Falhou: Este pedido não existe. 0"),
      teste(L("Voltou antes da resposta: nada avisa depois do dispose", "Went back before the answer: nothing notifies after dispose"), 'await (() async { final api = ApiControlada(); final vm = PedidoViewModel(api); final f = vm.abrir(12); await esperar(); vm.dispose(); api.responder(12, "Saiu"); await f; return vm.erros.length; })()', "0"),
      teste(L("Trocou para o 15 antes do 12 chegar: a tela fica no 15", "Switched to 15 before 12 arrived: the screen stays on 15"), 'await (() async { final api = ApiControlada(); final vm = PedidoViewModel(api); final f12 = vm.abrir(12); final f15 = vm.abrir(15); await esperar(); api.responder(15, "Embalando"); await f15; api.responder(12, "Saiu"); await f12; return descrever(vm.estado); })()', "Pronto: 15 Embalando"),
      teste(L("Falha da rede vira mensagem, sem exceção escapando", "A network failure becomes a message, with no exception escaping"), 'await (() async { final api = ApiControlada(); final vm = PedidoViewModel(api); final f = vm.abrir(12); await esperar(); api.falhar(12); try { await f; } catch (e) { return "escapou: $e"; } return descrever(vm.estado); })()', "Falhou: Não deu para carregar o pedido. Tente de novo."),
      teste(L("A falha atrasada do 12 não estraga o 15", "12's late failure doesn't spoil 15"), 'await (() async { final api = ApiControlada(); final vm = PedidoViewModel(api); final f12 = vm.abrir(12); final f15 = vm.abrir(15); await esperar(); api.responder(15, "Embalando"); await f15; api.falhar(12); try { await f12; } catch (e) { return "escapou: $e"; } return descrever(vm.estado); })()', "Pronto: 15 Embalando")],
     PED_SOL,
     L("Três mundos, um raciocínio: **toda resposta assíncrona chega num mundo que pode ter mudado**. Do mundo State vem a regra do dispose: depois dele, ninguém avisa nada (_ativo). Da corrida entre pedidos vem o contador **_pedidoDaVez**: cada abrir guarda o seu número, e só a resposta do pedido mais recente vale; as outras são descartadas, com sucesso ou com erro. Do mundo Routes vem a desconfiança do link: int.tryParse e o formato do caminho antes de ir à rede. Na explicação para o comitê, diga também o custo: a resposta descartada já gastou dados; se isso pesar, a API pode oferecer cancelamento.",
       "Three worlds, one line of reasoning: **every async answer arrives in a world that may have changed**. From the State world comes the dispose rule: after it, nothing notifies (_ativo). From the race between orders comes the **_pedidoDaVez** counter: each abrir keeps its own number, and only the latest order's answer counts; the others are dropped, success or error. From the Routes world comes distrust of the link: int.tryParse and the path's shape before going to the network. When explaining it to the committee, also state the cost: the dropped answer has already used data; if that matters, the API can offer cancellation."),
     [L("Você precisa de duas marcas no ViewModel: uma que diz se ele ainda está vivo e outra que diz qual pedido é o da vez.", "You need two markers in the ViewModel: one saying whether it's still alive and one saying which order is current."),
      L("Cada abrir pega uma senha; depois da espera, só segue se o ViewModel ainda estiver vivo e se a senha ainda for a da vez. O link é texto de fora: converta sem deixar quebrar.", "Each abrir takes a ticket; after the wait, it only goes on if the ViewModel is still alive and the ticket is still current. The link is outside text: convert it without letting it crash.")]),
   escolha(L("O comitê da vila pede uma frase sobre a solução de navegação. Qual delas explica o raciocínio e admite uma limitação real?", "The village committee asks for one sentence about the navigation solution. Which one explains the reasoning and admits a real limitation?"),
     [(L("go_router: cada tela vira endereço e o link funciona; limite: a tela busca pelo id e precisa de carregamento", "go_router: every screen is an address and links work; limit: the screen fetches by id and needs loading"), True, L("Isso: decisão justificada e um custo concreto assumido.", "Right: a justified decision and a concrete cost owned up to.")),
      (L("go_router porque é a solução mais moderna e recomendada pela equipe do Flutter, então não traz limitação para a padaria", "go_router because it's the most modern solution and the one recommended by the Flutter team, so it brings no real limitation for the bakery"), False, L("\"Moderno\" não é motivo, e toda escolha tem custo.", "\"Modern\" isn't a reason, and every choice has a cost.")),
      (L("Navigator.push porque é mais simples; limite: pouco importa, já que quase ninguém usa links", "Navigator.push because it's simpler; limit: it hardly matters, since few people use links"), False, L("O caso da Dona Lurdes mostra que links importam.", "Dona Lurdes's case shows links do matter."))],
     L("Uma boa explicação diz **por que** (o problema resolvido) e **o que custa** (buscar pelo id, tratar carregamento e erro). \"Sem limitação\" nunca convence.", "A good explanation says **why** (the problem solved) and **what it costs** (fetching by id, handling loading and error). \"No limitation\" never convinces."),
     [L("Qual frase tem um motivo e um custo?", "Which sentence has a reason and a cost?"), L("Desconfie de \"nenhuma limitação\".", "Be wary of \"no limitation\".")])],
  escolha(L("No posto de saúde, o link kora.app/consulta/88/remarcar exige login. Quem não está logado deve fazer login e cair exatamente na remarcação da consulta 88. Como montar isso?", "At the health post, the link kora.app/consulta/88/remarcar requires login. Someone not logged in should log in and land exactly on rescheduling appointment 88. How do you set that up?"),
     [(L("Redirect para /login?de= com o destino codificado; após o login, ir só se for caminho interno", "Redirect to /login?de= with the destination encoded; after login, go there only if it's an internal path"), True, L("Isso: o destino viaja no endereço, sobrevive ao login e não vira porta para golpe.", "Right: the destination travels in the address, survives the login and doesn't become a door for scams.")),
      (L("Guardar o endereço pedido numa variável global e ler essa variável na tela inicial depois do login", "Store the requested address in a global variable and read it on the home screen after login"), False, L("Some se o app for fechado no meio, e fica escondido de quem lê a rota.", "It's lost if the app closes midway, and hidden from whoever reads the route.")),
      (L("Abrir a remarcação mesmo deslogado e pedir login só quando a pessoa tocar em Salvar", "Open rescheduling even when logged out and ask for login only when the person taps Save"), False, L("Mostra dados de saúde a quem não se identificou.", "It shows health data to someone who hasn't identified themselves."))],
     L("O padrão de **redirect com retorno**: o login recebe para onde voltar no próprio endereço, codificado com Uri.encodeComponent, e só volta para um caminho interno do app; o redirect devolve null quando a pessoa já está no lugar certo.", "The **redirect with return** pattern: the login receives where to go back to in the address itself, encoded with Uri.encodeComponent, and only returns to an internal path in the app; redirect returns null when the person is already in the right place."),
     [L("Onde a informação sobrevive melhor: na memória ou no endereço?", "Where does the information survive best: in memory or in the address?"), L("Dados de saúde não aparecem antes do login.", "Health data doesn't show before login.")]),
  L("Com rotas declarativas, **cada tela é um endereço** montado a partir do id; o redirect devolve **null** quando nada muda; e **PopScope** protege o trabalho pela metade.", "With declarative routes, **every screen is an address** built from the id; redirect returns **null** when nothing changes; and **PopScope** protects half-done work."),
  [escolha(L("O app do ônibus 110 passa o Horario inteiro no extra da rota /horario/:linha. Depois de uma atualização, quem abre o app pelo atalho \"Próximo 110\" na tela inicial do celular vê uma tela vermelha de erro. O que explica?", "The bus 110 app passes the whole Horario in the extra of the /horario/:linha route. After an update, whoever opens the app through the \"Next 110\" shortcut on the phone's home screen sees a red error screen. What explains it?"),
     [(L("O atalho abre o app só com o endereço; o extra vem nulo e a tela não sabe buscar pela linha", "The shortcut brings only the address; extra is null and the screen can't fetch by the line"), True, L("Isso: atalho, link e reabertura só trazem o endereço.", "Right: shortcuts, links and relaunches only bring the address.")),
      (L("A atualização apagou o cache interno do go_router, onde ficavam guardados os objetos de cada rota", "The update wiped go_router's internal cache, which is where each route's objects were being kept"), False, L("O go_router não guarda o extra entre execuções; ele nunca veio no atalho.", "go_router doesn't keep extra between runs; it never came with the shortcut.")),
      (L("Atalhos da tela inicial só abrem a rota /, e qualquer outra rota é recusada pelo sistema", "Home-screen shortcuts only open the / route, and any other route is refused by the system"), False, L("Atalhos podem abrir qualquer endereço; o problema é a tela depender do extra.", "Shortcuts can open any address; the problem is the screen depending on extra."))],
     L("Mesmo raciocínio do bolo de fubá: **a tela se monta pelo que está no endereço** e busca o resto, com carregamento e erro.", "Same reasoning as the cornmeal cake: **the screen builds itself from what's in the address** and fetches the rest, with loading and error."),
     [L("O que um atalho entrega ao app?", "What does a shortcut hand to the app?"), L("extra só existe quando a navegação nasce dentro do app.", "extra only exists when navigation starts inside the app.")]),
   escolha(L("Na farmácia, o redirect manda quem não está logado para /login. Depois de entrar, a pessoa fica presa no login: o botão Entrar funciona, mas a tela não sai. O redirect tem só if (!logado) return '/login'; return null;. O que falta?", "At the pharmacy, redirect sends anyone not logged in to /login. After signing in, the person is stuck on the login: the Sign in button works, but the screen won't leave. The redirect only has if (!logado) return '/login'; return null;. What's missing?"),
     [(L("Devolver null também para quem não está logado, deixando a tela de login decidir sozinha", "Return null for logged-out people too, letting the login screen decide on its own"), False, L("Aí ninguém é mandado ao login, e as telas protegidas ficam abertas.", "Then nobody is sent to login, and protected screens are left open.")),
      (L("Trocar o go_router inteiro por Navigator.pushReplacement, que tira a tela de login da pilha sozinho", "Swap the whole of go_router for Navigator.pushReplacement, which takes the login screen off the stack by itself"), False, L("Troca o roteador inteiro por um caso que o redirect resolve numa linha.", "It swaps the whole router for a case redirect solves in one line.")),
      (L("Se já logado e indo ao /login, devolver o ?de= (ou /), e ouvir a sessão no refreshListenable", "If logged in and heading to /login, return ?de= (or /), and listen to the session via refreshListenable"), True, L("Isso: o redirect tira do login quem entrou, e roda de novo quando a sessão muda.", "Right: redirect takes those who signed in out of login, and runs again when the session changes."))],
     L("O redirect precisa dos **dois sentidos**: quem não entrou vai ao login, quem entrou sai dele. E só roda de novo quando algo avisa: **refreshListenable** ligado à sessão.", "Redirect needs **both directions**: whoever isn't in goes to login, whoever is in leaves it. And it only runs again when something notifies: **refreshListenable** tied to the session."),
     [L("O que o redirect faz com quem já entrou e está no /login?", "What does redirect do with someone already in who is on /login?"), L("E quem avisa o roteador que a sessão mudou?", "And who tells the router the session changed?")]),
   REV_M06B],
  resumo=L("O link do bolo de fubá não abre o bolo, o login entra em laço, o voltar apaga pedidos grandes e a notificação abre o pedido errado.", "The cornmeal cake link doesn't open the cake, the login loops, back erases big orders and the notification opens the wrong order."), desafio=True))


# ---------- código fixo (prelúdio) ----------
# Dublês, classes de apoio e ajudantes dos testes saem do editor: a pessoa lê, mas não edita.
# (A terceira revisão mostrou que, no editor, dava para reescrever o dublê e passar sem resolver nada.)
def _separar_preludios():
    pares = [
        (_EST_BASE + "\n", ""), (_FIL_BASE + "\n", ""), (_CUB_BASE + "\n", ""),
        (_CARDAPIO_BASE, ""), (CASAR_BASE, ""), (RED_BASE, ""), (CICLO_BASE, ""),
        (VM_BASE, VM_TESTE), (PILHA_BASE, ""), (ROTAS_BASE, ""), (PED_BASE, PED_TESTE),
    ]
    for m in M:
        for ex in [*m["etapas"], m["transf"], *m["revisao"]]:
            if ex.get("tipo") not in ("dart", "tela") or ex.get("preludio"):
                continue
            for base, teste in pares:
                if ex["inicial"].startswith(base) and ex["solucao"].startswith(base):
                    cortar = lambda c: (c[len(base):][:-len(teste)] if teste and c.endswith(teste) else c[len(base):]).strip("\n") + "\n"
                    ini, sol = cortar(ex["inicial"]), cortar(ex["solucao"])
                    if base.startswith("import 'package:"):
                        # a tela da pessoa continua começando pelo import do Material (o jogo já tem a biblioteca)
                        imp = base.split("\n", 1)[0] + "\n\n"
                        ini, sol, pre = imp + ini, imp + sol, base.split("\n", 1)[1].strip("\n")
                    else:
                        pre = (base + teste).strip("\n")
                    assert "import " not in ini.replace("import 'package:material_ui/material_ui.dart';", ""), (m["id"], "import no código da pessoa")
                    ex["inicial"], ex["solucao"], ex["preludio"] = ini, sol, pre
                    break

_separar_preludios()
