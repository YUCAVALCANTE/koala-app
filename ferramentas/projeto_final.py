"""Projeto final (GDD): o aplicativo de serviços da vila de Kora. A pessoa MONTA o app, peça por peça, na ordem em
que um app de verdade é construído: modelos, regras de preço, ViewModel, envio de pedidos com rede ruim, cadastro,
tela inicial e testes. Cada tarefa é Dart conferido por comportamento (70 pontos); no fim, três decisões defendidas
sobre os limites do que foi montado (30 pontos). Aprovação a partir de 70."""
from conteudo import L, nota, tabela, codigo, dart, tela, teste, regra_codigo


def op(t, p, porque):
    return {"texto": t, "pontos": p, "porque": porque}


def tarefa(titulo, pontos, ex):
    ex["titulo"] = titulo
    ex["pontos"] = pontos
    return ex


def recusa(expr):
    """Expressão de teste: 'recusou' se `expr` lança FormatException, 'aceitou' se não lança."""
    return f"(() {{ try {{ {expr}; return 'aceitou'; }} on FormatException {{ return 'recusou'; }} }})()"


# ---------------------------------------------------------------- 1. modelos
MODELOS_INI = """// lib/dados/modelos.dart
// A API de demonstração manda JSON. Às vezes vem preço como 7.5, campo faltando ou data em texto livre.
// Um modelo que aceita qualquer coisa espalha o problema pelo app inteiro: recuse aqui, com FormatException.

class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({required this.id, required this.nome, required this.precoCentavos});

  factory Produto.fromJson(Map<String, Object?> j) => Produto(
        id: j['id'] as String,
        nome: j['nome'] as String,
        precoCentavos: j['precoCentavos'] as int,
      );

  Produto copyWith({String? nome, int? precoCentavos}) => this;
}

class Horario {
  final String linha;
  final DateTime saida;
  const Horario(this.linha, this.saida);

  factory Horario.fromJson(Map<String, Object?> j) =>
      Horario(j['linha'].toString(), DateTime.parse(j['saida'] as String));
}
"""

MODELOS_SOL = """// lib/dados/modelos.dart

class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({required this.id, required this.nome, required this.precoCentavos});

  factory Produto.fromJson(Map<String, Object?> j) {
    return switch (j) {
      {'id': String id, 'nome': String nome, 'precoCentavos': int preco}
          when id.isNotEmpty && nome.trim().isNotEmpty && preco >= 0 =>
        Produto(id: id, nome: nome.trim(), precoCentavos: preco),
      _ => throw FormatException('Produto inválido: $j'),
    };
  }

  Produto copyWith({String? nome, int? precoCentavos}) => Produto(
        id: id,
        nome: nome ?? this.nome,
        precoCentavos: precoCentavos ?? this.precoCentavos,
      );

  @override
  bool operator ==(Object other) =>
      other is Produto && other.id == id && other.nome == nome && other.precoCentavos == precoCentavos;

  @override
  int get hashCode => Object.hash(id, nome, precoCentavos);
}

class Horario {
  final String linha;
  final DateTime saida;
  const Horario(this.linha, this.saida);

  factory Horario.fromJson(Map<String, Object?> j) {
    if (j case {'linha': String linha, 'saida': String texto} when linha.isNotEmpty) {
      final saida = DateTime.tryParse(texto);
      if (saida != null) return Horario(linha, saida);
    }
    throw FormatException('Horário inválido: $j');
  }
}
"""

PAO = "{'id': 'p1', 'nome': 'Pão de queijo', 'precoCentavos': 750}"

T1 = tarefa(L("Modelos que recusam JSON ruim", "Models that refuse bad JSON"), 10, dart(
    L("Primeira peça do app: os modelos. A API de demonstração já mandou preço 7.5, nome vazio e saída \"amanhã\". "
      "Reescreva Produto.fromJson e Horario.fromJson com padrões (switch ou if-case) para aceitar só JSON válido e lançar "
      "FormatException no resto; escreva copyWith de verdade e == com hashCode, para o carrinho reconhecer o mesmo produto.",
      "First piece of the app: the models. The demo API has already sent price 7.5, an empty name and departure \"tomorrow\". "
      "Rewrite Produto.fromJson and Horario.fromJson with patterns (switch or if-case) so they accept only valid JSON and throw "
      "FormatException for the rest; write a real copyWith and == with hashCode, so the cart recognises the same product."),
    MODELOS_INI,
    [
        teste(L("JSON válido vira Produto", "Valid JSON becomes a Produto"), f"Produto.fromJson({PAO}).precoCentavos", "750"),
        teste(L("preço 7.5 (reais em vez de centavos) é recusado", "price 7.5 (reais instead of cents) is refused"),
              recusa("Produto.fromJson({'id': 'p1', 'nome': 'Pão', 'precoCentavos': 7.5})"), "recusou"),
        teste(L("preço negativo é recusado", "negative price is refused"),
              recusa("Produto.fromJson({'id': 'p1', 'nome': 'Pão', 'precoCentavos': -100})"), "recusou"),
        teste(L("campo faltando é recusado com FormatException, não com erro de tipo", "a missing field is refused with FormatException, not a type error"),
              recusa("Produto.fromJson({'id': 'p1', 'precoCentavos': 750})"), "recusou"),
        teste(L("nome só com espaços é recusado", "a name of only spaces is refused"),
              recusa("Produto.fromJson({'id': 'p1', 'nome': '   ', 'precoCentavos': 750})"), "recusou"),
        teste(L("copyWith muda só o preço", "copyWith changes only the price"),
              f"(() {{ final p = Produto.fromJson({PAO}); final q = p.copyWith(precoCentavos: 800); return [p.precoCentavos, q.precoCentavos, q.nome, q.id]; }})()",
              "[750, 800, Pão de queijo, p1]"),
        teste(L("dois produtos iguais contam como um no Set", "two equal products count as one in a Set"),
              f"{{Produto.fromJson({PAO}), Produto.fromJson({PAO})}}.length", "1"),
        teste(L("preço diferente não é o mesmo produto", "a different price is not the same product"),
              f"Produto.fromJson({PAO}) == Produto.fromJson({PAO}).copyWith(precoCentavos: 1)", "false"),
        teste(L("Horario lê a saída em ISO 8601", "Horario reads the departure in ISO 8601"),
              "(() { final h = Horario.fromJson({'linha': '110', 'saida': '2026-12-23T07:40:00'}); return [h.linha, h.saida.hour, h.saida.minute]; })()",
              "[110, 7, 40]"),
        teste(L("saída em texto livre é recusada com FormatException", "free-text departure is refused with FormatException"),
              recusa("Horario.fromJson({'linha': '110', 'saida': 'amanhã cedo'})"), "recusou"),
        teste(L("linha como número (110 sem aspas) é recusada", "line as a number (110 without quotes) is refused"),
              recusa("Horario.fromJson({'linha': 110, 'saida': '2026-12-23T07:40:00'})"), "recusou"),
    ],
    MODELOS_SOL,
    L("O padrão de mapa {'precoCentavos': int preco} só casa se a chave existir e o valor for int; 7.5 é double e cai no caso _. "
      "A guarda when confere o que o tipo não diz (preço não negativo, nome não vazio). Recusar na fronteira com FormatException "
      "deixa o repositório tratar um erro só, em vez de um TypeError aparecer numa tela qualquer. copyWith devolve um objeto novo, "
      "e == com hashCode faz o Set e o carrinho reconhecerem o mesmo produto.",
      "The map pattern {'precoCentavos': int preco} only matches if the key exists and the value is an int; 7.5 is a double and falls to the _ case. "
      "The when guard checks what the type doesn't say (non-negative price, non-empty name). Refusing at the boundary with FormatException "
      "lets the repository handle a single error, instead of a TypeError surfacing on some random screen. copyWith returns a new object, "
      "and == with hashCode lets the Set and the cart recognise the same product."),
    [L("Que forma o JSON precisa ter para virar Produto: quais chaves, com que tipo cada uma? E que recurso do Dart 3 confere "
       "chave e tipo de uma vez, caindo num caso \"resto\" quando não bate?",
       "What shape must the JSON have to become a Produto: which keys, each of which type? And which Dart 3 feature checks "
       "key and type at once, falling into a \"rest\" case when it doesn't match?"),
     L("Pense no que o tipo sozinho não garante: um int pode ser negativo, uma String pode ter só espaços, e um texto pode "
       "não ser data. Cada um desses casos precisa cair no mesmo FormatException. E dois objetos com os mesmos campos só "
       "contam como iguais num Set se == e hashCode concordarem.",
       "Think about what the type alone doesn't guarantee: an int can be negative, a String can be only spaces, and a text may "
       "not be a date. Each of those cases has to end in the same FormatException. And two objects with the same fields only "
       "count as equal in a Set if == and hashCode agree.")],
    exige=[regra_codigo(r"switch\s*\(\s*j\s*\)|if\s*\(\s*j\s+case", "Lê o JSON com padrões (switch (j) ou if (j case ...)).", "Reads the JSON with patterns (switch (j) or if (j case ...))."),
           regra_codigo(r"Object\.hash\(|\^", "hashCode combina os campos.", "hashCode combines the fields.")],
    proibe=[regra_codigo(r"\bas\s+(int|String|double|num)\b", "Sem conversão forçada com as (é ela que vira TypeError).", "No forced cast with as (that is what becomes a TypeError).")],
))

# ---------------------------------------------------------------- 2. carrinho
APOIO_PRODUTO = """class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({required this.id, required this.nome, required this.precoCentavos});
}

class ItemCarrinho {
  final Produto produto;
  final int quantidade;
  const ItemCarrinho(this.produto, this.quantidade);
}

const pao = Produto(id: 'pao', nome: 'Pão francês (6)', precoCentavos: 750);
const bolo = Produto(id: 'bolo', nome: 'Bolo de fubá', precoCentavos: 1290);
const remedio = Produto(id: 'dipirona', nome: 'Dipirona 500 mg', precoCentavos: 1545);
"""

CARRINHO_INI = """// lib/dominio/carrinho.dart
// Regras da padaria e da farmácia (a prefeitura assinou embaixo):
//  * dinheiro sempre em centavos int;
//  * o mesmo produto soma quantidade, até 20 por produto;
//  * remover até zero tira o item;
//  * cupom de desconto em %, arredondado para o centavo mais próximo (metade sobe);
//  * frete de 590, grátis quando o valor DEPOIS do desconto chega a 5000; carrinho vazio não paga frete;
//  * o Carrinho é imutável: cada operação devolve um Carrinho novo.

class Carrinho {
  final List<ItemCarrinho> itens;
  Carrinho([List<ItemCarrinho>? itens]) : itens = itens ?? [];

  int quantidadeDe(String id) {
    for (final i in itens) {
      if (i.produto.id == id) return i.quantidade;
    }
    return 0;
  }

  Carrinho adicionar(Produto p, [int quantidade = 1]) {
    itens.add(ItemCarrinho(p, quantidade));
    return this;
  }

  Carrinho remover(String id, [int quantidade = 1]) {
    itens.removeWhere((i) => i.produto.id == id);
    return this;
  }

  int get subtotal => itens.fold(0, (s, i) => s + i.produto.precoCentavos * i.quantidade);

  int desconto(int porcento) => subtotal * porcento ~/ 100;

  int get frete => subtotal > 5000 ? 0 : 590;

  int total({int cupom = 0}) => subtotal - desconto(cupom) + frete;
}

"""

CARRINHO_SOL = """// lib/dominio/carrinho.dart

class Carrinho {
  final List<ItemCarrinho> itens;
  const Carrinho([this.itens = const []]);

  static const maximoPorProduto = 20;

  int quantidadeDe(String id) {
    for (final i in itens) {
      if (i.produto.id == id) return i.quantidade;
    }
    return 0;
  }

  Carrinho adicionar(Produto p, [int quantidade = 1]) {
    final atual = quantidadeDe(p.id);
    final nova = (atual + quantidade).clamp(0, maximoPorProduto);
    if (atual == 0) return Carrinho([...itens, ItemCarrinho(p, nova)]);
    return Carrinho([
      for (final i in itens) i.produto.id == p.id ? ItemCarrinho(i.produto, nova) : i,
    ]);
  }

  Carrinho remover(String id, [int quantidade = 1]) {
    return Carrinho([
      for (final i in itens)
        if (i.produto.id != id)
          i
        else if (i.quantidade > quantidade)
          ItemCarrinho(i.produto, i.quantidade - quantidade),
    ]);
  }

  int get subtotal => itens.fold(0, (s, i) => s + i.produto.precoCentavos * i.quantidade);

  int desconto(int porcento) => (subtotal * porcento + 50) ~/ 100;

  int freteSobre(int valor) => itens.isEmpty || valor >= 5000 ? 0 : 590;

  int total({int cupom = 0}) {
    final comDesconto = subtotal - desconto(cupom);
    return comDesconto + freteSobre(comDesconto);
  }
}

"""

T2 = tarefa(L("Carrinho e regras de preço", "Cart and pricing rules"), 10, dart(
    L("Segunda peça: o carrinho que a padaria e a farmácia usam. O código do Pipo passa no caso feliz, mas a Dona Lurdes "
      "já reclamou de cobrança errada. Corrija o Carrinho seguindo as regras do comentário: imutável, quantidade somada "
      "com limite de 20, desconto arredondado para o centavo mais próximo e frete calculado depois do desconto.",
      "Second piece: the cart the bakery and the pharmacy use. Pipo's code passes the happy path, but Dona Lurdes "
      "has already complained about a wrong charge. Fix the Carrinho following the rules in the comment: immutable, quantities "
      "added up to a limit of 20, discount rounded to the nearest cent and delivery worked out after the discount."),
    CARRINHO_INI,
    [
        teste(L("o mesmo produto soma quantidade num item só", "the same product adds quantity in a single item"),
              "(() { final c = Carrinho().adicionar(pao).adicionar(pao, 2); return [c.itens.length, c.itens.first.quantidade]; })()", "[1, 3]"),
        teste(L("adicionar não muda o carrinho original", "adding doesn't change the original cart"),
              "(() { final vazio = Carrinho(); vazio.adicionar(pao); return vazio.itens.length; })()", "0"),
        teste(L("no máximo 20 do mesmo produto", "at most 20 of the same product"),
              "Carrinho().adicionar(pao, 15).adicionar(pao, 10).quantidadeDe('pao')", "20"),
        teste(L("remover um tira só uma unidade", "removing one takes away just one unit"),
              "Carrinho().adicionar(bolo, 3).remover('bolo').quantidadeDe('bolo')", "2"),
        teste(L("remover até zero tira o item", "removing down to zero takes the item out"),
              "Carrinho().adicionar(bolo, 2).remover('bolo', 2).itens.length", "0"),
        teste(L("subtotal em centavos", "subtotal in cents"),
              "Carrinho().adicionar(pao, 3).adicionar(bolo).subtotal", "3540"),
        teste(L("10% de 3545 centavos arredonda para 355 (metade sobe)", "10% of 3545 cents rounds to 355 (half goes up)"),
              "Carrinho().adicionar(pao, 3).adicionar(bolo).adicionar(const Produto(id: 'bala', nome: 'Bala', precoCentavos: 5)).desconto(10)", "355"),
        teste(L("10% de 3544 arredonda para 354", "10% of 3544 rounds to 354"),
              "Carrinho().adicionar(pao, 3).adicionar(bolo).adicionar(const Produto(id: 'bala', nome: 'Bala', precoCentavos: 4)).desconto(10)", "354"),
        teste(L("exatamente 5000 já tem frete grátis", "exactly 5000 already gets free delivery"),
              "Carrinho().adicionar(const Produto(id: 'cesta', nome: 'Cesta', precoCentavos: 5000)).total()", "5000"),
        teste(L("frete conta depois do desconto: 5500 com 10% vira 4950 + 590", "delivery counts after the discount: 5500 with 10% becomes 4950 + 590"),
              "Carrinho().adicionar(const Produto(id: 'cesta', nome: 'Cesta', precoCentavos: 5500)).total(cupom: 10)", "5540"),
        teste(L("carrinho vazio não paga frete", "an empty cart pays no delivery"), "Carrinho().total()", "0"),
        teste(L("pedido misto da padaria e da farmácia", "mixed order from the bakery and the pharmacy"),
              "Carrinho().adicionar(pao, 2).adicionar(remedio, 2).total(cupom: 5)", "4950"),
    ],
    CARRINHO_SOL,
    L("Cada operação monta uma lista nova com spread e collection-for/if, então o carrinho antigo continua válido (é o que "
      "permite desfazer e comparar estados na tela). (subtotal * porcento + 50) ~/ 100 arredonda metade para cima só com "
      "inteiros; ~/ sozinho trunca e perde um centavo. O frete depende do valor já com desconto: 5500 com 10% fica abaixo de "
      "5000 e volta a pagar frete, o caso que gerou a reclamação.",
      "Each operation builds a new list with spread and collection-for/if, so the old cart stays valid (which is what lets the "
      "screen undo and compare states). (subtotal * porcento + 50) ~/ 100 rounds half up using integers only; ~/ on its own "
      "truncates and loses a cent. Delivery depends on the value after the discount: 5500 with 10% drops below 5000 and pays "
      "delivery again, the case behind the complaint."),
    [L("O teste \"adicionar não muda o carrinho original\" falha: o que o método faz com a lista que já existe? Como devolver "
       "o resultado sem tocar no carrinho de antes?",
       "The \"adding doesn't change the original cart\" test fails: what does the method do to the list that already exists? How "
       "can you return the result without touching the previous cart?"),
     L("Siga o caso da reclamação na mão: 5500 com 10% de desconto. Em que valor o frete deve ser decidido, antes ou depois "
       "do desconto? E arredondar com inteiros pede somar meia unidade antes de dividir.",
       "Follow the complaint case by hand: 5500 with a 10% discount. On which value should delivery be decided, before or after "
       "the discount? And rounding with integers means adding half a unit before dividing.")],
    preludio=APOIO_PRODUTO,
    proibe=[regra_codigo(r"\bdouble\b|\.round\(|\.toDouble\(|(?<!~)/\s*\d", "Dinheiro só com inteiros: sem double, / ou round.", "Money with integers only: no double, / or round."),
            regra_codigo(r"itens\.(add|remove|removeWhere|clear|insert)\(", "O Carrinho não muda a lista: cada operação devolve um Carrinho novo.", "The Carrinho doesn't change the list: every operation returns a new Carrinho.")],
))

# ---------------------------------------------------------------- 3. view model
APOIO_VM = """
// O que o app já tem: Horario, ApiException, ApiKora, Notificador (como o ChangeNotifier) e o apoio dos testes.
class Horario {
  final String linha;
  final DateTime saida;
  const Horario(this.linha, this.saida);
}

class ApiException implements Exception {
  final int status;
  const ApiException(this.status);
  @override
  String toString() => 'ApiException: HTTP $status';
}

abstract interface class ApiKora {
  Future<List<Horario>> horarios(String linha);
}

/// Igual ao ChangeNotifier do Flutter: avisar depois do dispose é erro.
class Notificador {
  final _ouvintes = <void Function()>[];
  bool _descartado = false;
  bool get descartado => _descartado;
  void addListener(void Function() f) => _ouvintes.add(f);
  void notifyListeners() {
    if (_descartado) throw StateError('A ViewModel was used after being disposed.');
    for (final f in List.of(_ouvintes)) {
      f();
    }
  }
  void dispose() {
    _descartado = true;
    _ouvintes.clear();
  }
}

// ---------- apoio dos testes ----------
class ApiFalsa implements ApiKora {
  ApiFalsa(this.respostas);
  final List<Object> respostas; // cada chamada usa a próxima: uma lista de horários ou uma exceção
  int chamadas = 0;
  Completer<void>? trava;
  @override
  Future<List<Horario>> horarios(String linha) async {
    final r = respostas[chamadas < respostas.length ? chamadas : respostas.length - 1];
    chamadas++;
    if (trava != null) await trava!.future;
    if (r is Exception) throw r;
    return [for (final h in r as List) h as Horario];
  }
}

Horario saida(int hora, int minuto) => Horario('110', DateTime(2026, 12, 23, hora, minuto));

String hm(DateTime d) => '${d.hour.toString().padLeft(2, '0')}:${d.minute.toString().padLeft(2, '0')}';

String descrever(Carga<List<Horario>> c) => switch (c) {
      Carregando() => 'carregando',
      Vazio() => 'vazio',
      Falhou() => 'falhou',
      Pronto(:final dados) => 'pronto ${dados.map((h) => hm(h.saida)).join(' ')}',
    };
"""

CARGA = """sealed class Carga<T> {}
class Carregando<T> extends Carga<T> {}
class Falhou<T> extends Carga<T> {
  final String mensagem;
  Falhou(this.mensagem);
}
class Vazio<T> extends Carga<T> {}
class Pronto<T> extends Carga<T> {
  final T dados;
  Pronto(this.dados);
}
"""

VM_INI = """// lib/telas/horarios_view_model.dart
// A tela do ônibus 110 só desenha o estado; quem decide é a ViewModel. O que a equipe já viu em campo:
//  * a pessoa toca duas vezes em "Atualizar" e o app chama a API duas vezes;
//  * a tela fica em branco quando a linha não tem mais saídas hoje;
//  * aparece "ApiException: HTTP 503" para o morador;
//  * a lista vem fora de ordem da API;
//  * quem sai da tela antes da resposta derruba o app ("used after being disposed").

class HorariosViewModel extends Notificador {
  HorariosViewModel(this._api, {this.linha = '110'});
  final ApiKora _api;
  final String linha;

  Carga<List<Horario>> estado = Carregando();

  Future<void> carregar() async {
    try {
      final lista = await _api.horarios(linha);
      estado = Pronto(lista);
    } catch (e) {
      estado = Falhou('$e');
    }
    notifyListeners();
  }

  Future<void> tentarDeNovo() => carregar();
}
"""

VM_SOL = """// lib/telas/horarios_view_model.dart

class HorariosViewModel extends Notificador {
  HorariosViewModel(this._api, {this.linha = '110'});
  final ApiKora _api;
  final String linha;

  Carga<List<Horario>> estado = Carregando();
  Future<void>? _emAndamento;

  Future<void> carregar() => _emAndamento ??= _buscar().whenComplete(() => _emAndamento = null);

  Future<void> _buscar() async {
    _mudar(Carregando());
    Carga<List<Horario>> novo;
    try {
      final lista = [...await _api.horarios(linha)]..sort((a, b) => a.saida.compareTo(b.saida));
      novo = lista.isEmpty ? Vazio() : Pronto(lista);
    } catch (e) {
      novo = Falhou('Não deu para buscar os horários. Confira a internet e toque em Tentar de novo.');
    }
    _mudar(novo);
  }

  void _mudar(Carga<List<Horario>> novo) {
    if (descartado) return; // a pessoa já saiu da tela
    estado = novo;
    notifyListeners();
  }

  Future<void> tentarDeNovo() => carregar();
}
"""


def vm(corpo):
    return f"await (() async {{ {corpo} }})()"


T3 = tarefa(L("ViewModel da tela de horários", "View model for the timetable screen"), 12, dart(
    L("Terceira peça: a ViewModel da tela do ônibus 110, com o estado em Carga (Carregando, Vazio, Falhou, Pronto). "
      "O comentário lista o que a equipe viu em campo. Reescreva carregar para: avisar Carregando e depois o resultado; "
      "não chamar a API de novo enquanto uma busca está em andamento; dar Vazio para lista vazia; ordenar por saída; "
      "mostrar uma mensagem que o morador entende; e não mexer em nada depois do dispose.",
      "Third piece: the view model for the bus 110 screen, with state as Carga (Carregando, Vazio, Falhou, Pronto). "
      "The comment lists what the team saw in the field. Rewrite carregar to: notify Carregando and then the result; "
      "not call the API again while a fetch is in progress; give Vazio for an empty list; sort by departure; "
      "show a message residents understand; and touch nothing after dispose."),
    VM_INI,
    [
        teste(L("avisa Carregando e depois Pronto", "notifies Carregando and then Pronto"),
              vm("final vm = HorariosViewModel(ApiFalsa([[saida(7, 40)]])); final log = <String>[]; vm.addListener(() => log.add(descrever(vm.estado))); await vm.carregar(); return log;"),
              "[carregando, pronto 07:40]"),
        teste(L("lista vem ordenada por saída", "the list comes sorted by departure"),
              vm("final vm = HorariosViewModel(ApiFalsa([[saida(8, 10), saida(6, 55), saida(7, 40)]])); await vm.carregar(); return descrever(vm.estado);"),
              "pronto 06:55 07:40 08:10"),
        teste(L("sem saídas hoje vira Vazio, não lista em branco", "no departures today becomes Vazio, not a blank list"),
              vm("final vm = HorariosViewModel(ApiFalsa([<Horario>[]])); await vm.carregar(); return descrever(vm.estado);"),
              "vazio"),
        teste(L("falha vira Falhou com mensagem para o morador, sem código técnico", "failure becomes Falhou with a message for residents, with no technical code"),
              vm("final vm = HorariosViewModel(ApiFalsa([const ApiException(503)])); await vm.carregar(); final e = vm.estado; return e is Falhou<List<Horario>> && e.mensagem.length > 10 && !e.mensagem.contains('503') && !e.mensagem.contains('Exception');"),
              "true"),
        teste(L("dois toques seguidos chamam a API uma vez só", "two taps in a row call the API only once"),
              vm("final api = ApiFalsa([[saida(7, 40)]])..trava = Completer<void>(); final vm = HorariosViewModel(api); final a = vm.carregar(); final b = vm.carregar(); api.trava!.complete(); await Future.wait([a, b]); return api.chamadas;"),
              "1"),
        teste(L("Tentar de novo depois de falhar busca outra vez e mostra a lista", "Try again after failing fetches again and shows the list"),
              vm("final api = ApiFalsa([const ApiException(503), [saida(7, 40)]]); final vm = HorariosViewModel(api); await vm.carregar(); await vm.tentarDeNovo(); return [api.chamadas, descrever(vm.estado)];"),
              "[2, pronto 07:40]"),
        teste(L("depois que uma busca termina, atualizar busca de novo", "once a fetch is done, refreshing fetches again"),
              vm("final api = ApiFalsa([[saida(7, 40)], [saida(7, 40), saida(8, 10)]]); final vm = HorariosViewModel(api); await vm.carregar(); await vm.carregar(); return descrever(vm.estado);"),
              "pronto 07:40 08:10"),
        teste(L("sair da tela antes da resposta não derruba o app", "leaving the screen before the response doesn't crash the app"),
              vm("final api = ApiFalsa([[saida(7, 40)]])..trava = Completer<void>(); final vm = HorariosViewModel(api); final f = vm.carregar(); vm.dispose(); api.trava!.complete(); await f; return descrever(vm.estado);"),
              "carregando"),
    ],
    VM_SOL,
    L("Guardar o Future em andamento (_emAndamento ??= ...) faz o segundo toque esperar a mesma busca em vez de abrir outra; "
      "whenComplete libera para a próxima atualização. O estado passa por Carregando e chega a Vazio, Falhou ou Pronto, e a "
      "tela só desenha cada caso: o switch exaustivo sobre a sealed Carga obriga a pensar em todos. A mensagem técnica vai "
      "para o registro de falhas, não para o morador. Conferir descartado antes de avisar é o equivalente do if (!mounted) "
      "numa ViewModel: a resposta que chega tarde é ignorada.",
      "Keeping the in-flight Future (_emAndamento ??= ...) makes the second tap wait for the same fetch instead of starting another; "
      "whenComplete frees it for the next refresh. State goes through Carregando and reaches Vazio, Falhou or Pronto, and the "
      "screen just draws each case: an exhaustive switch over the sealed Carga forces you to think about all of them. The technical "
      "message goes to the crash log, not to residents. Checking descartado before notifying is the view model equivalent of "
      "if (!mounted): a response that arrives late is ignored."),
    [L("Quando o segundo toque chega, a primeira busca ainda não terminou. O que a ViewModel precisaria lembrar para o segundo "
       "toque esperar a mesma busca em vez de abrir outra? E quando ela deve esquecer isso?",
       "When the second tap arrives, the first fetch hasn't finished. What would the view model need to remember so the second tap "
       "waits for the same fetch instead of starting another? And when should it forget it?"),
     L("Liste os momentos em que o estado muda (começo, resultado) e pergunte em cada um: a tela ainda existe? Avisar "
       "depois do dispose é o mesmo erro do setState sem mounted. A mensagem do morador não pode carregar o texto da exceção.",
       "List the moments when the state changes (start, result) and ask at each one: does the screen still exist? Notifying "
       "after dispose is the same mistake as setState without mounted. The residents' message must not carry the exception text.")],
    preludio="import 'dart:async';\n\n" + CARGA + APOIO_VM,
))

# ---------------------------------------------------------------- 4. envio de pedidos
APOIO_ENVIO = """
// O que o app já tem: Pedido, ApiException, SemRede, ApiKora, Relogio, ResultadoEnvio e o apoio dos testes.
class Pedido {
  final String id;
  final int totalCentavos;
  const Pedido(this.id, this.totalCentavos);
}

/// Resposta HTTP com erro. 408, 429 e 5xx são passageiros; os outros 4xx não adiantam repetir.
class ApiException implements Exception {
  final int status;
  const ApiException(this.status);
}

/// O aparelho está sem internet: nem chegou ao servidor.
class SemRede implements Exception {
  const SemRede();
}

abstract interface class ApiKora {
  /// Devolve o protocolo do pedido. O servidor guarda a chave: a mesma chave duas vezes não cria dois pedidos.
  Future<String> enviarPedido(Pedido p, {required String chave});
}

abstract interface class Relogio {
  Future<void> esperar(Duration d);
}

sealed class ResultadoEnvio {}
class Enviado extends ResultadoEnvio {
  final String protocolo;
  Enviado(this.protocolo);
}
class NaFila extends ResultadoEnvio {}
class Recusado extends ResultadoEnvio {
  final int status;
  Recusado(this.status);
}

// ---------- apoio dos testes ----------
class ApiFalsa implements ApiKora {
  ApiFalsa(this.respostas);
  final List<Object> respostas; // cada chamada usa a próxima: um protocolo (String) ou uma exceção
  final chaves = <String>[];
  final ids = <String>[];
  int get chamadas => chaves.length;
  @override
  Future<String> enviarPedido(Pedido p, {required String chave}) async {
    final r = respostas[chamadas < respostas.length ? chamadas : respostas.length - 1];
    chaves.add(chave);
    ids.add(p.id);
    if (r is Exception) throw r;
    return r as String;
  }
}

class RelogioFalso implements Relogio {
  final esperas = <int>[];
  @override
  Future<void> esperar(Duration d) async => esperas.add(d.inSeconds);
}

String desc(ResultadoEnvio r) => switch (r) {
      Enviado(:final protocolo) => 'enviado $protocolo',
      NaFila() => 'na fila',
      Recusado(:final status) => 'recusado $status',
    };
"""

ENVIO_INI = """// lib/dados/envio_de_pedidos.dart
// Regras combinadas com a padaria (a internet da vila cai todo dia):
//  * a chave de idempotência é 'pedido-<id>' e é a MESMA em toda tentativa e em todo reenvio;
//  * falha passageira (408, 429, 5xx): até 3 tentativas no total, esperando 1 s e depois 2 s;
//    se as 3 falharem, o pedido vai para a fila;
//  * outro 4xx (ex.: 422, pedido inválido): não repete e não vai para a fila;
//  * SemRede: vai direto para a fila, sem esperar;
//  * o mesmo pedido nunca entra duas vezes na fila;
//  * reenviarFila manda na ordem, para no primeiro SemRede e devolve quantos foram enviados.

class EnvioDePedidos {
  EnvioDePedidos(this._api, this._relogio);
  final ApiKora _api;
  final Relogio _relogio;
  final fila = <Pedido>[];

  Future<ResultadoEnvio> enviar(Pedido p) async {
    for (var tentativa = 1; tentativa <= 3; tentativa++) {
      try {
        return Enviado(await _api.enviarPedido(p, chave: 'pedido-${p.id}-$tentativa'));
      } catch (e) {
        if (tentativa == 3) fila.add(p);
      }
    }
    return NaFila();
  }

  Future<int> reenviarFila() async {
    var enviados = 0;
    for (final p in fila) {
      if (await enviar(p) is Enviado) enviados++;
    }
    return enviados;
  }
}
"""

ENVIO_SOL = """// lib/dados/envio_de_pedidos.dart

class EnvioDePedidos {
  EnvioDePedidos(this._api, this._relogio);
  final ApiKora _api;
  final Relogio _relogio;
  final fila = <Pedido>[];

  static const maxTentativas = 3;

  bool _passageira(int status) => status == 408 || status == 429 || status >= 500;

  Future<ResultadoEnvio> enviar(Pedido p) async {
    final r = await _tentar(p);
    if (r is NaFila && !fila.any((q) => q.id == p.id)) fila.add(p);
    return r;
  }

  Future<ResultadoEnvio> _tentar(Pedido p) async {
    final chave = 'pedido-${p.id}';
    var espera = const Duration(seconds: 1);
    for (var tentativa = 1; ; tentativa++) {
      try {
        return Enviado(await _api.enviarPedido(p, chave: chave));
      } on SemRede {
        return NaFila();
      } on ApiException catch (e) {
        if (!_passageira(e.status)) return Recusado(e.status);
        if (tentativa == maxTentativas) return NaFila();
      }
      await _relogio.esperar(espera);
      espera *= 2;
    }
  }

  Future<int> reenviarFila() async {
    var enviados = 0;
    while (fila.isNotEmpty) {
      final p = fila.first;
      final r = await _tentar(p);
      if (r is NaFila) break; // a rede caiu de novo: o resto espera, na mesma ordem
      fila.removeAt(0);
      if (r is Enviado) enviados++;
    }
    return enviados;
  }
}
"""


def env(respostas, corpo):
    return f"await (() async {{ final api = ApiFalsa([{respostas}]); final relogio = RelogioFalso(); final envio = EnvioDePedidos(api, relogio); {corpo} }})()"


T4 = tarefa(L("Pedido que não duplica nem se perde", "An order that neither duplicates nor gets lost"), 14, dart(
    L("Quarta peça, a mais delicada: mandar o pedido à padaria pela rede da vila. A versão atual repete qualquer erro sem "
      "esperar, troca a chave a cada tentativa (a padaria recebeu o mesmo pedido três vezes) e trata 422 como se fosse rede. "
      "Reescreva EnvioDePedidos seguindo as regras do comentário. A ApiKora e o Relogio são falsos nos testes, então as "
      "esperas são instantâneas e ficam registradas.",
      "Fourth piece, the trickiest: sending the order to the bakery over the village network. The current version retries any "
      "error without waiting, changes the key on every attempt (the bakery got the same order three times) and treats 422 as "
      "if it were the network. Rewrite EnvioDePedidos following the rules in the comment. ApiKora and Relogio are fakes in the "
      "tests, so waits are instant and get recorded."),
    ENVIO_INI,
    [
        teste(L("deu certo de primeira: nenhuma espera", "worked first time: no waiting"),
              env("'P-881'", "final r = await envio.enviar(const Pedido('7', 4950)); return [desc(r), relogio.esperas];"),
              "[enviado P-881, []]"),
        teste(L("503, 503 e depois certo: 3 tentativas, mesma chave, espera 1 s e 2 s", "503, 503 then success: 3 attempts, same key, waits 1 s and 2 s"),
              env("const ApiException(503), const ApiException(503), 'P-882'", "final r = await envio.enviar(const Pedido('7', 4950)); return [desc(r), api.chaves.toSet().toList(), api.chamadas, relogio.esperas];"),
              "[enviado P-882, [pedido-7], 3, [1, 2]]"),
        teste(L("três falhas passageiras: vai para a fila depois de 3 tentativas", "three transient failures: goes to the queue after 3 attempts"),
              env("const ApiException(502)", "final r = await envio.enviar(const Pedido('7', 4950)); return [desc(r), api.chamadas, relogio.esperas, envio.fila.length];"),
              "[na fila, 3, [1, 2], 1]"),
        teste(L("429 (muitas requisições) também é passageiro", "429 (too many requests) is also transient"),
              env("const ApiException(429), 'P-883'", "final r = await envio.enviar(const Pedido('7', 4950)); return [desc(r), relogio.esperas];"),
              "[enviado P-883, [1]]"),
        teste(L("422 não repete e não entra na fila", "422 doesn't retry and doesn't join the queue"),
              env("const ApiException(422)", "final r = await envio.enviar(const Pedido('7', 4950)); return [desc(r), api.chamadas, envio.fila.length];"),
              "[recusado 422, 1, 0]"),
        teste(L("sem rede: direto para a fila, sem esperar", "no network: straight to the queue, no waiting"),
              env("const SemRede()", "final r = await envio.enviar(const Pedido('7', 4950)); return [desc(r), api.chamadas, relogio.esperas];"),
              "[na fila, 1, []]"),
        teste(L("o mesmo pedido não entra duas vezes na fila", "the same order doesn't join the queue twice"),
              env("const SemRede()", "await envio.enviar(const Pedido('7', 4950)); await envio.enviar(const Pedido('7', 4950)); return envio.fila.length;"),
              "1"),
        teste(L("rede voltou: reenvia na ordem, com as mesmas chaves", "network is back: resends in order, with the same keys"),
              env("const SemRede(), const SemRede(), 'P-1', 'P-2'", "await envio.enviar(const Pedido('1', 900)); await envio.enviar(const Pedido('2', 1500)); final n = await envio.reenviarFila(); return [n, envio.fila.length, api.chaves.sublist(2)];"),
              "[2, 0, [pedido-1, pedido-2]]"),
        teste(L("a rede cai de novo no meio: para e guarda o resto", "the network drops again midway: stops and keeps the rest"),
              env("const SemRede(), const SemRede(), 'P-1', const SemRede()", "await envio.enviar(const Pedido('1', 900)); await envio.enviar(const Pedido('2', 1500)); final n = await envio.reenviarFila(); return [n, envio.fila.map((p) => p.id).toList()];"),
              "[1, [2]]"),
        teste(L("reenviar com a fila vazia não chama a API", "resending with an empty queue doesn't call the API"),
              env("'P-1'", "final n = await envio.reenviarFila(); return [n, api.chamadas];"),
              "[0, 0]"),
    ],
    ENVIO_SOL,
    L("A chave de idempotência sai do id do pedido, não da tentativa: se a resposta se perder depois que a padaria gravou, a "
      "repetição chega com a mesma chave e o servidor devolve o pedido que já existe. Só vale repetir o que pode passar sozinho "
      "(408, 429, 5xx), com espera que dobra para não afogar um servidor que já está mal. 422 é o pedido que está errado: repetir "
      "só gasta bateria. Sem rede, nem adianta tentar de novo agora; a fila guarda o pedido e o reenvio respeita a ordem e para "
      "quando a rede some de novo, sem perder nem duplicar nada.",
      "The idempotency key comes from the order id, not the attempt: if the response gets lost after the bakery has saved it, the "
      "retry arrives with the same key and the server returns the order that already exists. Only retry what can clear up on its own "
      "(408, 429, 5xx), with a wait that doubles so you don't swamp a server that's already struggling. 422 means the order itself "
      "is wrong: retrying just drains the battery. With no network there's no point retrying right now; the queue keeps the order "
      "and the resend keeps the order of the queue and stops when the network disappears again, losing and duplicating nothing."),
    [L("Quais são os três destinos de uma falha (repetir, fila, recusar) e o que decide cada um? E a chave de idempotência: "
       "ela muda entre uma tentativa e outra do mesmo pedido?",
       "What are the three destinations of a failure (retry, queue, refuse) and what decides each one? And the idempotency key: "
       "does it change between attempts of the same order?"),
     L("Separe tentar de decidir: uma parte só tenta e diz o que aconteceu; outra decide se o pedido vai para a fila. "
       "Ao reenviar, pense no que acontece com a ordem e com a lista se você tirar itens dela enquanto percorre com for.",
       "Separate trying from deciding: one part only tries and says what happened; another decides whether the order joins the queue. "
       "When resending, think about what happens to the order and the list if you remove items while looping with for.")],
    preludio=APOIO_ENVIO,
    proibe=[regra_codigo(r"chave:\s*'pedido-\$\{p\.id\}-", "A chave não depende da tentativa.", "The key doesn't depend on the attempt.")],
))

# ---------------------------------------------------------------- 5. cadastro
CADASTRO_INI = """// lib/dominio/cadastro.dart
// O posto de saúde pede CPF e celular para marcar consulta. As regras:
//  * CPF: 11 dígitos (com ou sem máscara), não pode ter todos iguais, e os dois dígitos verificadores precisam bater;
//  * máscara do telefone, aplicada enquanto a pessoa digita: '(11', '(11) 9', '(11) 3456-7', '(11) 3456-7890',
//    '(11) 98765-4321'; ignora o que não é dígito e corta depois do 11º dígito;
//  * telefone válido: DDD sem zero (11 a 99) e
//      - 11 dígitos: celular, o número começa com 9;
//      - 10 dígitos: fixo, o número começa com 2, 3, 4 ou 5.

String soDigitos(String s) => s.replaceAll(RegExp(r'[^0-9]'), '');

bool cpfValido(String cpf) => soDigitos(cpf).length == 11;

String mascaraTelefone(String entrada) {
  final d = soDigitos(entrada);
  if (d.length < 3) return d;
  return '(${d.substring(0, 2)}) ${d.substring(2)}';
}

bool telefoneValido(String telefone) {
  final d = soDigitos(telefone);
  return d.length == 10 || d.length == 11;
}
"""

CADASTRO_SOL = """// lib/dominio/cadastro.dart

String soDigitos(String s) => s.replaceAll(RegExp(r'[^0-9]'), '');

bool cpfValido(String cpf) {
  final texto = soDigitos(cpf);
  if (texto.length != 11 || cpf.contains(RegExp(r'[^0-9.\\- ]'))) return false;
  final d = [for (final c in texto.split('')) int.parse(c)];
  if (d.toSet().length == 1) return false;
  int verificador(int n) {
    var soma = 0;
    for (var i = 0; i < n; i++) {
      soma += d[i] * (n + 1 - i);
    }
    final resto = soma * 10 % 11;
    return resto == 10 ? 0 : resto;
  }
  return verificador(9) == d[9] && verificador(10) == d[10];
}

String mascaraTelefone(String entrada) {
  var d = soDigitos(entrada);
  if (d.length > 11) d = d.substring(0, 11);
  if (d.isEmpty) return '';
  if (d.length <= 2) return '($d';
  final ddd = d.substring(0, 2);
  final numero = d.substring(2);
  if (numero.length <= 4) return '($ddd) $numero';
  final corte = numero.length == 9 ? 5 : 4;
  return '($ddd) ${numero.substring(0, corte)}-${numero.substring(corte)}';
}

bool telefoneValido(String telefone) {
  final d = soDigitos(telefone);
  if (d.length != 10 && d.length != 11) return false;
  if (d[0] == '0' || d[1] == '0') return false;
  final primeiro = d[2];
  return d.length == 11 ? primeiro == '9' : '2345'.contains(primeiro);
}
"""

T5 = tarefa(L("Cadastro do posto de saúde", "Health centre sign-up"), 10, dart(
    L("Quinta peça: o cadastro para marcar consulta no posto. Hoje qualquer número de 11 dígitos passa como CPF e o "
      "telefone aparece sem hífen. Escreva cpfValido com os dois dígitos verificadores, a máscara do telefone que funciona "
      "enquanto a pessoa digita e telefoneValido com as regras de celular e fixo do comentário.",
      "Fifth piece: the sign-up for booking at the health centre. Right now any 11-digit number passes as a CPF and the "
      "phone shows with no hyphen. Write cpfValido with both check digits, the phone mask that works while the person is "
      "typing, and telefoneValido with the mobile and landline rules in the comment."),
    CADASTRO_INI,
    [
        teste(L("CPF válido com máscara", "valid CPF with mask"), "cpfValido('529.982.247-25')", "true"),
        teste(L("CPF válido sem máscara", "valid CPF without mask"), "cpfValido('52998224725')", "true"),
        teste(L("primeiro dígito verificador errado", "wrong first check digit"), "cpfValido('529.982.247-35')", "false"),
        teste(L("só o segundo dígito verificador errado", "only the second check digit wrong"), "cpfValido('529.982.247-26')", "false"),
        teste(L("todos os dígitos iguais passam na conta, mas não valem", "all-equal digits pass the maths but aren't valid"), "cpfValido('111.111.111-11')", "false"),
        teste(L("letras no meio não viram CPF", "letters in the middle don't make a CPF"), "cpfValido('529a982b247c25')", "false"),
        teste(L("máscara de celular completo", "mask for a full mobile"), "mascaraTelefone('11987654321')", "(11) 98765-4321"),
        teste(L("máscara de fixo completo", "mask for a full landline"), "mascaraTelefone('1134567890')", "(11) 3456-7890"),
        teste(L("máscara enquanto digita", "mask while typing"),
              "[mascaraTelefone(''), mascaraTelefone('1'), mascaraTelefone('119'), mascaraTelefone('1134567')]", "[, (1, (11) 9, (11) 3456-7]"),
        teste(L("colar com dígito a mais corta no 11º", "pasting an extra digit cuts at the 11th"), "mascaraTelefone('(11) 98765-43210')", "(11) 98765-4321"),
        teste(L("celular e fixo válidos", "valid mobile and landline"), "[telefoneValido('(11) 98765-4321'), telefoneValido('(21) 3456-7890')]", "[true, true]"),
        teste(L("11 dígitos sem o 9 não é celular", "11 digits without the 9 isn't a mobile"), "telefoneValido('(11) 88765-4321')", "false"),
        teste(L("10 dígitos começando com 9 é celular sem o 9 extra", "10 digits starting with 9 is a mobile missing the extra 9"), "telefoneValido('(11) 9876-5432')", "false"),
        teste(L("DDD com zero não existe", "an area code with a zero doesn't exist"), "[telefoneValido('(01) 3456-7890'), telefoneValido('(10) 3456-7890')]", "[false, false]"),
    ],
    CADASTRO_SOL,
    L("O dígito verificador do CPF é uma soma ponderada (pesos de 10 a 2 para o primeiro, de 11 a 2 para o segundo) com resto "
      "da divisão por 11; resto 10 vira 0. Sequências como 111.111.111-11 fecham a conta e por isso são barradas à parte. A "
      "máscara trabalha só com os dígitos e é refeita a cada tecla, então funciona igual ao digitar, apagar ou colar. Validar "
      "aqui não substitui a validação no servidor: protege a pessoa de um erro de digitação antes de ela esperar a resposta.",
      "The CPF check digit is a weighted sum (weights 10 to 2 for the first, 11 to 2 for the second) taking the remainder "
      "of division by 11; a remainder of 10 becomes 0. Sequences like 111.111.111-11 balance the sum and so are blocked separately. "
      "The mask works only on the digits and is rebuilt on every key, so it behaves the same when typing, deleting or pasting. "
      "Validating here doesn't replace server validation: it saves the person from a typo before they wait for the response."),
    [L("Para o verificador: soma de d[i] * (n + 1 - i) para i de 0 até n - 1, com n = 9 e depois n = 10; o dígito é soma * 10 % 11, e 10 vira 0.",
       "For the check digit: sum d[i] * (n + 1 - i) for i from 0 to n - 1, with n = 9 and then n = 10; the digit is sum * 10 % 11, and 10 becomes 0."),
     L("A máscara não lembra do texto anterior: ela olha só para os dígitos de agora. Escreva à mão o resultado para 1, 2, 3, "
       "6, 10 e 11 dígitos e veja onde entram o parêntese, o espaço e o hífen.",
       "The mask doesn't remember the previous text: it only looks at the current digits. Write down by hand the result for 1, 2, 3, "
       "6, 10 and 11 digits and see where the bracket, the space and the hyphen go.")],
))

# ---------------------------------------------------------------- 6. tela inicial
TELA_INI = r"""// lib/telas/inicio.dart
import 'package:material_ui/material_ui.dart';

final saidas = [for (var i = 0; i < 180; i++) '${5 + i ~/ 12}:${(i % 12 * 5).toString().padLeft(2, '0')}'];
const padaria = ['Pão francês (6) · R\$ 7,50', 'Bolo de fubá · R\$ 12,90', 'Pão de queijo (10) · R\$ 11,00'];
const farmacia = ['Dipirona 500 mg · R\$ 15,45', 'Soro fisiológico · R\$ 6,90'];

class InicioKora extends StatefulWidget {
  const InicioKora({super.key});

  @override
  State<InicioKora> createState() => _InicioKoraState();
}

class _InicioKoraState extends State<InicioKora> {
  String servico = 'Padaria';

  List<String> get itens {
    if (servico == 'Farmácia') return farmacia;
    if (servico == 'Ônibus 110') return [for (final s in saidas) 'Linha 110, saída às $s'];
    return padaria;
  }

  void escolher(String s) {
    servico = s;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Serviços de Kora'),
        actions: [IconButton(icon: const Icon(Icons.refresh), onPressed: () {})],
      ),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.all(16),
            child: Row(children: [
              const CircleAvatar(radius: 24, child: Icon(Icons.person)),
              const SizedBox(width: 12),
              const Text('Bom dia, Dona Lurdes! O pão de fermentação natural sai do forno às 7h'),
            ]),
          ),
          Row(children: [
            for (final s in ['Padaria', 'Farmácia', 'Ônibus 110'])
              FilledButton(onPressed: () => escolher(s), child: Text(s)),
          ]),
          Text('Agora: $servico'),
          ListView(children: [
            for (final t in itens) ListTile(title: Text(t)),
          ]),
        ],
      ),
    );
  }
}
"""

TELA_SOL = r"""// lib/telas/inicio.dart
import 'package:material_ui/material_ui.dart';

final saidas = [for (var i = 0; i < 180; i++) '${5 + i ~/ 12}:${(i % 12 * 5).toString().padLeft(2, '0')}'];
const padaria = ['Pão francês (6) · R\$ 7,50', 'Bolo de fubá · R\$ 12,90', 'Pão de queijo (10) · R\$ 11,00'];
const farmacia = ['Dipirona 500 mg · R\$ 15,45', 'Soro fisiológico · R\$ 6,90'];

class InicioKora extends StatefulWidget {
  const InicioKora({super.key});

  @override
  State<InicioKora> createState() => _InicioKoraState();
}

class _InicioKoraState extends State<InicioKora> {
  String servico = 'Padaria';

  List<String> get itens {
    if (servico == 'Farmácia') return farmacia;
    if (servico == 'Ônibus 110') return [for (final s in saidas) 'Linha 110, saída às $s'];
    return padaria;
  }

  void escolher(String s) {
    setState(() => servico = s);
  }

  @override
  Widget build(BuildContext context) {
    final lista = itens;
    return Scaffold(
      appBar: AppBar(
        title: const Text('Serviços de Kora', maxLines: 1, overflow: TextOverflow.ellipsis),
        actions: [
          IconButton(icon: const Icon(Icons.refresh), tooltip: 'Atualizar', onPressed: () {}),
        ],
      ),
      body: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 16, 16, 8),
            child: Row(children: [
              const ExcludeSemantics(child: CircleAvatar(radius: 24, child: Icon(Icons.person))),
              const SizedBox(width: 12),
              const Expanded(
                child: Text(
                  'Bom dia, Dona Lurdes! O pão de fermentação natural sai do forno às 7h',
                  maxLines: 3,
                  overflow: TextOverflow.ellipsis,
                ),
              ),
            ]),
          ),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16),
            child: Wrap(spacing: 8, runSpacing: 8, children: [
              for (final s in ['Padaria', 'Farmácia', 'Ônibus 110'])
                FilledButton(onPressed: () => escolher(s), child: Text(s)),
            ]),
          ),
          Padding(padding: const EdgeInsets.all(16), child: Text('Agora: $servico')),
          Expanded(
            child: ListView.builder(
              itemCount: lista.length,
              itemBuilder: (context, i) => ListTile(title: Text(lista[i], maxLines: 2, overflow: TextOverflow.ellipsis)),
            ),
          ),
        ],
      ),
    );
  }
}
"""

T6 = tarefa(L("Tela inicial que cabe em qualquer celular", "A home screen that fits any phone"), 10, tela(
    L("Sexta peça: a tela inicial. Os botões trocam o serviço mostrado na lista, mas no teste da Dona Lurdes tocar em "
      "\"Ônibus 110\" não muda nada. No celular de 320 px dela, com letra em 200%, a saudação e os três botões estouram, a lista "
      "das 180 saídas monta tudo de uma vez (e nem rola, porque está numa Column sem limite) e o botão de atualizar não diz "
      "nada ao leitor de tela. Arrume a tela sem tirar nenhum serviço nem a saudação. O jogo toca em \"Ônibus 110\" antes de conferir.",
      "Sixth piece: the home screen. The buttons switch the service shown in the list, but in Dona Lurdes's test tapping "
      "\"Ônibus 110\" changes nothing. On her 320 px phone, with text at 200%, the greeting and the three buttons overflow, the "
      "list of 180 departures builds everything at once (and doesn't even scroll, because it sits in an unbounded Column) and the "
      "refresh button says nothing to the screen reader. Fix the screen without removing any service or the greeting. The game "
      "taps \"Ônibus 110\" before checking."),
    TELA_INI, "InicioKora",
    [
        {"tipo": "textos", "textos": ["Agora: Ônibus 110", "Linha 110, saída às 5:00"],
         "rotulo": L("Depois do toque em Ônibus 110, a lista mostra as saídas.", "After tapping Ônibus 110, the list shows the departures.")},
        {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 1},
        {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2},
        {"tipo": "rola"},
        {"tipo": "existe", "filtro": {"w": "ListView", "builder": True},
         "rotulo": L("A lista usa ListView.builder.", "The list uses ListView.builder.")},
        {"tipo": "construidos_max", "max": 20},
        {"tipo": "rotulos"},
        {"tipo": "textos", "textos": ["Bom dia, Dona Lurdes", "Padaria", "Farmácia", "Ônibus 110"]},
    ],
    TELA_SOL,
    L("Mudar o campo do State não redesenha nada: o Flutter só reconstrói quem chamou setState, por isso o toque parecia "
      "não funcionar. Na Row, o texto pede a largura inteira da frase; dentro de Expanded ele recebe só o que sobra e quebra "
      "linha. Três botões lado a lado não cabem em 320 px com letra grande, e Wrap os leva para a linha de baixo em vez de "
      "estourar. ListView dentro de Column precisa de Expanded para ganhar altura, e ListView.builder só constrói as saídas "
      "que aparecem. O tooltip vira o rótulo do botão de ícone, e o avatar decorativo sai da árvore de acessibilidade.",
      "Changing the State field redraws nothing: Flutter only rebuilds whoever called setState, which is why the tap seemed "
      "not to work. In a Row, the text asks for the full width of the sentence; inside Expanded it gets only what's left and "
      "wraps. Three buttons side by side don't fit in 320 px with large text, and Wrap moves them to the next line instead of "
      "overflowing. A ListView inside a Column needs Expanded to get a height, and ListView.builder builds only the departures "
      "on screen. The tooltip becomes the icon button's label, and the decorative avatar leaves the accessibility tree."),
    [L("Comece pelo toque: o que avisa o Flutter de que o State mudou e a tela precisa ser desenhada de novo?",
       "Start with the tap: what tells Flutter that the State changed and the screen must be drawn again?"),
     L("Depois, pense em quanto espaço cada filho recebe: numa Row, um texto sem limite pede a frase inteira; numa Column, "
       "uma lista sem limite pede altura infinita. Quem divide o espaço que sobra? E quem deixa os botões descerem de linha?",
       "Then think about how much space each child gets: in a Row, an unbounded text asks for the whole sentence; in a Column, "
       "an unbounded list asks for infinite height. Who splits the leftover space? And who lets the buttons drop to the next line?")],
    toques=["Ônibus 110"],
    exige=[regra_codigo(r"setState\s*\(", "A troca de serviço passa por setState.", "Switching the service goes through setState.")],
))

# ---------------------------------------------------------------- 7. testes escritos pela pessoa
TESTES_APOIO = r"""

// Versões do contador que o jogo usa para conferir os seus testes: duas certas e cinco com defeito.
String reais(int c) => 'R\$ ${c ~/ 100},${(c % 100).toString().padLeft(2, '0')}';

String rotulo(int n, int preco) {
  if (n == 0) return 'Carrinho vazio';
  final nome = n == 1 ? 'pão' : 'pães';
  return '$n $nome · ${reais(n * preco)}';
}

/// A versão certa.
class ContadorPao extends StatefulWidget {
  const ContadorPao({super.key});
  @override
  State<ContadorPao> createState() => _ContadorPaoState();
}

class _ContadorPaoState extends State<ContadorPao> {
  int n = 0;
  @override
  Widget build(BuildContext context) => Column(children: [
        Text(rotulo(n, 750)),
        IconButton(icon: const Icon(Icons.add), tooltip: 'Adicionar pão', onPressed: () => setState(() {
              if (n < 20) n++;
            })),
        IconButton(icon: const Icon(Icons.remove), tooltip: 'Tirar pão', onPressed: n > 0 ? () => setState(() => n--) : null),
      ]);
}

/// Outra versão certa, escrita de outro jeito (guarda os preços, conta pelo tamanho da lista).
class ContadorPaoLista extends StatefulWidget {
  const ContadorPaoLista({super.key});
  @override
  State<ContadorPaoLista> createState() => _ContadorPaoListaState();
}

class _ContadorPaoListaState extends State<ContadorPaoLista> {
  final precos = <int>[];
  String get texto {
    if (precos.isEmpty) return 'Carrinho vazio';
    final total = precos.fold(0, (s, p) => s + p);
    return '${precos.length} ${precos.length == 1 ? 'pão' : 'pães'} · ${reais(total)}';
  }

  @override
  Widget build(BuildContext context) => Row(children: [
        IconButton(icon: const Icon(Icons.remove), tooltip: 'Tirar pão', onPressed: precos.isEmpty ? null : () => setState(() => precos.removeLast())),
        Expanded(child: Text(texto)),
        IconButton(icon: const Icon(Icons.add), tooltip: 'Adicionar pão', onPressed: () {
          if (precos.length < 20) setState(() => precos.add(750));
        }),
      ]);
}

/// Defeito: soma sem setState (a tela não muda).
class ContadorSemSetState extends StatefulWidget {
  const ContadorSemSetState({super.key});
  @override
  State<ContadorSemSetState> createState() => _ContadorSemSetStateState();
}

class _ContadorSemSetStateState extends State<ContadorSemSetState> {
  int n = 0;
  @override
  Widget build(BuildContext context) => Column(children: [
        Text(rotulo(n, 750)),
        IconButton(icon: const Icon(Icons.add), tooltip: 'Adicionar pão', onPressed: () {
          if (n < 20) n++;
        }),
        IconButton(icon: const Icon(Icons.remove), tooltip: 'Tirar pão', onPressed: n > 0 ? () => setState(() => n--) : null),
      ]);
}

/// Defeito: preço em reais tratado como centavos (75 em vez de 750).
class ContadorPrecoErrado extends StatefulWidget {
  const ContadorPrecoErrado({super.key});
  @override
  State<ContadorPrecoErrado> createState() => _ContadorPrecoErradoState();
}

class _ContadorPrecoErradoState extends State<ContadorPrecoErrado> {
  int n = 0;
  @override
  Widget build(BuildContext context) => Column(children: [
        Text(rotulo(n, 75)),
        IconButton(icon: const Icon(Icons.add), tooltip: 'Adicionar pão', onPressed: () => setState(() {
              if (n < 20) n++;
            })),
        IconButton(icon: const Icon(Icons.remove), tooltip: 'Tirar pão', onPressed: n > 0 ? () => setState(() => n--) : null),
      ]);
}

/// Defeito: sempre no plural ("1 pães").
class ContadorPlural extends StatefulWidget {
  const ContadorPlural({super.key});
  @override
  State<ContadorPlural> createState() => _ContadorPluralState();
}

class _ContadorPluralState extends State<ContadorPlural> {
  int n = 0;
  @override
  Widget build(BuildContext context) => Column(children: [
        Text(n == 0 ? 'Carrinho vazio' : '$n pães · ${reais(n * 750)}'),
        IconButton(icon: const Icon(Icons.add), tooltip: 'Adicionar pão', onPressed: () => setState(() {
              if (n < 20) n++;
            })),
        IconButton(icon: const Icon(Icons.remove), tooltip: 'Tirar pão', onPressed: n > 0 ? () => setState(() => n--) : null),
      ]);
}

/// Defeito: passa do limite de 20.
class ContadorSemLimite extends StatefulWidget {
  const ContadorSemLimite({super.key});
  @override
  State<ContadorSemLimite> createState() => _ContadorSemLimiteState();
}

class _ContadorSemLimiteState extends State<ContadorSemLimite> {
  int n = 0;
  @override
  Widget build(BuildContext context) => Column(children: [
        Text(rotulo(n, 750)),
        IconButton(icon: const Icon(Icons.add), tooltip: 'Adicionar pão', onPressed: () => setState(() => n++)),
        IconButton(icon: const Icon(Icons.remove), tooltip: 'Tirar pão', onPressed: n > 0 ? () => setState(() => n--) : null),
      ]);
}

/// Defeito: depois de tirar tudo, mostra "0 pães · R$ 0,00" em vez de "Carrinho vazio".
class ContadorNaoEsvazia extends StatefulWidget {
  const ContadorNaoEsvazia({super.key});
  @override
  State<ContadorNaoEsvazia> createState() => _ContadorNaoEsvaziaState();
}

class _ContadorNaoEsvaziaState extends State<ContadorNaoEsvazia> {
  int n = 0;
  bool mexeu = false;
  @override
  Widget build(BuildContext context) => Column(children: [
        Text(n == 0 && !mexeu ? 'Carrinho vazio' : '$n ${n == 1 ? 'pão' : 'pães'} · ${reais(n * 750)}'),
        IconButton(icon: const Icon(Icons.add), tooltip: 'Adicionar pão', onPressed: () => setState(() {
              mexeu = true;
              if (n < 20) n++;
            })),
        IconButton(icon: const Icon(Icons.remove), tooltip: 'Tirar pão', onPressed: n > 0 ? () => setState(() => n--) : null),
      ]);
}
"""

TESTES_INI = r"""// test/contador_pao_test.dart
// O contador da padaria: começa em "Carrinho vazio"; "Adicionar pão" soma (até 20); "Tirar pão" tira um.
// O texto é "1 pão · R$ 7,50", "2 pães · R$ 15,00"... e volta a "Carrinho vazio" no zero.
// Escreva testes de widget que passem nas versões certas e falhem nas que têm defeito.
// Use criar() para montar o widget: o jogo chama meusTestes com cada versão.
import 'package:flutter_test/flutter_test.dart';

void meusTestes(Widget Function() criar) {
  testWidgets('começa vazio', (tester) async {
    await tester.pumpWidget(criar());
    expect(find.text('Carrinho vazio'), findsOneWidget);
  });
}
"""

TESTES_SOL = r"""// test/contador_pao_test.dart
import 'package:flutter_test/flutter_test.dart';

void meusTestes(Widget Function() criar) {
  testWidgets('começa vazio', (tester) async {
    await tester.pumpWidget(criar());
    expect(find.text('Carrinho vazio'), findsOneWidget);
  });

  testWidgets('um pão: singular e preço em centavos', (tester) async {
    await tester.pumpWidget(criar());
    await tester.tap(find.byTooltip('Adicionar pão'));
    await tester.pump();
    expect(find.text('1 pão · R\$ 7,50'), findsOneWidget);
  });

  testWidgets('dois pães: plural', (tester) async {
    await tester.pumpWidget(criar());
    await tester.tap(find.byTooltip('Adicionar pão'));
    await tester.pump();
    await tester.tap(find.byTooltip('Adicionar pão'));
    await tester.pump();
    expect(find.text('2 pães · R\$ 15,00'), findsOneWidget);
  });

  testWidgets('não passa de 20', (tester) async {
    await tester.pumpWidget(criar());
    for (var i = 0; i < 21; i++) {
      await tester.tap(find.byTooltip('Adicionar pão'));
      await tester.pump();
    }
    expect(find.text('20 pães · R\$ 150,00'), findsOneWidget);
  });

  testWidgets('tirar tudo volta ao vazio', (tester) async {
    await tester.pumpWidget(criar());
    await tester.tap(find.byTooltip('Adicionar pão'));
    await tester.pump();
    await tester.tap(find.byTooltip('Tirar pão'));
    await tester.pump();
    expect(find.text('Carrinho vazio'), findsOneWidget);
  });
}
"""


def rodar_com(classe):
    return f"await rodarTestesDeWidget(() => meusTestes(() => const {classe}()))"


def pega(classe):
    return f"(await rodarTestesDeWidget(() => meusTestes(() => const {classe}()))).startsWith('falhou')"


T7 = tarefa(L("Testes de widget que pegam defeitos", "Widget tests that catch defects"), 4, dart(
    L("Última peça: os testes de widget que vão proteger o contador da padaria quando outra pessoa mexer nele. O único teste "
      "de hoje só confere o começo e passa até nas versões quebradas. Escreva testWidgets que toquem nos botões, como a "
      "Dona Lurdes faria, e confiram o texto da tela: precisam passar nas duas versões certas e falhar nas que não redesenham, "
      "erram o preço, erram o plural, passam de 20 ou não voltam ao vazio.",
      "Last piece: the widget tests that will protect the bakery counter when someone else touches it. Today's only test checks "
      "just the start and passes even the broken versions. Write testWidgets that tap the buttons, as Dona Lurdes would, and "
      "check the text on screen: they must pass on both correct versions and fail on the ones that don't redraw, get the price "
      "wrong, get the plural wrong, go past 20 or don't go back to empty."),
    TESTES_INI,
    [
        teste(L("passam na versão certa", "pass on the correct version"), rodar_com("ContadorPao"), "ok"),
        teste(L("passam na outra versão certa, escrita de outro jeito", "pass on the other correct version, written differently"), rodar_com("ContadorPaoLista"), "ok"),
        teste(L("pegam a versão que soma sem setState", "catch the version that adds without setState"), pega("ContadorSemSetState"), "true"),
        teste(L("pegam o preço de 75 centavos em vez de 750", "catch the price of 75 cents instead of 750"), pega("ContadorPrecoErrado"), "true"),
        teste(L("pegam o \"1 pães\"", "catch \"1 pães\""), pega("ContadorPlural"), "true"),
        teste(L("pegam o contador que passa de 20", "catch the counter that goes past 20"), pega("ContadorSemLimite"), "true"),
        teste(L("pegam o \"0 pães\" no lugar de \"Carrinho vazio\"", "catch \"0 pães\" instead of \"Carrinho vazio\""), pega("ContadorNaoEsvazia"), "true"),
    ],
    TESTES_SOL,
    L("Um teste de widget faz o que a pessoa faria: monta (pumpWidget), toca (tap), pede o próximo quadro (pump) e olha a tela "
      "(find + expect). Sem o pump depois do toque, nem a versão certa mostraria o número novo; com ele, a versão sem setState "
      "continua parada e o teste pega. Cada defeito precisa de um caso em que a versão errada e a certa mostram textos diferentes: "
      "1 e 2 pães (preço e plural), 21 toques (limite) e pôr e tirar (vazio). Olhar o texto, e não o tipo do widget, é o que faz "
      "a outra versão certa passar.",
      "A widget test does what a person would: build (pumpWidget), tap (tap), ask for the next frame (pump) and look at the screen "
      "(find + expect). Without pump after the tap, not even the correct version would show the new number; with it, the version "
      "without setState stays frozen and the test catches it. Each defect needs a case where the wrong and the right version show "
      "different texts: 1 and 2 loaves (price and plural), 21 taps (limit) and add then remove (empty). Looking at the text, not the "
      "widget type, is what lets the other correct version pass."),
    [L("Para cada defeito da lista, pense numa sequência de toques em que a versão errada mostraria um texto diferente da certa.",
       "For each defect on the list, think of a sequence of taps where the wrong version would show a different text from the right one."),
     L("Lembre do ciclo de um quadro: o toque só muda o estado; a tela nova só existe depois que o teste pede outro quadro. "
       "E confira o texto exato, com o preço formatado, não só se \"tem algum número\".",
       "Remember the frame cycle: the tap only changes the state; the new screen only exists after the test asks for another frame. "
       "And check the exact text, with the formatted price, not just whether \"there is some number\".")],
    widgets=True,
    exige=[regra_codigo(r"tester\.tap\(", "Os testes tocam nos botões (tester.tap).", "The tests tap the buttons (tester.tap)."),
           regra_codigo(r"tester\.pump\(", "Pedem o próximo quadro depois do toque (tester.pump).", "They ask for the next frame after the tap (tester.pump).")],
    preludio=TESTES_APOIO,
    proibe=[regra_codigo(r"\bis!?\s", "Sem testar o tipo (is / is!): os testes olham a tela.", "No type tests (is / is!): the tests look at the screen."),
            regra_codigo(r"case\s+\w+\(", "Sem padrão de tipo (case Classe()): os testes olham a tela.", "No type pattern (case Class()): the tests look at the screen."),
            regra_codigo(r"runtimeType|toString|identical", "Sem runtimeType, toString ou identical: os testes olham a tela.", "No runtimeType, toString or identical: the tests look at the screen."),
            regra_codigo(r"\bContador\w+", "Sem citar as versões pelo nome (ContadorPao...): use criar().", "Don't name the versions (ContadorPao...): use criar().")],
))

# ---------------------------------------------------------------- decisões
PROJETO = {
  "id": "projeto-final", "minimo": 70, "minimoCodigo": 60,
  "titulo": L("O app de serviços da vila", "The village services app"),
  "cenario": L("A prefeitura de Kora contratou a oficina da Koala para um app só com os serviços do dia a dia: encomendar na padaria, "
               "marcar consulta no posto e ver os horários do ônibus 110. A internet da vila cai todo dia, a maioria tem celular "
               "Android simples, e muita gente usa letra grande ou leitor de tela. Você monta o app peça por peça, do modelo de "
               "dados à tela inicial, e no fim defende diante da prefeitura os limites do que entregou.",
               "Kora's town hall hired Koala's workshop for an app with just the everyday services: ordering from the bakery, "
               "booking at the health centre and checking bus 110's times. The village internet drops every day, most people have "
               "basic Android phones, and many use large text or a screen reader. You build the app piece by piece, from the data "
               "model to the home screen, and at the end you defend the limits of what you delivered before the town hall."),
  "como": L("São sete tarefas de código (70 pontos), na ordem em que o app é montado: cada uma vale os seus pontos quando todos "
            "os testes passam. Depois, três decisões sem dicas (30 pontos), cada uma com o comentário da escolha. Aprovação a "
            "partir de 70; dá para refazer, e vale a melhor nota.",
            "There are seven coding tasks (70 points), in the order the app is built: each one earns its points when all its "
            "tests pass. Then three decisions with no hints (30 points), each with feedback on your choice. Pass from 70; you "
            "can redo it, and your best score counts."),
  "bancada": L("Leve para o seu computador: a pasta bancada/kora_servicos, na raiz do repositório do Koala.app, é este mesmo app em "
               "Flutter de verdade, com pacotes reais: http (testado com MockClient), go_router com abas e o link /pedidos/:id, "
               "shared_preferences com migração de versão, textos em português e inglês com gen-l10n, flavors com "
               "--dart-define-from-file e um CI que gera o AAB assinado só na tag. Instale o Flutter, rode flutter pub get, "
               "flutter run, flutter analyze e flutter test. O arquivo bancada/TRILHA.md leva você passo a passo, na ordem dos "
               "mundos: em cada passo você troca uma peça pela sua versão (modelos, carrinho, ViewModel, envio, cadastro, tela "
               "inicial, testes de widget) e o teste daquele passo prova que funcionou. O jogo não enxerga o seu computador: a "
               "lista abaixo é para você marcar.",
               "Take it to your computer: the bancada/kora_servicos folder, at the root of the Koala.app repository, is this same app "
               "in real Flutter, with real packages: http (tested with MockClient), go_router with tabs and the /pedidos/:id link, "
               "shared_preferences with a versioned migration, Portuguese and English texts with gen-l10n, flavors with "
               "--dart-define-from-file and a CI that builds the signed AAB only on a tag. Install Flutter, then run flutter pub get, "
               "flutter run, flutter analyze and flutter test. The bancada/TRILHA.md file walks you through it, in the order of the "
               "worlds: at each step you swap one piece for your version (models, cart, view model, sending, sign-up, home screen, "
               "widget tests) and that step's test proves it works. The game can't see your computer: the list below is for you to tick."),
  "bancada_passos": [
    {"mundo": 1, "texto": L("Rodar no celular com flutter run e com --dart-define-from-file=config/dev.json (test/config_test.dart).",
                            "Run on the phone with flutter run and with --dart-define-from-file=config/dev.json (test/config_test.dart).")},
    {"mundo": 2, "texto": L("Trocar a tela inicial pela sua e passar em 320 px com letra a 200% (test/telas_test.dart).",
                            "Swap the home screen for yours and pass at 320 px with 200% text (test/telas_test.dart).")},
    {"mundo": 3, "texto": L("Trocar modelos e carrinho pelos seus (test/modelos_test.dart e test/carrinho_test.dart).",
                            "Swap models and cart for yours (test/modelos_test.dart and test/carrinho_test.dart).")},
    {"mundo": 5, "texto": L("Trocar a ViewModel pela sua e rodar os seus testWidgets no flutter_test de verdade.",
                            "Swap the view model for yours and run your testWidgets in the real flutter_test.")},
    {"mundo": 6, "texto": L("Abrir /pedidos/P-101 pelo link e configurar o App Link e o Universal Link (test/rotas_test.dart).",
                            "Open /pedidos/P-101 from the link and set up the App Link and Universal Link (test/rotas_test.dart).")},
    {"mundo": 8, "texto": L("Criar a versão 3 das preferências com migração e teste (test/preferencias_test.dart).",
                            "Create version 3 of the preferences with a migration and a test (test/preferencias_test.dart).")},
    {"mundo": 9, "texto": L("Ligar o envio na ApiKoraHttp com a chave no cabeçalho (test/api_kora_http_test.dart).",
                            "Wire sending to ApiKoraHttp with the key in the header (test/api_kora_http_test.dart).")},
    {"mundo": 12, "texto": L("Criar a tag v1.0.0, receber o AAB assinado do CI e enviar ao teste interno do Play.",
                             "Create the v1.0.0 tag, get the signed AAB from CI and upload it to Play's internal testing.")},
  ],
  "tarefas": [T1, T2, T3, T4, T5, T6, T7],
  "decisoes": [
    {"tema": L("O que fica fora da primeira versão", "What stays out of the first version"),
     "enunciado": L("Faltam 3 semanas para o lançamento combinado e cabe só mais uma frente. O que entra?",
                    "There are 3 weeks left before the agreed launch and only one more strand fits. What goes in?"),
     "contexto": [tabela([L("Pedido", "Request"), L("Quem pediu", "Who asked"), L("Esforço", "Effort")],
       [[L("Pagar com Pix dentro do app", "Paying by Pix inside the app"), L("Padaria", "Bakery"), L("3 semanas", "3 weeks")],
        [L("Fila offline e reenvio dos pedidos", "Offline queue and order resend"), L("Equipe", "Team"), L("2 semanas", "2 weeks")],
        [L("Aviso de ônibus atrasado", "Late bus alert"), L("Moradores", "Residents"), L("3 semanas", "3 weeks")]],
       L("Na primeira semana de testes, 1 em cada 4 pedidos falhou por rede.", "In the first test week, 1 in 4 orders failed because of the network."))],
     "opcoes": [
      op(L("Pix no app agora, porque pedido sem pagamento antecipado vira encomenda abandonada; a fila offline fica para a segunda versão",
           "Pix in the app now, because orders without upfront payment get abandoned; the offline queue waits for the second version"), 4,
         L("O risco de abandono é real, mas sem a fila 1 em cada 4 pedidos nem chega, pago ou não. Pagar na retirada resolve o abandono por enquanto.",
           "The abandonment risk is real, but without the queue 1 in 4 orders never arrives, paid or not. Paying on collection deals with abandonment for now.")),
      op(L("Fila offline e reenvio agora, porque 1 pedido em 4 se perde; Pix na retirada por enquanto e no app na segunda versão",
           "Offline queue and resend now, because 1 order in 4 gets lost; Pix on collection for now and in the app in the second version"), 10,
         L("Ótimo: ataca a falha que os testes mediram, cabe no prazo, e o pagamento segue funcionando por fora até a próxima versão.",
           "Great: it tackles the failure the tests measured, fits the deadline, and payment keeps working outside the app until the next version.")),
      op(L("Aviso de ônibus atrasado agora, porque é o pedido dos moradores; a fila offline entra num ajuste rápido depois do lançamento",
           "Late bus alert now, because it's what residents asked for; the offline queue goes in as a quick fix after launch"), 3,
         L("Não cabe nas 3 semanas e depende de saber onde o ônibus está, dado que a vila nem tem. E a fila não é ajuste rápido: mexe no envio inteiro.",
           "It doesn't fit in 3 weeks and depends on knowing where the bus is, data the village doesn't even have. And the queue isn't a quick fix: it touches the whole send path."))]},
    {"tema": L("O que acompanhar depois do lançamento", "What to watch after launch"),
     "enunciado": L("A versão vai para 10% dos aparelhos. Que números decidem se ela sobe para 100%?",
                    "The version goes to 10% of devices. Which numbers decide whether it goes up to 100%?"),
     "opcoes": [
      op(L("Downloads, nota na loja e quantos moradores abrem o app por dia, que mostram se a vila adotou o app de verdade",
           "Downloads, store rating and how many residents open the app daily, which show whether the village really took to it"), 4,
         L("Mostram adoção, não saúde da versão: a nota demora a reagir, e um defeito que perde pedidos passa despercebido por dias.",
           "They show adoption, not the health of the version: the rating is slow to react, and a defect that loses orders goes unnoticed for days.")),
      op(L("Gravar cada toque e o texto digitado nos formulários, para reproduzir qualquer erro exatamente como aconteceu com a pessoa",
           "Recording every tap and the text typed into forms, to reproduce any error exactly as it happened to the person"), 2,
         L("Grava CPF e telefone sem necessidade, o que vai contra a minimização da LGPD; e não diz se a versão pode subir.",
           "It records CPF and phone numbers for no need, which goes against LGPD data minimisation; and it doesn't say whether the version can go up.")),
      op(L("Sessões sem falha por versão, pedidos parados na fila há mais de 1 hora e tempo até a tela de horários aparecer",
           "Crash-free sessions per version, orders stuck in the queue for over 1 hour and time until the timetable screen appears"), 10,
         L("Ótimo: cada número mede uma peça que você montou e tem um limite para pausar a versão antes de chegar a todos.",
           "Great: each number measures a piece you built and has a threshold for halting the version before it reaches everyone."))]},
    {"tema": L("Que limite admitir", "Which limit to admit"),
     "enunciado": L("Os horários vêm da tabela da empresa de ônibus, não de GPS. Como o app trata isso?",
                    "The times come from the bus company's timetable, not from GPS. How does the app handle that?"),
     "opcoes": [
      op(L("Estimar o atraso com a média dos últimos dias e mostrar \"chega em 4 min\", que é o que o morador quer saber",
           "Estimate the delay from the average of recent days and show \"arrives in 4 min\", which is what residents want to know"), 4,
         L("Parece tempo real sem ser: no dia em que a estimativa errar, a pessoa perde o ônibus confiando no app.",
           "It looks like real time without being it: on the day the estimate is wrong, the person misses the bus trusting the app.")),
      op(L("Dizer na tela que é horário programado, mostrar quando a tabela foi atualizada e deixar tempo real para quando houver GPS",
           "Say on screen that it's the scheduled time, show when the timetable was updated and leave real time for when GPS exists"), 10,
         L("Ótimo: admite o limite com clareza, dá à pessoa o que ela precisa para decidir e não promete o que o dado não sustenta.",
           "Great: it admits the limit clearly, gives the person what they need to decide and doesn't promise what the data can't back up.")),
      op(L("Tirar os horários do app até os ônibus terem GPS, para não arriscar mostrar uma informação que pode estar errada",
           "Remove the times from the app until the buses have GPS, so as not to risk showing information that may be wrong"), 3,
         L("Joga fora um serviço útil: a tabela acerta na maioria dos dias, e o morador volta a ligar para a rodoviária.",
           "It throws away a useful service: the timetable is right most days, and residents go back to phoning the bus station."))]},
  ],
}

assert len(PROJETO["tarefas"]) in (6, 7)
assert sum(t["pontos"] for t in PROJETO["tarefas"]) == 70
assert sum(t["pontos"] for t in PROJETO["tarefas"]) + sum(max(o["pontos"] for o in d["opcoes"]) for d in PROJETO["decisoes"]) == 100

# A melhor opção de cada decisão gira entre as posições, para a resposta não ficar sempre no mesmo lugar.
for _k, _d in enumerate(PROJETO["decisoes"]):
    _ops = _d["opcoes"]
    _melhor = max(_ops, key=lambda o: o["pontos"])
    _resto = [o for o in _ops if o is not _melhor]
    _alvo = (_k + 2) % len(_ops)
    _d["opcoes"] = _resto[:_alvo] + [_melhor] + _resto[_alvo:]
