// Configuração por flavor, lida no build: flutter run --dart-define-from-file=config/dev.json
// Atenção: tudo o que entra por --dart-define fica dentro do app e pode ser lido por quem baixar o APK.
// Aqui só vai o que é público (endereço da API, nome); chave secreta fica no servidor, nunca no app.

class Config {
  const Config({
    required this.flavor,
    required this.apiUrl,
    required this.nomeApp,
  });

  final String flavor;
  final Uri apiUrl;
  final String nomeApp;

  bool get demonstracao => flavor == 'demo';

  /// Lê os valores do build. Sem --dart-define-from-file, cai no modo de demonstração (API falsa, sem rede).
  factory Config.doBuild() => Config.de(
    flavor: const String.fromEnvironment('FLAVOR', defaultValue: 'demo'),
    apiUrl: const String.fromEnvironment('API_URL'),
    nomeApp: const String.fromEnvironment(
      'NOME_APP',
      defaultValue: 'Serviços de Kora',
    ),
  );

  /// Confere a configuração e recusa o que daria problema em produção.
  factory Config.de({
    required String flavor,
    required String apiUrl,
    required String nomeApp,
  }) {
    if (!const {'demo', 'dev', 'prod'}.contains(flavor)) {
      throw ArgumentError.value(flavor, 'FLAVOR', 'use demo, dev ou prod');
    }
    if (flavor == 'demo') {
      return Config(flavor: flavor, apiUrl: Uri(), nomeApp: nomeApp);
    }
    final uri = Uri.tryParse(apiUrl);
    if (uri == null || uri.scheme != 'https' || uri.host.isEmpty) {
      throw ArgumentError.value(
        apiUrl,
        'API_URL',
        'precisa ser https com endereço',
      );
    }
    // termina com / para que resolve('lojas/...') junte o caminho em vez de trocar o último pedaço
    final base = uri.path.endsWith('/')
        ? uri
        : uri.replace(path: '${uri.path}/');
    return Config(flavor: flavor, apiUrl: base, nomeApp: nomeApp);
  }
}
