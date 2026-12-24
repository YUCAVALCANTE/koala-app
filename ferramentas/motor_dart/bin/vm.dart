import 'dart:io';
import 'package:dart_eval/dart_eval.dart';
import 'package:dart_eval/dart_eval_bridge.dart';
void main(List<String> a) async {
  final c = File('lib/kora_ui.dart.txt').readAsStringSync() + '\n' + File(a[0]).readAsStringSync();
  try {
    final p = Compiler().compile({'default': {'main.dart': c}});
    var r = Runtime.ofProgram(p).executeLib('package:default/main.dart', 'f');
    if (r is $Value) r = r.$reified;
    if (r is Future) r = await r;
    if (r is $Value) r = r.$reified;
    print(r);
  } catch (e) { print('ERRO $e'); }
}
