// Passo da trilha: textos em pt e en com gen-l10n, inclusive o plural (que muda de língua para língua).
import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/l10n/app_localizations_en.dart';
import 'package:kora_servicos/l10n/app_localizations_pt.dart';

void main() {
  test('plural em português', () {
    final t = AppLocalizationsPt();
    expect(t.pedidosAbertos(0), 'Nenhum pedido aberto');
    expect(t.pedidosAbertos(1), '1 pedido aberto');
    expect(t.pedidosAbertos(3), '3 pedidos abertos');
  });

  test('plural em inglês e parâmetro', () {
    final t = AppLocalizationsEn();
    expect(t.pedidosAbertos(1), '1 open order');
    expect(t.pedidosAbertos(2), '2 open orders');
    expect(t.pedidoTitulo('P-7'), 'Order P-7');
  });
}
