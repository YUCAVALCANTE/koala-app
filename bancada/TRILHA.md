# Trilha da bancada: do jogo para o seu computador

No Koala.app o código roda num Dart reduzido dentro do navegador. Esta trilha leva o mesmo app de serviços de Kora para o Flutter completo, com pacotes reais (`http`, `go_router`, `shared_preferences`, `intl` e gen-l10n), no seu computador e no seu celular. Cada passo tem um teste que prova que funcionou: o passo só está feito quando o teste passa.

Antes de tudo: instale o Flutter 3.50 ou mais novo, rode `flutter doctor`, copie a pasta `kora_servicos` para fora do repositório do jogo (ou faça um fork) e rode `flutter pub get`. Depois de cada passo:

```bash
dart format lib test && flutter analyze && flutter test
```

## Passo 1 (mundo 1): rodar no aparelho, com flavors

- **O que fazer:** rode o app no emulador ou no celular, primeiro em modo demonstração e depois com o flavor de desenvolvimento. Crie o seu `config/dev.json` com o endereço da sua API.
- **Comandos:** `flutter run` (demonstração, sem rede) e `flutter run --dart-define-from-file=config/dev.json`.
- **Atenção:** tudo o que entra por `--dart-define` fica dentro do app e qualquer pessoa lê. Ali vai só o que é público (endereço, nome); chave secreta fica no servidor.
- **Teste que prova:** `flutter test test/config_test.dart` (os arquivos de flavor são válidos, usam https e não guardam segredo).

## Passo 2 (mundos 2 e 4): a tela inicial que cabe em qualquer celular

- **O que fazer:** troque `lib/telas/inicio.dart` pela sua tela da tarefa 6 do projeto final.
- **Teste que prova:** `flutter test test/telas_test.dart` (inclui 320 px com letra a 200% e os rótulos para leitor de tela).

## Passo 3 (mundo 3): modelos e dinheiro em centavos

- **O que fazer:** troque `lib/dados/modelos.dart` e `lib/dominio/carrinho.dart` pelas suas versões das tarefas 1 e 2.
- **Teste que prova:** `flutter test test/modelos_test.dart test/carrinho_test.dart`.

## Passo 4 (mundos 4 e 5): ViewModel e testes de widget de verdade

- **O que fazer:** troque `lib/telas/horarios_view_model.dart` pela sua ViewModel (tarefa 3). Aqui ela estende o `ChangeNotifier` de verdade e a tela redesenha com `ListenableBuilder`. Depois, escreva em `test/` os seus `testWidgets` da tarefa 7 e rode.
- **Teste que prova:** `flutter test test/horarios_view_model_test.dart test/telas_test.dart`.

## Passo 5 (mundo 6): go_router, abas e deep link

- **O que fazer:** leia `lib/rotas.dart`: duas abas com `StatefulShellRoute.indexedStack` (cada uma guarda onde a pessoa estava) e o link `/pedidos/:id`. Para o link abrir o app pelo navegador, configure:
  - Android: `intent-filter` com `android:autoVerify="true"` para `https://seu.dominio/pedidos` no `AndroidManifest.xml`, e o arquivo `/.well-known/assetlinks.json` no seu site com a impressão SHA-256 da chave de assinatura do Play.
  - iOS: a capacidade Associated Domains (`applinks:seu.dominio`) no Xcode e o arquivo `apple-app-site-association` no site.
  - Teste no aparelho: `adb shell am start -a android.intent.action.VIEW -d "https://seu.dominio/pedidos/P-101"`.
- **Teste que prova:** `flutter test test/rotas_test.dart` (o link abre o pedido, id estranho mostra mensagem, trocar de aba não perde o lugar).

## Passo 6 (mundo 7): formulário do posto

- **O que fazer:** troque `lib/dominio/cadastro.dart` pela sua validação de CPF e telefone (tarefa 5); a tela `lib/telas/cadastro.dart` usa `Form`, `TextFormField` com `AutovalidateMode.onUnfocus` e a máscara como `TextInputFormatter`.
- **Teste que prova:** `flutter test test/cadastro_test.dart`.

## Passo 7 (mundo 8): preferências com migração

- **O que fazer:** leia `lib/dados/preferencias.dart`: `SharedPreferencesAsync` com versão de esquema. A versão 1 guardava um favorito; a 2 guarda uma lista. Crie a versão 3 (por exemplo, guardar também a ordem dos serviços) com um passo de migração novo e um teste novo.
- **Se o seu app já usava a API antiga** (`SharedPreferences.getInstance()`): rode antes `migrateLegacySharedPreferencesToSharedPreferencesAsyncIfNecessary`, porque no Android o armazenamento novo não lê o antigo.
- **Teste que prova:** `flutter test test/preferencias_test.dart` (com o armazenamento falso oficial, `InMemorySharedPreferencesAsync`).

## Passo 8 (mundo 9): a API de verdade com `http`

- **O que fazer:** leia `lib/dados/api_kora_http.dart`: fora de 2xx vira `ApiException`, sem conexão vira `SemRede`, demora vira `ApiException(408)` (o `.timeout()` só para de esperar, não cancela) e JSON fora do formato é recusado no modelo. Troque `lib/dados/envio_de_pedidos.dart` pela sua tarefa 4: a chave de idempotência vai no cabeçalho `idempotency-key`.
- **Teste que prova:** `flutter test test/api_kora_http_test.dart test/envio_de_pedidos_test.dart` (com o `MockClient` do próprio `package:http`, sem rede).

## Passo 9 (mundo 11): português e inglês

- **O que fazer:** os textos ficam em `lib/l10n/app_pt.arb` e `app_en.arb`; o `flutter pub get` (ou `flutter gen-l10n`) gera `AppLocalizations`. Acrescente um texto novo com plural, gere de novo e use na tela. Mude o idioma do celular e confira.
- **Teste que prova:** `flutter test test/l10n_test.dart` (o plural muda de língua para língua; por isso ele mora no ARB, não num `if`).

## Passo 10 (mundo 12): CI e AAB assinado

- **O que fazer:** copie `.github/workflows/ci.yml` para o seu repositório. Em todo PR ele roda formatação, análise e testes com o Flutter fixo em 3.50.4. Crie a chave de envio (veja o README), guarde-a em base64 nos segredos `KEYSTORE_BASE64`, `KEYSTORE_SENHA`, `CHAVE_ALIAS` e `CHAVE_SENHA`, e crie uma tag `v1.0.0`: o CI gera o AAB de produção, ofuscado, com os símbolos ao lado. Envie o AAB para o teste interno do Play Console.
- **O que prova:** o job `aab` verde na tag e o app instalado pelo link do teste interno.
