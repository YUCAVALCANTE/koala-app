# Serviços de Kora (bancada do Koala.app)

O app de serviços da vila de Kora, de verdade, em Flutter: padaria, farmácia, horários do ônibus 110 e cadastro do posto de saúde. É o mesmo app que você monta peça por peça no projeto final do Koala.app, agora para rodar no seu computador e no seu celular.

O código já vem completo e testado. A ideia é você trocar cada peça pela sua versão (a que escreveu no jogo), rodar os testes e ver o app funcionar.

## 1. Preparar o computador

1. Instale o Flutter (canal stable, 3.50 ou mais novo): https://docs.flutter.dev/get-started/install
2. Rode `flutter doctor` e resolva o que aparecer com ✗. Para Android você precisa do Android Studio (SDK e um emulador) ou de um celular com a depuração USB ligada. Para iPhone, de um Mac com Xcode.
3. Copie esta pasta (`bancada/kora_servicos`) para fora do repositório do jogo, ou faça um fork do repositório.

## 2. Rodar

```bash
cd kora_servicos
flutter pub get          # baixa as dependências do pubspec.yaml
flutter run              # escolhe o emulador ou o celular conectado
```

Com o app aberto: `r` no terminal faz hot reload (mantém o estado), `R` faz hot restart (volta ao começo). Para medir desempenho, use `flutter run --profile` e abra o DevTools.

Sem flavor, o app usa a `ApiKoraDemo` (em `lib/dados/api_kora.dart`), que responde com dados da vila depois de um atraso, como uma rede lenta. Com `flutter run --dart-define-from-file=config/dev.json`, ele usa a `ApiKoraHttp` (`lib/dados/api_kora_http.dart`, com o pacote `http`) no endereço do arquivo.

**Trilha passo a passo:** o arquivo [`../TRILHA.md`](../TRILHA.md) leva você pelos pacotes reais (http, go_router, shared_preferences, gen-l10n), na ordem dos mundos do jogo, cada passo com o teste que prova.

## 3. Conferir antes de cada mudança

```bash
dart format lib test     # formata do jeito que o CI espera
flutter analyze          # precisa dar "No issues found!"
flutter test             # testes de unidade e de widget
```

## 4. Onde cada tarefa do projeto final entra

| Tarefa do jogo | Arquivo | Teste que confere |
|---|---|---|
| 1. Modelos que recusam JSON ruim | `lib/dados/modelos.dart` | `test/modelos_test.dart` |
| 2. Carrinho e regras de preço | `lib/dominio/carrinho.dart` | `test/carrinho_test.dart` |
| 3. ViewModel da tela de horários | `lib/telas/horarios_view_model.dart` (aqui ela estende o `ChangeNotifier` de verdade) | `test/horarios_view_model_test.dart` |
| 4. Pedido que não duplica nem se perde | `lib/dados/envio_de_pedidos.dart` | `test/envio_de_pedidos_test.dart` |
| 5. Cadastro do posto | `lib/dominio/cadastro.dart` (com o `MascaraTelefoneFormatter`) | `test/cadastro_test.dart` |
| 6. Tela inicial | `lib/telas/inicio.dart` | `test/telas_test.dart` (inclui 320 px com letra a 200%) |
| 7. Testes que pegam defeitos | `test/telas_test.dart` | escreva os seus ao lado |

No jogo, o código roda num Dart reduzido dentro do navegador. Aqui é o Flutter completo: o `Notificador` vira `ChangeNotifier`, o `ListenableBuilder` redesenha a tela e o `flutter_test` roda os seus `testWidgets` de verdade.

## 5. Gerar o pacote assinado para o Google Play (AAB)

1. Crie a chave de envio uma vez e guarde em lugar seguro (sem ela você não atualiza o app):

   ```bash
   keytool -genkey -v -keystore ~/upload-keystore.jks -keyalg RSA -keysize 2048 -validity 10000 -alias upload
   ```

2. Crie `android/key.properties` (já está no `.gitignore`, nunca vai para o git):

   ```properties
   storePassword=<senha do keystore>
   keyPassword=<senha da chave>
   keyAlias=upload
   storeFile=/caminho/para/upload-keystore.jks
   ```

3. Suba o número do build em `pubspec.yaml` (`version: 1.0.0+2`) e gere:

   ```bash
   flutter build appbundle --release --dart-define-from-file=config/prod.json --obfuscate --split-debug-info=build/simbolos
   ```

   O arquivo sai em `build/app/outputs/bundle/release/app-release.aab`. Guarde a pasta `build/simbolos`: sem ela os relatórios de falha ficam ilegíveis.

4. No Play Console, ative a Assinatura de apps do Google Play e envie o AAB para o teste interno. Conta pessoal nova precisa de um teste fechado com 12 testadores por 14 dias antes da produção.

Para iPhone: `flutter build ipa` num Mac, com o certificado e o perfil de distribuição configurados no Xcode, e envio pelo TestFlight.

## 6. CI

`.github/workflows/ci.yml` é um exemplo para o seu repositório: em todo PR roda formatação, análise e testes com a versão do Flutter fixada; o AAB assinado só é gerado quando você cria uma tag `v1.2.3`, com o keystore guardado nos segredos do repositório (`KEYSTORE_BASE64`, `KEYSTORE_SENHA`, `CHAVE_ALIAS`, `CHAVE_SENHA`).

## Licença

Código aberto, como o resto do Koala.app. Veja a licença na raiz do repositório.
