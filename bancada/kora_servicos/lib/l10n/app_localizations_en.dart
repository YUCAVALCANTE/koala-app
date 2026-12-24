// ignore: unused_import
import 'package:intl/intl.dart' as intl;

import 'app_localizations.dart';

// ignore_for_file: type=lint

/// The translations for English (`en`).
class AppLocalizationsEn extends AppLocalizations {
  AppLocalizationsEn([String locale = 'en']) : super(locale);

  @override
  String get tituloApp => 'Kora services';

  @override
  String get saudacao => 'Good morning! What do you need today?';

  @override
  String get abaInicio => 'Home';

  @override
  String get abaPedidos => 'Orders';

  @override
  String pedidosAbertos(int n) {
    String _temp0 = intl.Intl.pluralLogic(
      n,
      locale: localeName,
      other: '$n open orders',
      one: '1 open order',
      zero: 'No open orders',
    );
    return '$_temp0';
  }

  @override
  String pedidoTitulo(String id) {
    return 'Order $id';
  }

  @override
  String get pedidoNaoEncontrado =>
      'We couldn\'t find that order. Check the link.';
}
