// Passo da trilha: flavors com --dart-define-from-file. A configuração é conferida e não aceita endereço inseguro.
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/config.dart';

void main() {
  test('dev e prod dos arquivos de exemplo são válidos e usam https', () {
    for (final arquivo in ['config/dev.json', 'config/prod.json']) {
      final j =
          jsonDecode(File(arquivo).readAsStringSync()) as Map<String, Object?>;
      final c = Config.de(
        flavor: j['FLAVOR']! as String,
        apiUrl: j['API_URL']! as String,
        nomeApp: j['NOME_APP']! as String,
      );
      expect(c.apiUrl.scheme, 'https');
      expect(c.apiUrl.path, endsWith('/'));
    }
  });

  test('os arquivos de flavor não guardam segredo', () {
    for (final arquivo in ['config/dev.json', 'config/prod.json']) {
      final chaves = (jsonDecode(
        File(arquivo).readAsStringSync(),
      ) as Map<String, Object?>).keys.join(' ').toLowerCase();
      expect(
        chaves,
        isNot(matches(RegExp('secret|segredo|senha|password|token|key'))),
      );
    }
  });

  test('recusa http e flavor desconhecido; demo não precisa de endereço', () {
    expect(
      () => Config.de(
        flavor: 'prod',
        apiUrl: 'http://api.kora.example',
        nomeApp: 'x',
      ),
      throwsArgumentError,
    );
    expect(
      () =>
          Config.de(flavor: 'teste', apiUrl: 'https://a.example', nomeApp: 'x'),
      throwsArgumentError,
    );
    expect(
      Config.de(flavor: 'demo', apiUrl: '', nomeApp: 'x').demonstracao,
      isTrue,
    );
  });
}
