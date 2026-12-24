import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/app.dart';
import 'package:kora_servicos/dados/api_kora.dart';
import 'package:kora_servicos/dados/modelos.dart';
import 'package:kora_servicos/telas/contador_produto.dart';
import 'package:kora_servicos/telas/horarios.dart';
import 'package:material_ui/material_ui.dart';

import 'dubles.dart';

void main() {
  testWidgets('início mostra os quatro serviços', (tester) async {
    await tester.pumpWidget(KoraApp(api: ApiFalsa()));
    for (final s in ['Padaria', 'Farmácia', 'Ônibus 110', 'Posto de saúde']) {
      expect(find.text(s), findsOneWidget);
    }
  });

  testWidgets('início cabe em 320 px com letra a 200%', (tester) async {
    tester.view.physicalSize = const Size(320, 640);
    tester.view.devicePixelRatio = 1;
    tester.platformDispatcher.textScaleFactorTestValue = 2;
    addTearDown(tester.view.reset);
    addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
    await tester.pumpWidget(KoraApp(api: ApiFalsa()));
    expect(
      MediaQuery.textScalerOf(tester.element(find.text('Padaria'))).scale(10),
      20,
    );
    expect(
      tester.takeException(),
      isNull,
    ); // um RenderFlex que estoura vira exceção aqui
  });

  testWidgets('horários: carregando, falha e Tentar de novo', (tester) async {
    final api = ApiFalsa(
      horariosRespostas: [
        const ApiException(503),
        [saida(7, 40)],
      ],
    );
    await tester.pumpWidget(MaterialApp(home: HorariosTela(api: api)));
    expect(find.bySemanticsLabel('Carregando horários'), findsOneWidget);
    await tester.pump();
    expect(find.text('Tentar de novo'), findsOneWidget);
    await tester.tap(find.text('Tentar de novo'));
    await tester.pump();
    await tester.pump();
    expect(find.text('Saída às 07:40'), findsOneWidget);
    expect(api.chamadasHorarios, 2);
  });

  testWidgets(
    'contador: tirar fica desativado no zero e o rótulo diz o produto',
    (tester) async {
      var q = 0;
      const pao = Produto(id: 'pao', nome: 'Pão francês', precoCentavos: 750);
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: StatefulBuilder(
              builder: (context, setState) => ContadorProduto(
                produto: pao,
                quantidade: q,
                aoMudar: (n) => setState(() => q = n),
              ),
            ),
          ),
        ),
      );
      final tirar = tester.widget<IconButton>(
        find.widgetWithIcon(IconButton, Icons.remove),
      );
      expect(tirar.onPressed, isNull);
      await tester.tap(find.byTooltip('Adicionar Pão francês'));
      await tester.pump();
      expect(find.text('1 no carrinho · R\$ 7,50'), findsOneWidget);
    },
  );
}
