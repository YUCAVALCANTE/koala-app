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
  Object? paraMapa() => build(const BuildContext()).paraMapa();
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
Object? _m(Widget? w) => w == null ? null : w.paraMapa();
List<Object?> _ms(List<Widget> ws) { final r = <Object?>[]; for (final w in ws) { r.add(w.paraMapa()); } return r; }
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
  final Widget? leading; final Widget? title; final Widget? subtitle; final Widget? trailing; final bool temToque;
  ListTile({super.key, this.leading, this.title, this.subtitle, this.trailing, Function? onTap}) : temToque = onTap != null;
  Object? paraMapa() => {'w': 'ListTile', 'leading': _m(leading), 'title': _m(title), 'subtitle': _m(subtitle), 'trailing': _m(trailing), 'toque': temToque};
}
class IconButton extends Widget {
  final Widget icon; final String? tooltip; final bool ativo;
  IconButton({super.key, required this.icon, this.tooltip, Function? onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => {'w': 'IconButton', 'icon': _m(icon), 'tooltip': tooltip, 'ativo': ativo};
}
class FilledButton extends Widget {
  final Widget? child; final bool ativo;
  FilledButton({super.key, this.child, Function? onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => {'w': 'FilledButton', 'child': _m(child), 'ativo': ativo};
}
class OutlinedButton extends Widget {
  final Widget? child; final bool ativo;
  OutlinedButton({super.key, this.child, Function? onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => {'w': 'OutlinedButton', 'child': _m(child), 'ativo': ativo};
}
class TextButton extends Widget {
  final Widget? child; final bool ativo;
  TextButton({super.key, this.child, Function? onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => {'w': 'TextButton', 'child': _m(child), 'ativo': ativo};
}
class FloatingActionButton extends Widget {
  final Widget? child; final String? tooltip; final bool ativo;
  FloatingActionButton({super.key, this.child, this.tooltip, Function? onPressed}) : ativo = onPressed != null;
  Object? paraMapa() => {'w': 'FloatingActionButton', 'child': _m(child), 'tooltip': tooltip, 'ativo': ativo};
}
class Semantics extends Widget {
  final String? label; final bool? button; final bool? header; final Widget? child;
  const Semantics({super.key, this.label, this.button, this.header, this.child});
  Object? paraMapa() => {'w': 'Semantics', 'label': label, 'button': button, 'header': header, 'child': _m(child)};
}
class ExcludeSemantics extends Widget { final Widget child; const ExcludeSemantics({super.key, required this.child}); Object? paraMapa() => {'w': 'ExcludeSemantics', 'child': _m(child)}; }
class MergeSemantics extends Widget { final Widget child; const MergeSemantics({super.key, required this.child}); Object? paraMapa() => {'w': 'MergeSemantics', 'child': _m(child)}; }
class TextField extends Widget {
  final InputDecoration? decoration; final String? keyboardType; final bool obscureText;
  const TextField({super.key, this.decoration, this.keyboardType, this.obscureText = false});
  Object? paraMapa() => {'w': 'TextField', 'decoration': decoration?.paraMapa(), 'teclado': keyboardType, 'obscure': obscureText};
}
class SingleChildScrollView extends Widget { final Widget? child; final EdgeInsets? padding; const SingleChildScrollView({super.key, this.child, this.padding}); Object? paraMapa() => {'w': 'SingleChildScrollView', 'padding': padding?.paraMapa(), 'child': _m(child)}; }
class ListView extends Widget {
  final List<Widget> children; final EdgeInsets? padding; final int? itemCount; final Widget Function(BuildContext, int)? itemBuilder; final bool construtor;
  const ListView({super.key, this.children = const [], this.padding}) : itemCount = null, itemBuilder = null, construtor = false;
  const ListView.builder({super.key, required this.itemCount, required this.itemBuilder, this.padding}) : children = const [], construtor = true;
  Object? paraMapa() {
    if (!construtor) return {'w': 'ListView', 'padding': padding?.paraMapa(), 'children': _ms(children), 'total': children.length, 'construidos': children.length};
    final n = itemCount ?? 0; final visiveis = n < 12 ? n : 12; final filhos = <Object?>[];
    for (var i = 0; i < visiveis; i++) { filhos.add(itemBuilder!(const BuildContext(), i).paraMapa()); }
    return {'w': 'ListView', 'builder': true, 'padding': padding?.paraMapa(), 'children': filhos, 'total': n, 'construidos': visiveis};
  }
}
class GridView extends Widget {
  final int crossAxisCount; final List<Widget> children; final double crossAxisSpacing; final double mainAxisSpacing;
  const GridView.count({super.key, required this.crossAxisCount, this.children = const [], this.crossAxisSpacing = 0, this.mainAxisSpacing = 0});
  Object? paraMapa() => {'w': 'GridView', 'colunas': crossAxisCount, 'gap': crossAxisSpacing, 'children': _ms(children)};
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
