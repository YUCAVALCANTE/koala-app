import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/dados/modelos.dart';

void main() {
  const pao = {'id': 'p1', 'nome': 'Pão de queijo', 'precoCentavos': 750};

  test('JSON válido vira Produto', () {
    expect(Produto.fromJson(pao).precoCentavos, 750);
  });

  test('recusa preço em reais, negativo, campo faltando e nome vazio', () {
    for (final ruim in <Map<String, Object?>>[
      {'id': 'p1', 'nome': 'Pão', 'precoCentavos': 7.5},
      {'id': 'p1', 'nome': 'Pão', 'precoCentavos': -100},
      {'id': 'p1', 'precoCentavos': 750},
      {'id': 'p1', 'nome': '   ', 'precoCentavos': 750},
    ]) {
      expect(
        () => Produto.fromJson(ruim),
        throwsFormatException,
        reason: '$ruim',
      );
    }
  });

  test('copyWith e igualdade', () {
    final p = Produto.fromJson(pao);
    expect(p.copyWith(precoCentavos: 800).precoCentavos, 800);
    expect({p, Produto.fromJson(pao)}.length, 1);
    expect(p == p.copyWith(precoCentavos: 1), isFalse);
  });

  test('Horario lê ISO 8601 e recusa texto livre', () {
    final h = Horario.fromJson({
      'linha': '110',
      'saida': '2026-12-23T07:40:00',
    });
    expect([h.saida.hour, h.saida.minute], [7, 40]);
    expect(
      () => Horario.fromJson({'linha': '110', 'saida': 'amanhã cedo'}),
      throwsFormatException,
    );
    expect(
      () => Horario.fromJson({'linha': 110, 'saida': '2026-12-23T07:40:00'}),
      throwsFormatException,
    );
  });
}
