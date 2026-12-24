// A ApiKora de verdade, com package:http. Nos testes entra um MockClient do próprio package:http.
// Regras: resposta fora de 2xx vira ApiException(status); sem conexão vira SemRede; demora vira ApiException(408)
// (passageira, o envio de pedidos tenta de novo); JSON fora do formato vira FormatException (recusado no modelo).
import 'dart:async';
import 'dart:convert';

import 'package:http/http.dart' as http;

import 'api_kora.dart';
import 'modelos.dart';

class ApiKoraHttp implements ApiKora {
  ApiKoraHttp(
    this._cliente,
    this._base, {
    this.limite = const Duration(seconds: 10),
  });

  final http.Client _cliente;
  final Uri _base;
  final Duration limite;

  Uri _url(String caminho) => _base.resolve(caminho);

  Future<Object?> _json(Future<http.Response> Function() fazer) async {
    final http.Response r;
    try {
      r = await fazer().timeout(limite);
    } on TimeoutException {
      // .timeout() não cancela a requisição: só para de esperar. Para o app, é uma falha passageira.
      throw const ApiException(408);
    } on http.ClientException {
      // na web e no celular, falha de conexão chega como ClientException (SocketException não existe na web)
      throw const SemRede();
    }
    if (r.statusCode < 200 || r.statusCode > 299) {
      throw ApiException(r.statusCode);
    }
    return jsonDecode(utf8.decode(r.bodyBytes));
  }

  List<Map<String, Object?>> _lista(Object? j) => switch (j) {
    final List<Object?> l when l.every((x) => x is Map<String, Object?>) => [
      for (final x in l) x as Map<String, Object?>,
    ],
    _ => throw const FormatException('esperava uma lista de objetos'),
  };

  @override
  Future<List<Produto>> produtos(String loja) async {
    final j = await _json(
      () => _cliente.get(_url('lojas/${Uri.encodeComponent(loja)}/produtos')),
    );
    return [for (final p in _lista(j)) Produto.fromJson(p)];
  }

  @override
  Future<List<Horario>> horarios(String linha) async {
    final j = await _json(
      () => _cliente.get(_url('linhas/${Uri.encodeComponent(linha)}/horarios')),
    );
    return [for (final h in _lista(j)) Horario.fromJson(h)];
  }

  @override
  Future<String> enviarPedido(Pedido p, {required String chave}) async {
    final j = await _json(
      () => _cliente.post(
        _url('pedidos'),
        headers: {'content-type': 'application/json', 'idempotency-key': chave},
        body: jsonEncode({'id': p.id, 'totalCentavos': p.totalCentavos}),
      ),
    );
    return switch (j) {
      {'protocolo': final String protocolo} => protocolo,
      _ => throw const FormatException('resposta sem protocolo'),
    };
  }
}
