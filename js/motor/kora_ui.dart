// kora_ui: um pedaço da API do Flutter reescrito em Dart puro, para o jogo montar telas no navegador.
// Os nomes e os parâmetros são os mesmos do Flutter (material_ui); cada widget vira um mapa que o jogo desenha.
abstract class Key { const Key(); }
class ValueKey extends Key { final Object? valor; const ValueKey(this.valor); }
class BuildContext { const BuildContext(); }
abstract class Widget {
  final Key? key;
  const Widget({this.key});
  Object? paraMapa();
}
abstract class StatelessWidget extends Widget {
  const StatelessWidget({super.key});
  Widget build(BuildContext context);
  Object? paraMapa() => _m(build(const BuildContext()));
}
class Color { final int value; const Color(this.value); }
class Colors {
  static const white = Color(0xFFFFFFFF);
  static const black = Color(0xFF000000);
  static const transparent = Color(0x00000000);
}
class FontWeight { final int w; const FontWeight(this.w); static const normal = FontWeight(400); static const w600 = FontWeight(600); static const bold = FontWeight(700); }
class TextStyle {
  final double? fontSize; final FontWeight? fontWeight; final Color? color;
  const TextStyle({this.fontSize, this.fontWeight, this.color});
  Object? paraMapa() => {'fontSize': fontSize, 'fontWeight': fontWeight?.w, 'color': color?.value};
}
class TextOverflow { final String n; const TextOverflow(this.n);
  static const clip = TextOverflow('clip'); static const ellipsis = TextOverflow('ellipsis'); static const fade = TextOverflow('fade'); static const visible = TextOverflow('visible'); }
class MainAxisAlignment { final String n; const MainAxisAlignment(this.n);
  static const start = MainAxisAlignment('start'); static const end = MainAxisAlignment('end'); static const center = MainAxisAlignment('center');
  static const spaceBetween = MainAxisAlignment('spaceBetween'); static const spaceAround = MainAxisAlignment('spaceAround'); static const spaceEvenly = MainAxisAlignment('spaceEvenly'); }
class CrossAxisAlignment { final String n; const CrossAxisAlignment(this.n);
  static const start = CrossAxisAlignment('start'); static const end = CrossAxisAlignment('end'); static const center = CrossAxisAlignment('center'); static const stretch = CrossAxisAlignment('stretch'); }
class MainAxisSize { final String n; const MainAxisSize(this.n); static const min = MainAxisSize('min'); static const max = MainAxisSize('max'); }
class EdgeInsets {
  final double left; final double top; final double right; final double bottom;
  const EdgeInsets.fromLTRB(this.left, this.top, this.right, this.bottom);
  const EdgeInsets.all(double v) : left = v, top = v, right = v, bottom = v;
  const EdgeInsets.symmetric({double horizontal = 0, double vertical = 0}) : left = horizontal, right = horizontal, top = vertical, bottom = vertical;
  const EdgeInsets.only({this.left = 0, this.top = 0, this.right = 0, this.bottom = 0});
  static const zero = EdgeInsets.all(0);
  Object? paraMapa() => [left, top, right, bottom];
}
class IconData { final String nome; const IconData(this.nome); }
class Icons {
  static const add = IconData('add'); static const remove = IconData('remove'); static const delete = IconData('delete');
  static const shopping_cart = IconData('shopping_cart'); static const search = IconData('search'); static const arrow_back = IconData('arrow_back');
  static const directions_bus = IconData('directions_bus'); static const local_pharmacy = IconData('local_pharmacy'); static const bakery_dining = IconData('bakery_dining');
  static const favorite = IconData('favorite'); static const favorite_border = IconData('favorite_border'); static const refresh = IconData('refresh');
  static const camera_alt = IconData('camera_alt'); static const close = IconData('close'); static const check = IconData('check');
  static const error_outline = IconData('error_outline'); static const calendar_today = IconData('calendar_today'); static const person = IconData('person');
}
class InputDecoration {
  final String? labelText; final String? hintText; final String? helperText; final String? errorText;
  const InputDecoration({this.labelText, this.hintText, this.helperText, this.errorText});
  Object? paraMapa() => {'labelText': labelText, 'hintText': hintText, 'helperText': helperText, 'errorText': errorText};
}
class Text extends Widget {
  final String data; final int? maxLines; final TextOverflow? overflow; final TextStyle? style; final String? semanticsLabel;
  const Text(this.data, {super.key, this.maxLines, this.overflow, this.style, this.semanticsLabel});
  Object? paraMapa() => {'w': 'Text', 'data': data, 'maxLines': maxLines, 'overflow': overflow?.n, 'style': style?.paraMapa(), 'semanticsLabel': semanticsLabel};
}
class Icon extends Widget {
  final IconData icone; final double? size; final String? semanticLabel; final Color? color;
  const Icon(this.icone, {super.key, this.size, this.semanticLabel, this.color});
  Object? paraMapa() => {'w': 'Icon', 'icone': icone.nome, 'size': size, 'semanticLabel': semanticLabel};
}
// _m monta um filho e guarda o caminho dele na árvore (o State de cada StatefulWidget fica preso ao caminho).
final List<int> _caminho = [];
final List<int> _contagem = [0];
Object? _m(Widget? w) {
  if (w == null) return null;
  final i = _contagem.last;
  _contagem[_contagem.length - 1] = i + 1;
  _caminho.add(i); _contagem.add(0);
  try {
    final r = w.paraMapa();
    final k = w.key;
    if (r is Map && k is ValueKey) r['key'] = '${k.valor}';
    return r;
  } finally { _caminho.removeLast(); _contagem.removeLast(); }
}
List<Object?> _ms(List<Widget> ws) { final r = <Object?>[]; for (final w in ws) { r.add(_m(w)); } return r; }
class Center extends Widget { final Widget? child; const Center({super.key, this.child}); Object? paraMapa() => {'w': 'Center', 'child': _m(child)}; }
class Padding extends Widget { final EdgeInsets padding; final Widget? child; const Padding({super.key, required this.padding, this.child}); Object? paraMapa() => {'w': 'Padding', 'padding': padding.paraMapa(), 'child': _m(child)}; }
class SizedBox extends Widget {
  final double? width; final double? height; final Widget? child;
  const SizedBox({super.key, this.width, this.height, this.child});
  Object? paraMapa() => {'w': 'SizedBox', 'width': width, 'height': height, 'child': _m(child)};
}
class Container extends Widget {
  final EdgeInsets? padding; final EdgeInsets? margin; final Color? color; final double? width; final double? height; final Widget? child;
  const Container({super.key, this.padding, this.margin, this.color, this.width, this.height, this.child});
  Object? paraMapa() => {'w': 'Container', 'padding': padding?.paraMapa(), 'margin': margin?.paraMapa(), 'color': color?.value, 'width': width, 'height': height, 'child': _m(child)};
}
class Column extends Widget {
  final List<Widget> children; final MainAxisAlignment mainAxisAlignment; final CrossAxisAlignment crossAxisAlignment; final MainAxisSize mainAxisSize;
  const Column({super.key, this.children = const [], this.mainAxisAlignment = MainAxisAlignment.start, this.crossAxisAlignment = CrossAxisAlignment.center, this.mainAxisSize = MainAxisSize.max});
  Object? paraMapa() => {'w': 'Column', 'main': mainAxisAlignment.n, 'cross': crossAxisAlignment.n, 'size': mainAxisSize.n, 'children': _ms(children)};
}
class Row extends Widget {
  final List<Widget> children; final MainAxisAlignment mainAxisAlignment; final CrossAxisAlignment crossAxisAlignment; final MainAxisSize mainAxisSize;
  const Row({super.key, this.children = const [], this.mainAxisAlignment = MainAxisAlignment.start, this.crossAxisAlignment = CrossAxisAlignment.center, this.mainAxisSize = MainAxisSize.max});
  Object? paraMapa() => {'w': 'Row', 'main': mainAxisAlignment.n, 'cross': crossAxisAlignment.n, 'size': mainAxisSize.n, 'children': _ms(children)};
}
class Wrap extends Widget {
  final List<Widget> children; final double spacing; final double runSpacing;
  const Wrap({super.key, this.children = const [], this.spacing = 0, this.runSpacing = 0});
  Object? paraMapa() => {'w': 'Wrap', 'spacing': spacing, 'runSpacing': runSpacing, 'children': _ms(children)};
}
class Expanded extends Widget { final int flex; final Widget child; const Expanded({super.key, this.flex = 1, required this.child}); Object? paraMapa() => {'w': 'Expanded', 'flex': flex, 'child': _m(child)}; }
class Flexible extends Widget { final int flex; final Widget child; const Flexible({super.key, this.flex = 1, required this.child}); Object? paraMapa() => {'w': 'Flexible', 'flex': flex, 'child': _m(child)}; }
class Spacer extends Widget { final int flex; const Spacer({super.key, this.flex = 1}); Object? paraMapa() => {'w': 'Spacer', 'flex': flex}; }
class Scaffold extends Widget {
  final Widget? appBar; final Widget? body; final Widget? floatingActionButton; final Widget? bottomNavigationBar;
  const Scaffold({super.key, this.appBar, this.body, this.floatingActionButton, this.bottomNavigationBar});
  Object? paraMapa() => {'w': 'Scaffold', 'appBar': _m(appBar), 'body': _m(body), 'fab': _m(floatingActionButton), 'bottom': _m(bottomNavigationBar)};
}
class AppBar extends Widget {
  final Widget? title; final List<Widget> actions;
  const AppBar({super.key, this.title, this.actions = const []});
  Object? paraMapa() => {'w': 'AppBar', 'title': _m(title), 'actions': _ms(actions)};
}
class SafeArea extends Widget { final Widget child; const SafeArea({super.key, required this.child}); Object? paraMapa() => {'w': 'SafeArea', 'child': _m(child)}; }
class Card extends Widget { final Widget? child; const Card({super.key, this.child}); Object? paraMapa() => {'w': 'Card', 'child': _m(child)}; }
class Divider extends Widget { const Divider({super.key}); Object? paraMapa() => {'w': 'Divider'}; }
class CircleAvatar extends Widget { final double radius; final Widget? child; const CircleAvatar({super.key, this.radius = 20, this.child}); Object? paraMapa() => {'w': 'CircleAvatar', 'radius': radius, 'child': _m(child)}; }
class ListTile extends Widget {
  final Widget? leading; final Widget? title; final Widget? subtitle; final Widget? trailing; final bool temToque; final Function? onTap;
  ListTile({super.key, this.leading, this.title, this.subtitle, this.trailing, this.onTap}) : temToque = onTap != null;
  Object? paraMapa() => _alvo({'w': 'ListTile', 'leading': _m(leading), 'title': _m(title), 'subtitle': _m(subtitle), 'trailing': _m(trailing), 'toque': temToque}, onTap);
}
class IconButton extends Widget {
  final Widget icon; final String? tooltip; final bool ativo; final Function? onPressed;
  IconButton({super.key, required this.icon, this.tooltip, this.onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => _alvo({'w': 'IconButton', 'icon': _m(icon), 'tooltip': tooltip, 'ativo': ativo}, onPressed);
}
class FilledButton extends Widget {
  final Widget? child; final bool ativo; final Function? onPressed;
  FilledButton({super.key, this.child, this.onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => _alvo({'w': 'FilledButton', 'child': _m(child), 'ativo': ativo}, onPressed);
}
class OutlinedButton extends Widget {
  final Widget? child; final bool ativo; final Function? onPressed;
  OutlinedButton({super.key, this.child, this.onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => _alvo({'w': 'OutlinedButton', 'child': _m(child), 'ativo': ativo}, onPressed);
}
class TextButton extends Widget {
  final Widget? child; final bool ativo; final Function? onPressed;
  TextButton({super.key, this.child, this.onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => _alvo({'w': 'TextButton', 'child': _m(child), 'ativo': ativo}, onPressed);
}
class FloatingActionButton extends Widget {
  final Widget? child; final String? tooltip; final bool ativo; final Function? onPressed;
  FloatingActionButton({super.key, this.child, this.tooltip, this.onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => _alvo({'w': 'FloatingActionButton', 'child': _m(child), 'tooltip': tooltip, 'ativo': ativo}, onPressed);
}
class Semantics extends Widget {
  final String? label; final bool? button; final bool? header; final Widget? child;
  const Semantics({super.key, this.label, this.button, this.header, this.child});
  Object? paraMapa() => {'w': 'Semantics', 'label': label, 'button': button, 'header': header, 'child': _m(child)};
}
class ExcludeSemantics extends Widget { final Widget child; const ExcludeSemantics({super.key, required this.child}); Object? paraMapa() => {'w': 'ExcludeSemantics', 'child': _m(child)}; }
class MergeSemantics extends Widget { final Widget child; const MergeSemantics({super.key, required this.child}); Object? paraMapa() => {'w': 'MergeSemantics', 'child': _m(child)}; }
class TextField extends Widget {
  final InputDecoration? decoration; final String? keyboardType; final bool obscureText; final void Function(String)? onChanged;
  const TextField({super.key, this.decoration, this.keyboardType, this.obscureText = false, this.onChanged});
  Object? paraMapa() => _campo({'w': 'TextField', 'decoration': decoration?.paraMapa(), 'teclado': keyboardType, 'obscure': obscureText}, onChanged);
}
class SingleChildScrollView extends Widget { final Widget? child; final EdgeInsets? padding; const SingleChildScrollView({super.key, this.child, this.padding}); Object? paraMapa() => {'w': 'SingleChildScrollView', 'padding': padding?.paraMapa(), 'child': _m(child)}; }
class ListView extends Widget {
  final List<Widget> children; final EdgeInsets? padding; final int? itemCount; final Widget Function(BuildContext, int)? itemBuilder; final bool construtor;
  const ListView({super.key, this.children = const [], this.padding}) : itemCount = null, itemBuilder = null, construtor = false;
  const ListView.builder({super.key, required this.itemCount, required this.itemBuilder, this.padding}) : children = const [], construtor = true;
  Object? paraMapa() {
    if (!construtor) return {'w': 'ListView', 'padding': padding?.paraMapa(), 'children': _ms(children), 'total': children.length, 'construidos': children.length};
    final n = itemCount ?? 0; final visiveis = n < 12 ? n : 12; final filhos = <Object?>[];
    for (var i = 0; i < visiveis; i++) { filhos.add(_m(itemBuilder!(const BuildContext(), i))); }
    return {'w': 'ListView', 'builder': true, 'padding': padding?.paraMapa(), 'children': filhos, 'total': n, 'construidos': visiveis};
  }
}
class GridView extends Widget {
  final int crossAxisCount; final List<Widget> children; final double crossAxisSpacing; final double mainAxisSpacing;
  const GridView.count({super.key, required this.crossAxisCount, this.children = const [], this.crossAxisSpacing = 0, this.mainAxisSpacing = 0});
  Object? paraMapa() => {'w': 'GridView', 'colunas': crossAxisCount, 'gap': crossAxisSpacing, 'children': _ms(children)};
}
// ---------- estado: StatefulWidget, State e setState ----------
// Cada State fica preso ao caminho do widget na árvore e ao tipo dele, como o Element do Flutter.
// Se o widget some da árvore na montagem seguinte, o State recebe dispose() e mounted vira false.
abstract class StatefulWidget extends Widget {
  const StatefulWidget({super.key});
  State createState();
  Object? paraMapa() => _montarEstado(this);
}
abstract class State<T extends StatefulWidget> {
  late T widget;
  bool mounted = false;
  BuildContext get context => const BuildContext();
  void initState() {}
  void didUpdateWidget(T oldWidget) {}
  void dispose() {}
  Widget build(BuildContext context);
  void setState(void Function() fn) {
    if (!mounted) throw StateError('setState() called after dispose(): o State já saiu da árvore');
    fn();
    _arvoreSuja = true;
  }
}
final Map<String, State> _estados = {};
final Set<String> _vistos = {};
bool _arvoreSuja = false;
Object? _montarEstado(StatefulWidget w) {
  final k = w.key;
  final chave = _caminho.join('.') + ':' + w.runtimeType.toString() + (k is ValueKey ? '#${k.valor}' : '');
  _vistos.add(chave);
  var s = _estados[chave];
  if (s == null) {
    s = w.createState();
    s.widget = w;
    s.mounted = true;
    _estados[chave] = s;
    s.initState();
  } else {
    final velho = s.widget;
    s.widget = w;
    s.didUpdateWidget(velho);
  }
  return _m(s.build(const BuildContext()));
}

// ---------- alvos de toque e campos (para os testes de widget) ----------
class _Alvo { final String tipo; final Map mapa; final Function? acao; _Alvo(this.tipo, this.mapa, this.acao); }
final List<_Alvo> _alvos = [];
Object? _alvo(Map m, Function? acao) { _alvos.add(_Alvo('toque', m, acao)); return m; }
Object? _campo(Map m, void Function(String)? acao) { _alvos.add(_Alvo('campo', m, acao)); return m; }

class CircularProgressIndicator extends Widget {
  final String? semanticsLabel;
  const CircularProgressIndicator({super.key, this.semanticsLabel});
  Object? paraMapa() => {'w': 'CircularProgressIndicator', 'semanticsLabel': semanticsLabel};
}
class Switch extends Widget {
  final bool value; final void Function(bool)? onChanged;
  const Switch({super.key, required this.value, this.onChanged});
  Object? paraMapa() { final f = onChanged; return _alvo({'w': 'Switch', 'value': value, 'ativo': f != null}, f == null ? null : () => f(!value)); }
}
class Checkbox extends Widget {
  final bool value; final void Function(bool?)? onChanged;
  const Checkbox({super.key, required this.value, this.onChanged});
  Object? paraMapa() { final f = onChanged; return _alvo({'w': 'Checkbox', 'value': value, 'ativo': f != null}, f == null ? null : () => f(!value)); }
}
class SwitchListTile extends Widget {
  final Widget? title; final bool value; final void Function(bool)? onChanged;
  const SwitchListTile({super.key, this.title, required this.value, this.onChanged});
  Object? paraMapa() { final f = onChanged; return _alvo({'w': 'ListTile', 'title': _m(title), 'trailing': {'w': 'Switch', 'value': value, 'ativo': f != null}, 'toque': f != null}, f == null ? null : () => f(!value)); }
}

// Monta a árvore inteira a partir da raiz, como um quadro do Flutter.
Object? _quadro(Widget raiz) {
  _caminho.clear(); _contagem..clear()..add(0); _alvos.clear(); _vistos.clear(); _arvoreSuja = false;
  final r = _m(raiz);
  final saiu = <String>[];
  for (final k in _estados.keys) { if (!_vistos.contains(k)) saiu.add(k); }
  for (final k in saiu) { final s = _estados.remove(k)!; s.dispose(); s.mounted = false; }
  return r;
}
void _desmontarTudo() { for (final s in _estados.values) { s.dispose(); s.mounted = false; } _estados.clear(); }

// ---------- flutter_test em miniatura: testWidgets, find, expect ----------
class TestFailure implements Exception { final String message; TestFailure(this.message); String toString() => message; }
void _textos(Object? n, List<String> saida) {
  if (n is Map) {
    if (n['w'] == 'Text' && n['data'] != null) saida.add('${n['data']}');
    for (final v in n.values) { _textos(v, saida); }
  } else if (n is List) { for (final v in n) { _textos(v, saida); } }
}
String _rotuloDe(Map m) {
  if (m['tooltip'] != null) return '${m['tooltip']}';
  final t = <String>[]; _textos(m, t); return t.join(' ');
}
String? _rotuloCampo(Map m) { final d = m['decoration']; return d is Map ? d['labelText'] as String? : null; }
class Finder {
  final String tipo; final String valor; final String descricao;
  const Finder(this.tipo, this.valor, this.descricao);
  bool _casa(Map n) {
    if (tipo == 'text') return n['w'] == 'Text' && n['data'] == valor;
    if (tipo == 'textContaining') return n['w'] == 'Text' && '${n['data']}'.contains(valor);
    if (tipo == 'tooltip') return n['tooltip'] == valor;
    if (tipo == 'icon') return n['w'] == 'Icon' && n['icone'] == valor;
    if (tipo == 'key') return n['key'] == valor;
    if (tipo == 'type') return n['w'] == valor;
    if (tipo == 'label') return n['semanticsLabel'] == valor || n['label'] == valor || n['semanticLabel'] == valor;
    return false;
  }
  int contar(Object? n) {
    var c = 0;
    if (n is Map) { if (_casa(n)) c++; for (final v in n.values) { c += contar(v); } }
    else if (n is List) { for (final v in n) { c += contar(v); } }
    return c;
  }
  String toString() => descricao;
}
class _Find {
  const _Find();
  Finder text(String s) => Finder('text', s, 'find.text("$s")');
  Finder textContaining(String s) => Finder('textContaining', s, 'find.textContaining("$s")');
  Finder byTooltip(String s) => Finder('tooltip', s, 'find.byTooltip("$s")');
  Finder byIcon(IconData i) => Finder('icon', i.nome, 'find.byIcon(Icons.${i.nome})');
  Finder byKey(Key k) => Finder('key', k is ValueKey ? '${k.valor}' : '$k', 'find.byKey($k)');
  Finder byType(Type t) => Finder('type', t.toString(), 'find.byType($t)');
  Finder bySemanticsLabel(String s) => Finder('label', s, 'find.bySemanticsLabel("$s")');
}
const find = _Find();
class Matcher { final String tipo; final int n; const Matcher(this.tipo, this.n); }
const findsOneWidget = Matcher('um', 1);
const findsNothing = Matcher('nenhum', 0);
const findsWidgets = Matcher('alguns', 1);
Matcher findsNWidgets(int n) => Matcher('n', n);
Matcher findsAtLeastNWidgets(int n) => Matcher('pelomenos', n);
Object? _arvoreAtual;
void expect(Object? atual, Object? esperado, {String? reason}) {
  final pq = reason == null ? '' : ' ($reason)';
  if (atual is Finder && esperado is Matcher) {
    final c = atual.contar(_arvoreAtual);
    final ok = esperado.tipo == 'um' ? c == 1 : esperado.tipo == 'nenhum' ? c == 0 : esperado.tipo == 'alguns' ? c >= 1 : esperado.tipo == 'pelomenos' ? c >= esperado.n : c == esperado.n;
    if (!ok) {
      final quer = esperado.tipo == 'um' ? 'exatamente 1 widget' : esperado.tipo == 'nenhum' ? 'nenhum widget' : esperado.tipo == 'alguns' ? 'pelo menos 1 widget' : esperado.tipo == 'pelomenos' ? 'pelo menos ${esperado.n} widgets' : '${esperado.n} widgets';
      throw TestFailure('Esperava $quer em $atual, achou $c$pq');
    }
    return;
  }
  if (esperado is bool && atual is bool && atual != esperado) throw TestFailure('Esperava $esperado, veio $atual$pq');
  if (atual != esperado) throw TestFailure('Esperava $esperado, veio $atual$pq');
}
const isTrue = true;
const isFalse = false;
class WidgetTester {
  Widget? _raiz;
  Future<void> pumpWidget(Widget w) async { _raiz = w; await Future<void>.delayed(Duration.zero); _arvoreAtual = _quadro(w); }
  Future<void> pump([Duration? d]) async {
    await Future<void>.delayed(d ?? Duration.zero);
    // como no Flutter, só reconstrói o que pediu setState; sem setState, a tela continua igual
    final r = _raiz;
    if (r != null && _arvoreSuja) _arvoreAtual = _quadro(r);
  }
  Future<void> pumpAndSettle() async { for (var i = 0; i < 5; i++) { await pump(); } }
  _Alvo _achar(Finder f, String tipo) {
    final achados = <_Alvo>[];
    for (final a in _alvos) {
      if (a.tipo == tipo && (f.contar(a.mapa) > 0 || (f.tipo == 'tooltip' && a.mapa['tooltip'] == f.valor) || (f.tipo == 'text' && _rotuloDe(a.mapa) == f.valor) || (f.tipo == 'text' && _rotuloCampo(a.mapa) == f.valor))) achados.add(a);
    }
    if (achados.isEmpty) throw TestFailure(tipo == 'campo' ? 'Nenhum campo de texto em $f' : 'Nada tocável em $f');
    if (achados.length > 1) throw TestFailure('$f achou ${achados.length} alvos; o toque precisa de um só');
    return achados.first;
  }
  Future<void> tap(Finder f) async {
    final a = _achar(f, 'toque');
    final acao = a.acao;
    // como no Flutter: tocar num botão desativado (onPressed null) não faz nada
    if (acao != null) acao();
  }
  Future<void> enterText(Finder f, String texto) async {
    final a = _achar(f, 'campo');
    final acao = a.acao;
    if (acao != null) acao(texto);
  }
}
class _TesteWidget { final String nome; final Future<void> Function(WidgetTester) corpo; _TesteWidget(this.nome, this.corpo); }
final List<_TesteWidget> _testesWidget = [];
void testWidgets(String nome, Future<void> Function(WidgetTester) corpo) { _testesWidget.add(_TesteWidget(nome, corpo)); }
// Roda os testWidgets que `registrar` declarar. Devolve "ok" se todos passaram, ou "falhou: <teste>: <motivo>".
Future<String> rodarTestesDeWidget(void Function() registrar) async {
  _testesWidget.clear();
  registrar();
  if (_testesWidget.isEmpty) return 'nenhum teste';
  for (final t in List<_TesteWidget>.of(_testesWidget)) {
    _desmontarTudo();
    try {
      await t.corpo(WidgetTester());
    } catch (e) {
      _desmontarTudo();
      return 'falhou: ${t.nome}: ${e is TestFailure ? e.message : e.toString()}';
    }
  }
  _desmontarTudo();
  return 'ok';
}
// Para as telas com toques: monta, toca nos rótulos em ordem (re-montando a cada toque) e devolve a árvore final.
Future<Object?> _koalaTelaComToques(Widget raiz, List<String> toques) async {
  _desmontarTudo();
  final t = WidgetTester();
  await t.pumpWidget(raiz);
  for (final r in toques) {
    final f = r.startsWith('campo:') ? null : Finder('text', r, '"$r"');
    if (f == null) {
      final partes = r.substring(6).split('=');
      await t.enterText(Finder('text', partes[0], '"${partes[0]}"'), partes.sublist(1).join('='));
    } else {
      _Alvo? a;
      for (final x in _alvos) { if (x.tipo == 'toque' && (x.mapa['tooltip'] == r || _rotuloDe(x.mapa) == r)) { a = x; break; } }
      if (a == null) throw TestFailure('Não achei nada tocável com o rótulo "$r"');
      final acao = a.acao;
      if (acao == null) throw TestFailure('"$r" está desativado');
      acao();
    }
    await t.pump();
  }
  return _arvoreAtual;
}

// ---------- JSON sem dart:convert ----------
String _koalaJson(Object? v) {
  if (v == null) return 'null';
  if (v is String) { return '"' + v.replaceAll('\\', '\\\\').replaceAll('"', '\\"').replaceAll('\n', '\\n') + '"'; }
  if (v is num || v is bool) return '$v';
  if (v is List) { final p = <String>[]; for (final x in v) { p.add(_koalaJson(x)); } return '[' + p.join(',') + ']'; }
  if (v is Map) { final p = <String>[]; for (final k in v.keys) { if (v[k] != null) p.add(_koalaJson('$k') + ':' + _koalaJson(v[k])); } return '{' + p.join(',') + '}'; }
  return _koalaJson('$v');
}
