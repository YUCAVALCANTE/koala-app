// Passo da trilha: SharedPreferencesAsync com o armazenamento falso oficial, e a migração da versão 1 para a 2.
import 'package:flutter_test/flutter_test.dart';
import 'package:kora_servicos/dados/preferencias.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:shared_preferences_platform_interface/in_memory_shared_preferences_async.dart';
import 'package:shared_preferences_platform_interface/shared_preferences_async_platform_interface.dart';

void main() {
  late SharedPreferencesAsync prefs;
  setUp(() {
    SharedPreferencesAsyncPlatform.instance =
        InMemorySharedPreferencesAsync.empty();
    prefs = SharedPreferencesAsync();
  });

  test(
    'quem tinha um favorito na versão 1 continua com ele na versão 2',
    () async {
      await prefs.setString('favorito', 'padaria');
      final p = PreferenciasKora(prefs);
      await p.migrar();
      expect(await p.favoritos(), ['padaria']);
      expect(await prefs.getString('favorito'), isNull);
      expect(await p.versao(), 2);
    },
  );

  test('migrar duas vezes não duplica nada', () async {
    await prefs.setString('favorito', 'farmacia');
    final p = PreferenciasKora(prefs);
    await p.migrar();
    await p.migrar();
    expect(await p.favoritos(), ['farmacia']);
  });

  test('instalação nova começa sem favoritos, na versão atual', () async {
    final p = PreferenciasKora(prefs);
    await p.migrar();
    expect(await p.favoritos(), isEmpty);
    expect(await p.versao(), PreferenciasKora.versaoAtual);
  });

  test(
    'dados de uma versão mais nova (a pessoa voltou de versão) não são mexidos',
    () async {
      await prefs.setInt('esquema', 3);
      await prefs.setStringList('favoritos', ['onibus']);
      await PreferenciasKora(prefs).migrar();
      expect(await prefs.getInt('esquema'), 3);
      expect(await prefs.getStringList('favoritos'), ['onibus']);
    },
  );

  test('alternar favorito põe e tira', () async {
    final p = PreferenciasKora(prefs);
    await p.alternarFavorito('posto');
    expect(await p.favoritos(), ['posto']);
    await p.alternarFavorito('posto');
    expect(await p.favoritos(), isEmpty);
  });
}
