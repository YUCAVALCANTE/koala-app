import 'dart:async';

import 'package:kora_servicos/dados/api_kora.dart';
import 'package:kora_servicos/dados/modelos.dart';

/// Dublê da ApiKora: cada chamada usa a próxima resposta da lista (dados ou uma exceção) e fica registrada.
class ApiFalsa implements ApiKora {
  ApiFalsa({
    this.horariosRespostas = const [],
    this.envioRespostas = const [],
    this.produtosResposta = const [],
  });
  final List<Object> horariosRespostas;
  final List<Object> envioRespostas;
  final List<Produto> produtosResposta;
  int chamadasHorarios = 0;
  final chaves = <String>[];
  final ids = <String>[];
  Completer<void>? trava;

  Object _proxima(List<Object> lista, int n) =>
      lista[n < lista.length ? n : lista.length - 1];

  @override
  Future<List<Horario>> horarios(String linha) async {
    final r = _proxima(horariosRespostas, chamadasHorarios++);
    if (trava != null) await trava!.future;
    if (r is Exception) throw r;
    return [for (final h in r as List<Object?>) h! as Horario];
  }

  @override
  Future<List<Produto>> produtos(String loja) async => produtosResposta;

  @override
  Future<String> enviarPedido(Pedido p, {required String chave}) async {
    final r = _proxima(envioRespostas, chaves.length);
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

Horario saida(int hora, int minuto) =>
    Horario('110', DateTime(2026, 12, 23, hora, minuto));
