// Motor do Koala.app: compila e roda, dentro do navegador, o Dart que a pessoa escreve.
// Usa o dart_eval (um compilador e interpretador de Dart escrito em Dart) compilado para WebAssembly.
// O jogo chama koalaDart(codigo, funcao) num Web Worker; a resposta é um texto JSON:
//   {"ok": true, "valor": "..."}  ou  {"ok": false, "erro": "...", "fase": "compilar" | "rodar"}
// Para gerar: dart compile wasm -O2 -o ../../js/motor/motor.wasm web/main.dart (ver ferramentas/motor_dart/LEIAME.md)
import 'dart:async';
import 'dart:js_interop';
import 'package:dart_eval/dart_eval.dart';
import 'package:dart_eval/dart_eval_bridge.dart';

@JS('koalaDart')
external set _exportar(JSFunction f);

String _json(String s) => '"${s.replaceAll('\\', '\\\\').replaceAll('"', '\\"').replaceAll('\n', '\\n').replaceAll('\r', '')}"';

Object? _desembrulhar(Object? v) => v is $Value ? v.$reified : v;

Future<String> rodar(String codigo, String funcao) async {
  Program programa;
  try {
    final compilador = Compiler();
    programa = compilador.compile({'default': {'main.dart': codigo}});
  } catch (e) {
    return '{"ok":false,"fase":"compilar","erro":${_json('$e')}}';
  }
  try {
    final runtime = Runtime.ofProgram(programa);
    var r = runtime.executeLib('package:default/main.dart', funcao);
    r = _desembrulhar(r);
    if (r is Future) r = _desembrulhar(await r);
    return '{"ok":true,"valor":${_json('$r')}}';
  } catch (e) {
    return '{"ok":false,"fase":"rodar","erro":${_json('$e')}}';
  }
}

void main() {
  _exportar = ((JSString c, JSString f) => rodar(c.toDart, f.toDart).then((s) => s.toJS).toJS).toJS;
}
