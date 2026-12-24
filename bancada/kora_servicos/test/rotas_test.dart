// Passo da trilha: go_router com deep link /pedidos/:id e abas que guardam o estado (StatefulShellRoute).
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:kora_servicos/app.dart';
import 'package:kora_servicos/telas/pedidos.dart';

import 'dubles.dart';

void emPortugues(WidgetTester tester) {
  tester.platformDispatcher.localesTestValue = const [Locale('pt', 'BR')];
  addTearDown(tester.platformDispatcher.clearLocalesTestValue);
}

void main() {
  testWidgets('o link /pedidos/P-101 abre direto o pedido', (tester) async {
    emPortugues(tester);
    await tester.pumpWidget(
      KoraApp(
        api: ApiFalsa(),
        registro: RegistroPedidos(['P-101']),
        inicial: '/pedidos/P-101',
      ),
    );
    await tester.pumpAndSettle();
    expect(find.text('Pedido P-101'), findsWidgets);
  });

  testWidgets('link com id que não existe mostra mensagem, não quebra', (
    tester,
  ) async {
    emPortugues(tester);
    await tester.pumpWidget(
      KoraApp(
        api: ApiFalsa(),
        registro: RegistroPedidos(['P-101']),
        inicial: '/pedidos/..%2Fadmin',
      ),
    );
    await tester.pumpAndSettle();
    expect(
      find.text('Não achamos esse pedido. Confira o link.'),
      findsOneWidget,
    );
  });

  testWidgets('trocar de aba e voltar mantém onde a pessoa estava', (
    tester,
  ) async {
    emPortugues(tester);
    await tester.pumpWidget(
      KoraApp(api: ApiFalsa(), registro: RegistroPedidos(['P-101', 'P-102'])),
    );
    await tester.pumpAndSettle();
    await tester.tap(find.text('Pedidos'));
    await tester.pumpAndSettle();
    expect(find.text('2 pedidos abertos'), findsOneWidget);
    await tester.tap(find.text('Pedido P-102'));
    await tester.pumpAndSettle();
    expect(find.text('Pedido P-102'), findsWidgets);
    await tester.tap(find.text('Início'));
    await tester.pumpAndSettle();
    expect(find.text('Padaria'), findsOneWidget);
    await tester.tap(find.text('Pedidos'));
    await tester.pumpAndSettle();
    // a aba Pedidos voltou no detalhe do P-102, não na lista
    expect(find.text('Pedido P-102'), findsWidgets);
  });
}
