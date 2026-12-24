import 'package:material_ui/material_ui.dart';

import 'app.dart';
import 'dados/api_kora.dart';

void main() {
  // No app de verdade, troque a ApiKoraDemo pela implementação HTTP (veja o README).
  runApp(KoraApp(api: ApiKoraDemo()));
}
