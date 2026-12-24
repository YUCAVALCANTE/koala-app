import 'dart:async';

import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/dados/api_kora.dart';
import 'package:kora_servicos/telas/carga.dart';
import 'package:kora_servicos/telas/horarios_view_model.dart';

import 'dubles.dart';

void main() {
  test('Carregando e depois Pronto, em ordem de saída', () async {
    final vm = HorariosViewModel(
      ApiFalsa(
        horariosRespostas: [
          [saida(8, 10), saida(6, 55)],
        ],
      ),
    );
    final log = <String>[];
    vm.addListener(
      () => log.add(vm.estado.runtimeType.toString().split('<').first),
    );
    await vm.carregar();
    expect(log, ['Carregando', 'Pronto']);
    expect((vm.estado as Pronto).dados.first, saida(6, 55));
  });

  test('dois toques chamam a API uma vez', () async {
    final api = ApiFalsa(
      horariosRespostas: [
        [saida(7, 40)],
      ],
    )..trava = Completer<void>();
    final vm = HorariosViewModel(api);
    final a = vm.carregar();
    final b = vm.carregar();
    api.trava!.complete();
    await Future.wait([a, b]);
    expect(api.chamadasHorarios, 1);
  });

  test('falha vira mensagem para o morador, sem código técnico', () async {
    final vm = HorariosViewModel(
      ApiFalsa(horariosRespostas: [const ApiException(503)]),
    );
    await vm.carregar();
    final e = vm.estado;
    expect(e, isA<Falhou<Object?>>());
    expect((e as Falhou).mensagem, isNot(contains('503')));
  });

  test('sair antes da resposta não derruba', () async {
    final api = ApiFalsa(
      horariosRespostas: [
        [saida(7, 40)],
      ],
    )..trava = Completer<void>();
    final vm = HorariosViewModel(api);
    final f = vm.carregar();
    vm.dispose();
    api.trava!.complete();
    await f;
    expect(vm.estado, isA<Carregando<Object?>>());
  });
}
