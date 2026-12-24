import 'dart:async';

import 'modelos.dart';

/// Resposta HTTP com erro. 408, 429 e 5xx são passageiros; os outros 4xx não adiantam repetir.
class ApiException implements Exception {
  final int status;
  const ApiException(this.status);
  @override
  String toString() => 'ApiException: HTTP $status';
}

/// O aparelho está sem internet: nem chegou ao servidor.
class SemRede implements Exception {
  const SemRede();
}

/// O que o app precisa do servidor. As telas e os repositórios dependem só desta interface:
/// nos testes entra um dublê, no app entra a implementação HTTP (ou a demonstração abaixo).
abstract interface class ApiKora {
  Future<List<Produto>> produtos(String loja);
  Future<List<Horario>> horarios(String linha);

  /// Devolve o protocolo do pedido. O servidor guarda a chave: a mesma chave duas vezes não cria dois pedidos.
  Future<String> enviarPedido(Pedido p, {required String chave});
}

/// Relógio que espera: no app, espera de verdade; nos testes, um falso registra a espera e volta na hora.
abstract interface class Relogio {
  Future<void> esperar(Duration d);
}

class RelogioReal implements Relogio {
  const RelogioReal();
  @override
  Future<void> esperar(Duration d) => Future<void>.delayed(d);
}

/// API de demonstração: responde com dados da vila depois de um pequeno atraso, como uma rede lenta.
class ApiKoraDemo implements ApiKora {
  ApiKoraDemo({this.atraso = const Duration(milliseconds: 600)});
  final Duration atraso;
  final _pedidos = <String, String>{};

  static const _padaria = [
    {'id': 'pao', 'nome': 'Pão francês (6)', 'precoCentavos': 750},
    {'id': 'bolo', 'nome': 'Bolo de fubá', 'precoCentavos': 1290},
    {'id': 'queijo', 'nome': 'Pão de queijo (10)', 'precoCentavos': 1100},
  ];
  static const _farmacia = [
    {'id': 'dipirona', 'nome': 'Dipirona 500 mg', 'precoCentavos': 1545},
    {'id': 'soro', 'nome': 'Soro fisiológico', 'precoCentavos': 690},
  ];

  @override
  Future<List<Produto>> produtos(String loja) async {
    await Future<void>.delayed(atraso);
    final dados = loja == 'farmacia' ? _farmacia : _padaria;
    return [for (final j in dados) Produto.fromJson(j)];
  }

  @override
  Future<List<Horario>> horarios(String linha) async {
    await Future<void>.delayed(atraso);
    final hoje = DateTime.now();
    return [
      for (var i = 0; i < 36; i++)
        Horario(
          linha,
          DateTime(
            hoje.year,
            hoje.month,
            hoje.day,
            5 + i ~/ 2,
            i.isEven ? 10 : 40,
          ),
        ),
    ];
  }

  @override
  Future<String> enviarPedido(Pedido p, {required String chave}) async {
    await Future<void>.delayed(atraso);
    return _pedidos.putIfAbsent(chave, () => 'P-${100 + _pedidos.length}');
  }
}
