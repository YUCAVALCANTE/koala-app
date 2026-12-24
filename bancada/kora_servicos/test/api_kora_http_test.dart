// Passo da trilha: a ApiKora de verdade, com package:http, testada com o MockClient (sem rede nenhuma).
import 'dart:async';
import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:kora_servicos/dados/api_kora.dart';
import 'package:kora_servicos/dados/api_kora_http.dart';
import 'package:kora_servicos/dados/modelos.dart';

final base = Uri.parse('https://api.kora.example/v1/');

http.Response json(Object? corpo, [int status = 200]) => http.Response.bytes(
  utf8.encode(jsonEncode(corpo)),
  status,
  headers: {'content-type': 'application/json'},
);

void main() {
  test('lê produtos com acento e monta a URL certa', () async {
    late Uri pedida;
    final api = ApiKoraHttp(
      MockClient((r) async {
        pedida = r.url;
        return json([
          {'id': 'pao', 'nome': 'Pão francês (6)', 'precoCentavos': 750},
        ]);
      }),
      base,
    );
    final lista = await api.produtos('padaria');
    expect(
      pedida.toString(),
      'https://api.kora.example/v1/lojas/padaria/produtos',
    );
    expect(lista.single.nome, 'Pão francês (6)');
  });

  test('JSON fora do formato vira FormatException (o modelo recusa)', () async {
    final api = ApiKoraHttp(
      MockClient(
        (_) async => json([
          {'id': 'pao', 'nome': 'Pão', 'precoCentavos': 7.5},
        ]),
      ),
      base,
    );
    expect(api.produtos('padaria'), throwsA(isA<FormatException>()));
    final api2 = ApiKoraHttp(
      MockClient((_) async => json({'erro': 'não é lista'})),
      base,
    );
    expect(api2.horarios('110'), throwsA(isA<FormatException>()));
  });

  test('503 vira ApiException(503); sem conexão vira SemRede', () async {
    final api = ApiKoraHttp(
      MockClient((_) async => http.Response('fora do ar', 503)),
      base,
    );
    await expectLater(
      api.horarios('110'),
      throwsA(isA<ApiException>().having((e) => e.status, 'status', 503)),
    );
    final semRede = ApiKoraHttp(
      MockClient((_) async => throw http.ClientException('Failed host lookup')),
      base,
    );
    await expectLater(semRede.horarios('110'), throwsA(isA<SemRede>()));
  });

  test('demora além do limite vira ApiException(408), que o envio trata como passageira', () async {
    final api = ApiKoraHttp(
      MockClient((_) => Completer<http.Response>().future),
      base,
      limite: const Duration(milliseconds: 20),
    );
    await expectLater(
      api.horarios('110'),
      throwsA(isA<ApiException>().having((e) => e.status, 'status', 408)),
    );
  });

  test(
    'envio manda a chave de idempotência no cabeçalho e o corpo em JSON',
    () async {
      late http.Request pedida;
      final api = ApiKoraHttp(
        MockClient((r) async {
          pedida = r;
          return json({'protocolo': 'P-101'}, 201);
        }),
        base,
      );
      final protocolo = await api.enviarPedido(
        const Pedido('42', 2250),
        chave: 'pedido-42',
      );
      expect(protocolo, 'P-101');
      expect(pedida.method, 'POST');
      expect(pedida.headers['idempotency-key'], 'pedido-42');
      expect(jsonDecode(pedida.body), {'id': '42', 'totalCentavos': 2250});
    },
  );
}
