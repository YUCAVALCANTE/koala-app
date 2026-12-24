import 'package:http/http.dart' as http;
import 'package:material_ui/material_ui.dart';

import 'app.dart';
import 'config.dart';
import 'dados/api_kora.dart';
import 'dados/api_kora_http.dart';

// flutter run                                         -> modo demonstração (API falsa, sem rede)
// flutter run --dart-define-from-file=config/dev.json -> API de desenvolvimento
// flutter build appbundle --dart-define-from-file=config/prod.json -> produção
void main() {
  final config = Config.doBuild();
  final ApiKora api = config.demonstracao
      ? ApiKoraDemo()
      : ApiKoraHttp(http.Client(), config.apiUrl);
  runApp(KoraApp(api: api));
}
