import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/dados/api_kora.dart';
import 'package:kora_servicos/dados/envio_de_pedidos.dart';
import 'package:kora_servicos/dados/modelos.dart';

import 'dubles.dart';

void main() {
  test('503, 503 e depois certo: mesma chave, espera 1 s e 2 s', () async {
    final api = ApiFalsa(
      envioRespostas: [
        const ApiException(503),
        const ApiException(503),
        'P-882',
      ],
    );
    final relogio = RelogioFalso();
    final r = await EnvioDePedidos(
      api,
      relogio,
    ).enviar(const Pedido('7', 4950));
    expect(r, isA<Enviado>());
    expect(api.chaves.toSet(), {'pedido-7'});
    expect(relogio.esperas, [1, 2]);
  });

  test('422 não repete nem entra na fila', () async {
    final api = ApiFalsa(envioRespostas: [const ApiException(422)]);
    final envio = EnvioDePedidos(api, RelogioFalso());
    expect(await envio.enviar(const Pedido('7', 4950)), isA<Recusado>());
    expect([api.chaves.length, envio.fila.length], [1, 0]);
  });

  test(
    'sem rede vai para a fila uma vez; reenvio para quando a rede cai de novo',
    () async {
      final api = ApiFalsa(
        envioRespostas: [
          const SemRede(),
          const SemRede(),
          const SemRede(),
          'P-1',
          const SemRede(),
        ],
      );
      final envio = EnvioDePedidos(api, RelogioFalso());
      await envio.enviar(const Pedido('1', 900));
      await envio.enviar(const Pedido('1', 900));
      await envio.enviar(const Pedido('2', 1500));
      expect(envio.fila.map((p) => p.id), ['1', '2']);
      expect(await envio.reenviarFila(), 1);
      expect(envio.fila.map((p) => p.id), ['2']);
    },
  );
}
