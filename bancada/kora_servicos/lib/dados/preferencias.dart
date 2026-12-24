// Preferências do app com SharedPreferencesAsync (a API nova: sem cache que fica velho, cada leitura vai ao disco).
// O esquema tem versão. Na versão 1 o app guardava UM serviço favorito ('favorito'); na 2 guarda uma lista
// ('favoritos'). migrar() leva quem atualizou o app da 1 para a 2 sem perder o favorito, e pode rodar de novo sem estragar.
// Quem vem da API antiga (SharedPreferences.getInstance) precisa, antes, de
// migrateLegacySharedPreferencesToSharedPreferencesAsyncIfNecessary (o armazenamento novo não lê o antigo no Android).
import 'package:shared_preferences/shared_preferences.dart';

class PreferenciasKora {
  PreferenciasKora(this._prefs);

  final SharedPreferencesAsync _prefs;

  static const versaoAtual = 2;
  static const _chaveEsquema = 'esquema';

  Future<int> versao() async => await _prefs.getInt(_chaveEsquema) ?? 1;

  Future<void> migrar() async {
    var v = await versao();
    if (v > versaoAtual) {
      // app mais velho lendo dados de um app mais novo (voltou de versão): não mexe em nada
      return;
    }
    if (v < 2) {
      final antigo = await _prefs.getString('favorito');
      final atuais =
          await _prefs.getStringList('favoritos') ?? const <String>[];
      final lista = [
        ...atuais,
        if (antigo != null && antigo.isNotEmpty && !atuais.contains(antigo))
          antigo,
      ];
      await _prefs.setStringList('favoritos', lista);
      await _prefs.remove('favorito');
      v = 2;
    }
    await _prefs.setInt(_chaveEsquema, v);
  }

  Future<List<String>> favoritos() async =>
      await _prefs.getStringList('favoritos') ?? const [];

  Future<void> alternarFavorito(String servico) async {
    final atuais = await favoritos();
    await _prefs.setStringList(
      'favoritos',
      atuais.contains(servico)
          ? [
              for (final s in atuais)
                if (s != servico) s,
            ]
          : [...atuais, servico],
    );
  }
}
