// Envio de pedidos pela rede da vila (tarefa 4 do projeto final).
import 'api_kora.dart';
import 'modelos.dart';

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

/// Regras: a chave de idempotência é `pedido-${id}` em toda tentativa; falha passageira (408, 429, 5xx) tenta até
/// 3 vezes esperando 1 s e 2 s e depois vai para a fila; outro 4xx não repete; SemRede vai direto para a fila;
/// reenviarFila manda na ordem e para no primeiro SemRede.
class EnvioDePedidos {
  EnvioDePedidos(this._api, [this._relogio = const RelogioReal()]);
  final ApiKora _api;
  final Relogio _relogio;
  final fila = <Pedido>[];

  static const maxTentativas = 3;

  bool _passageira(int status) =>
      status == 408 || status == 429 || status >= 500;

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
      final r = await _tentar(fila.first);
      // a rede caiu de novo: o resto espera, na mesma ordem
      if (r is NaFila) break;
      fila.removeAt(0);
      if (r is Enviado) enviados++;
    }
    return enviados;
  }
}
