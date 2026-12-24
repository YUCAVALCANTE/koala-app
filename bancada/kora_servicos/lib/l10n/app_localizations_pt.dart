// ignore: unused_import
import 'package:intl/intl.dart' as intl;

import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for Portuguese (`pt`).
class AppLocalizationsPt extends AppLocalizations {
  AppLocalizationsPt([String locale = 'pt']) : super(locale);

  @override
  String get tituloApp => 'Serviços de Kora';

  @override
  String get saudacao => 'Bom dia! O que você precisa hoje?';

  @override
  String get abaInicio => 'Início';

  @override
  String get abaPedidos => 'Pedidos';

  @override
  String pedidosAbertos(int n) {
    String _temp0 = intl.Intl.pluralLogic(
      n,
      locale: localeName,
      other: '$n pedidos abertos',
      one: '1 pedido aberto',
      zero: 'Nenhum pedido aberto',
    );
    return '$_temp0';
  }

  @override
  String pedidoTitulo(String id) {
    return 'Pedido $id';
  }

  @override
  String get pedidoNaoEncontrado => 'Não achamos esse pedido. Confira o link.';
}
