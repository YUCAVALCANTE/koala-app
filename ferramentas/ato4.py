"""Ato 4 · Entregar: mundos 10 (Permissions), 11 (Inclusive) e 12 (Release). O projeto final fica em projeto_final.py.
Código de exemplo para Flutter 3.50 e Dart 3.14 (dezembro de 2026): o Material vem de package:material_ui."""
from conteudo import *

M = []

# ======================= Mundo 10 · Permissions =======================

COD_PERMISSAO = """Future<void> enviarReceita(BuildContext context) async {
  var status = await Permission.camera.status;
  if (status.isDenied) {
    status = await Permission.camera.request();
  }
  if (status.isGranted) {
    await abrirCamera();
  } else if (status.isPermanentlyDenied) {
    await Permission.camera.request();
  } else if (context.mounted) {
    avisar(context, 'Sem câmera? Escolha uma foto da galeria.');
  }
}"""

COD_EXPLICA_INI = """import 'package:material_ui/material_ui.dart';

class EnviarReceita extends StatefulWidget {
  const EnviarReceita({super.key});
  @override
  State<EnviarReceita> createState() => _EnviarReceitaState();
}

class _EnviarReceitaState extends State<EnviarReceita> {
  String etapa = 'inicio'; // 'inicio', 'explica', 'camera' ou 'galeria'

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Farmácia de Kora')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            if (etapa == 'inicio')
              FilledButton(
                onPressed: () => setState(() => etapa = 'camera'),
                child: const Text('Enviar receita'),
              ),
            if (etapa == 'camera') const Text('Abrindo a câmera...'),
            if (etapa == 'galeria') const Text('Escolha a foto da receita na galeria.'),
          ],
        ),
      ),
    );
  }
}"""

COD_EXPLICA_SOL = COD_EXPLICA_INI.replace("""            if (etapa == 'inicio')
              FilledButton(
                onPressed: () => setState(() => etapa = 'camera'),
                child: const Text('Enviar receita'),
              ),""", """            if (etapa == 'inicio')
              FilledButton(
                onPressed: () => setState(() => etapa = 'explica'),
                child: const Text('Enviar receita'),
              ),
            if (etapa == 'explica') ...[
              const Text('Usamos a câmera só para fotografar a sua receita. A foto vai apenas para a farmácia.'),
              const SizedBox(height: 16),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  FilledButton(
                    onPressed: () => setState(() => etapa = 'camera'),
                    child: const Text('Continuar'),
                  ),
                  TextButton(
                    onPressed: () => setState(() => etapa = 'galeria'),
                    child: const Text('Agora não'),
                  ),
                ],
              ),
            ],""")
assert COD_EXPLICA_SOL != COD_EXPLICA_INI

COD_PODFILE = """post_install do |installer|
  installer.pods_project.targets.each do |target|
    flutter_additional_ios_build_settings(target)
    target.build_configurations.each do |config|
      config.build_settings['GCC_PREPROCESSOR_DEFINITIONS'] ||= [
        '$(inherited)',
        'PERMISSION_CAMERA=0',
        'PERMISSION_PHOTOS=0',
        'PERMISSION_LOCATION_WHENINUSE=1',
      ]
    end
  end
end"""

COD_PLIST = """<key>NSCameraUsageDescription</key>
<string>Camera</string>"""

PRE_FLUXO = """enum Estado { naoPerguntado, concedida, negada, negadaPermanente, restrita }

abstract interface class Permissoes {
  Future<Estado> status();       // só lê, não mostra nada
  Future<Estado> pedir();        // mostra a caixa do sistema
  Future<bool> explicar();       // a tela do app; true = a pessoa tocou em Continuar
  Future<void> abrirAjustes();   // abre a página do app nos Ajustes
}

// dublê usado pelos testes: registra cada chamada
class Falso implements Permissoes {
  Estado atual;
  final bool continua;
  final Estado caixa;
  final registro = <String>[];
  Falso(this.atual, {this.continua = true, this.caixa = Estado.concedida});
  Future<Estado> status() async { registro.add('status'); return atual; }
  Future<Estado> pedir() async { registro.add('pedir'); atual = caixa; return atual; }
  Future<bool> explicar() async { registro.add('explicar'); return continua; }
  Future<void> abrirAjustes() async { registro.add('ajustes'); }
}

Future<String> roteiro(Falso f) async {
  final r = await enviarReceita(f);
  return '$r: ${f.registro.join(', ')}';
}"""

COD_FLUXO_INI = """/// Devolve 'camera', 'galeria' ou 'ajustes'.
Future<String> enviarReceita(Permissoes p) async {
  final s = await p.pedir();
  return s == Estado.concedida ? 'camera' : 'galeria';
}"""

COD_FLUXO_SOL = COD_FLUXO_INI.replace("""Future<String> enviarReceita(Permissoes p) async {
  final s = await p.pedir();
  return s == Estado.concedida ? 'camera' : 'galeria';
}""", """Future<String> enviarReceita(Permissoes p) async {
  final s = await p.status();
  if (s == Estado.concedida) return 'camera';
  if (s == Estado.restrita) return 'galeria';
  if (s == Estado.negadaPermanente) {
    await p.abrirAjustes();
    return 'ajustes';
  }
  // naoPerguntado ou negada uma vez: explica antes de a caixa aparecer
  if (!await p.explicar()) return 'galeria';
  final r = await p.pedir();
  return r == Estado.concedida ? 'camera' : 'galeria';
}""")
assert COD_FLUXO_SOL != COD_FLUXO_INI

M.append(missao("m10a", 10, L("A câmera que ninguém deixou usar", "The camera nobody allowed"), "koala",
  L("O Pipo terminou o app da farmácia de Kora. Ao abrir, ele pede câmera, fotos e localização de uma vez. A Dona Lurdes tocou em **Não permitir** duas vezes, sem entender para quê, e agora o botão **Enviar receita** não faz nada: nem câmera, nem aviso. A farmacêutica já recebeu três reclamações.",
    "Pipo has finished the Kora pharmacy app. On launch, it asks for camera, photos and location all at once. Dona Lurdes tapped **Don't allow** twice, without understanding why, and now the **Send prescription** button does nothing: no camera, no message. The pharmacist has already had three complaints."),
  L("Antes de tudo, pergunte se você precisa da permissão. Para **tirar uma foto**, o `image_picker` com `ImageSource.camera` abre o **app de câmera do sistema** por um intent, e no Android isso **não precisa da permissão CAMERA**; pior, se o manifesto **declarar** CAMERA (às vezes um pacote declara por você), o intent passa a exigir a permissão concedida e falha sem ela. A permissão só entra quando a câmera roda **dentro do app**, como no pacote `camera` (a farmácia de Kora usa uma moldura para alinhar a receita) ou num leitor de código. Câmera, localização e microfone são **permissões em tempo de execução**: o app precisa **declarar** cada uma (no AndroidManifest.xml e, no iOS, com uma frase de uso no Info.plist) e **pedir** na hora, pela caixa do sistema. O sistema guarda a resposta. No Android 11 ou mais novo, depois de **duas recusas** a caixa não aparece mais: a permissão fica **negada permanentemente** e só os Ajustes do aparelho mudam isso. No iOS, a caixa aparece **uma única vez**. E no iOS o pacote **permission_handler** só compila as permissões que você habilita: com CocoaPods, uma macro por permissão no Podfile (`PERMISSION_CAMERA=1`); com Swift Package Manager (Flutter 3.44 ou mais novo), o próprio pacote lê as chaves de uso do Info.plist para decidir. Esqueceu? O `request()` volta negado **sem mostrar caixa nenhuma**, um defeito clássico que só aparece no iPhone. Por isso a ordem importa: pedir **no momento do uso**, **explicar antes** com uma tela do próprio app, pedir **só o necessário** e ter um **plano B** para quem nega.",
    "First of all, ask whether you need the permission at all. To **take a photo**, `image_picker` with `ImageSource.camera` opens the **system camera app** through an intent, and on Android that **doesn't need the CAMERA permission**; worse, if the manifest **declares** CAMERA (sometimes a package declares it for you), the intent then requires the permission to be granted and fails without it. The permission only comes in when the camera runs **inside the app**, as with the `camera` package (the Kora pharmacy uses a frame to line up the prescription) or a code scanner. Camera, location and microphone are **runtime permissions**: the app must **declare** each one (in AndroidManifest.xml and, on iOS, with a usage sentence in Info.plist) and **request** it at the moment, through the system dialog. The system remembers the answer. On Android 11 or newer, after **two refusals** the dialog stops appearing: the permission becomes **permanently denied** and only the device Settings can change it. On iOS, the dialog appears **only once**. And on iOS the **permission_handler** package only compiles the permissions you enable: with CocoaPods, one macro per permission in the Podfile (`PERMISSION_CAMERA=1`); with Swift Package Manager (Flutter 3.44 or newer), the package itself reads the Info.plist usage keys to decide. Forgot it? `request()` comes back denied **without showing any dialog**, a classic bug that only shows up on iPhone. That is why order matters: ask **at the moment of use**, **explain first** with a screen of your own, ask **only for what you need** and have a **plan B** for people who refuse."),
  [termo(L("Permissão em tempo de execução", "Runtime permission"), L("Acesso sensível que a pessoa concede ou nega na hora, por uma caixa do sistema.", "Sensitive access the person grants or denies on the spot, through a system dialog.")),
   termo(L("Negada permanentemente", "Permanently denied"), L("O sistema não mostra mais a caixa; só os Ajustes do aparelho reabrem o acesso.", "The system no longer shows the dialog; only the device Settings can reopen access.")),
   termo(L("Justificativa", "Rationale"), L("Tela do próprio app que explica para que serve o acesso, antes da caixa do sistema.", "A screen of your own app that explains what the access is for, before the system dialog."))],
  [escolha(L("A padaria só quer que a pessoa fotografe o bolo encomendado, com `picker.pickImage(source: ImageSource.camera)`. O que vai no AndroidManifest.xml?", "The bakery only wants people to photograph the cake they ordered, with `picker.pickImage(source: ImageSource.camera)`. What goes in AndroidManifest.xml?"),
     [(L("Nenhuma permissão de câmera: quem fotografa é o próprio app de câmera do sistema", "No camera permission at all: the system camera app takes the photo"), True, L("Isso: o intent de captura não precisa de CAMERA, e declará-la à toa ainda faria o intent exigir a permissão.", "Right: the capture intent doesn't need CAMERA, and declaring it for nothing would even make the intent require the permission.")),
      (L("A permissão CAMERA, pedida com uma explicação antes, no toque em Fotografar", "The CAMERA permission, requested with an explanation first, on tapping Take photo"), False, L("Esse é o fluxo da câmera dentro do app; aqui quem abre a câmera é o sistema.", "That's the flow for a camera inside the app; here the system opens the camera.")),
      (L("A permissão CAMERA e `READ_MEDIA_IMAGES`, para salvar a foto e depois ler o arquivo", "The CAMERA permission plus `READ_MEDIA_IMAGES`, to save the photo and read the file afterwards"), False, L("O image_picker devolve o arquivo da foto direto ao app; nenhuma das duas é necessária.", "image_picker hands the photo file straight to the app; neither one is needed."))],
     L("O **mínimo necessário** começa antes do pedido: se o sistema faz o trabalho (o app de câmera, o seletor de fotos), o app não pede nada. E cuidado com o manifesto: no Android, declarar CAMERA sem precisar faz o intent de captura exigir a permissão. A permissão só se justifica quando a câmera roda **dentro** do app, com o pacote `camera` ou num leitor de código.", "The **minimum needed** starts before the request: if the system does the work (the camera app, the photo picker), the app asks for nothing. And mind the manifest: on Android, declaring CAMERA without needing it makes the capture intent require the permission. The permission is only justified when the camera runs **inside** the app, with the `camera` package or a code scanner."),
     [L("Quem abre a câmera nesse código: o app ou o sistema?", "Who opens the camera in this code: the app or the system?"), L("Pense no que acontece quando o manifesto declara algo que o app não pede.", "Think about what happens when the manifest declares something the app never requests.")]),
   classificar(L("A farmácia usa a câmera **dentro do app** (pacote `camera`, com moldura para a receita). Cada peça da permissão mora num lugar diferente. Onde fica cada uma?", "The pharmacy uses the camera **inside the app** (the `camera` package, with a frame for the prescription). Each piece of the permission lives in a different place. Where does each one go?"),
     [("android", L("AndroidManifest.xml", "AndroidManifest.xml")), ("ios", L("Info.plist (iOS)", "Info.plist (iOS)")), ("dart", L("Código Dart do app", "The app's Dart code"))],
     [(L("`<uses-permission android:name=\"android.permission.CAMERA\"/>`", "`<uses-permission android:name=\"android.permission.CAMERA\"/>`"), "android"),
      (L("`NSCameraUsageDescription` com a frase que a pessoa vai ler na caixa", "`NSCameraUsageDescription` with the sentence the person will read in the dialog"), "ios"),
      (L("`final status = await Permission.camera.request();`", "`final status = await Permission.camera.request();`"), "dart"),
      (L("`if (status.isPermanentlyDenied) await openAppSettings();`", "`if (status.isPermanentlyDenied) await openAppSettings();`"), "dart"),
      (L("`NSLocationWhenInUseUsageDescription` para a localização com o app aberto", "`NSLocationWhenInUseUsageDescription` for location while the app is open"), "ios"),
      (L("`<uses-permission android:name=\"android.permission.ACCESS_COARSE_LOCATION\"/>`", "`<uses-permission android:name=\"android.permission.ACCESS_COARSE_LOCATION\"/>`"), "android")],
     L("Declarar é coisa de cada plataforma: **AndroidManifest.xml** no Android e chaves **NS…UsageDescription** no Info.plist do iOS (sem a frase, o app é encerrado ao tocar na câmera). Pedir e reagir à resposta é **código Dart**, aqui com o pacote permission_handler.", "Declaring belongs to each platform: **AndroidManifest.xml** on Android and **NS…UsageDescription** keys in the iOS Info.plist (without the sentence, the app is killed when it touches the camera). Requesting and reacting to the answer is **Dart code**, here with the permission_handler package."),
     [L("Tags XML com android:name são do Android.", "XML tags with android:name are Android's."), L("Tudo que começa com NS é do iOS.", "Everything starting with NS is iOS's.")]),
   linha(L("A Dona Lurdes já negou duas vezes. Qual linha não adianta nada nessa situação e deveria levar aos Ajustes do aparelho?", "Dona Lurdes has already refused twice. Which line achieves nothing in that situation and should take her to the device Settings instead?"),
     COD_PERMISSAO, 9,
     L("Com **isPermanentlyDenied**, o Android não mostra mais a caixa: chamar `request()` de novo devolve a mesma recusa na hora, em silêncio. Ali o certo é explicar e oferecer `openAppSettings()`, que abre a página do app nos Ajustes.", "With **isPermanentlyDenied**, Android no longer shows the dialog: calling `request()` again returns the same refusal instantly, silently. There the right move is to explain and offer `openAppSettings()`, which opens the app's page in Settings."),
     [L("Procure o ramo que trata a recusa definitiva.", "Look for the branch that handles the final refusal."), L("Pedir de novo, quando o sistema já não pergunta, dá em quê?", "Asking again, when the system no longer asks, leads to what?")],
     porques={4: L("Aqui o pedido faz sentido: a pessoa ainda não decidiu, ou negou só uma vez.", "Here the request makes sense: the person hasn't decided yet, or refused only once."),
              2: L("Ler o status não mostra caixa nenhuma; é o jeito certo de começar.", "Reading the status shows no dialog; it's the right way to start."),
              11: L("Esse é o plano B para a recusa simples; está bem pensado.", "That's the plan B for a simple refusal; it's well thought out.")}),
   tela(L("Monte o botão **Enviar receita** com a explicação **antes** da caixa do sistema. Hoje o toque vai direto para a câmera. Depois do toque, a tela precisa mostrar uma frase do app dizendo **para que** a câmera serve, um botão **Continuar** (só ele leva à câmera) e um **Agora não** (que leva à galeria). Use `setState` para trocar de etapa: o jogo vai tocar em **Enviar receita** e conferir a tela que aparece, também com letra em 200%.",
          "Build the **Send prescription** button with the explanation **before** the system dialog. Right now the tap goes straight to the camera. After the tap, the screen must show a sentence from the app saying **what** the camera is for, a **Continuar** button (only it leads to the camera) and an **Agora não** button (which leads to the gallery). Use `setState` to switch steps: the game will tap **Enviar receita** and check the screen that appears, also with text at 200%."),
     COD_EXPLICA_INI, "EnviarReceita",
     [{"tipo": "textos", "textos": ["câmera só para", "Continuar", "Agora não"]},
      {"tipo": "nao_existe", "filtro": {"w": "Text", "data": "Abrindo a câmera..."}, "rotulo": L("A câmera ainda não abriu: primeiro vem a explicação.", "The camera hasn't opened yet: the explanation comes first.")},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2}],
     COD_EXPLICA_SOL,
     L("A **justificativa** é uma tela do próprio app, e por isso pode ter o seu tom, o seu motivo e um **Agora não** que não queima a única chance do iPhone (lá a caixa aparece uma vez só). A caixa do sistema só vem depois do **Continuar**. Os botões ficam num `Wrap`: com letra grande, o segundo desce para a linha de baixo em vez de estourar.",
       "The **rationale** is a screen of your own app, so it can have your tone, your reason and an **Agora não** that doesn't burn the iPhone's only chance (there the dialog appears just once). The system dialog only comes after **Continuar**. The buttons sit in a `Wrap`: with large text, the second one drops to the next line instead of overflowing."),
     [L("O toque em Enviar receita não deveria abrir a câmera ainda: que etapa vem antes?", "The tap on Enviar receita shouldn't open the camera yet: which step comes first?"),
      L("A etapa nova mostra a frase e dois caminhos; cada botão muda a etapa com setState, e os dois precisam caber lado a lado ou um embaixo do outro.", "The new step shows the sentence and two paths; each button changes the step with setState, and both must fit side by side or one below the other.")],
     toques=["Enviar receita"]),
   lab(L("Conserte o fluxo da receita: pedido na hora certa, com explicação, só o necessário e com saída para quem nega.", "Fix the prescription flow: asked at the right time, with an explanation, only what's needed and with a way out for people who refuse."),
     "permissao", ["quando", "antes", "pede", "negou"], {"quando": "abertura", "antes": "direto", "pede": "tudo", "negou": "fecha"},
     ["no_contexto", "explica", "minimo", "plano_b"], {"quando": "toque", "antes": "explica", "pede": "camera", "negou": "seletor"},
     L("O pedido vai para o toque em **Enviar receita**, depois de uma frase do app que explica o uso. Só a **câmera** é pedida. Se a pessoa negar, o **seletor de fotos do sistema** resolve, porque ele não precisa de permissão nenhuma.", "The request moves to the tap on **Send prescription**, after a sentence from the app explaining the use. Only the **camera** is requested. If the person refuses, the **system photo picker** solves it, because it needs no permission at all."),
     [L("Cada checagem vermelha corresponde a um ajuste.", "Each red check matches one setting."), L("Comece mudando quando o pedido acontece.", "Start by changing when the request happens.")]),
   dart(L("Escreva o fluxo de **Enviar receita** contra uma interface de permissões (no app, ela embrulha o permission_handler). Regras: **concedida** abre a câmera sem perguntar nada; **restrita** (controle parental no iPhone) vai direto para a galeria, porque a pessoa não pode mudar; **negada permanentemente** abre os Ajustes, sem chamar `pedir()`; **não perguntado** ou **negada uma vez** mostra antes a explicação do app: se a pessoa desistir, galeria; se continuar, aí sim `pedir()`.",
          "Write the **Send prescription** flow against a permissions interface (in the app, it wraps permission_handler). Rules: **granted** opens the camera without asking anything; **restricted** (parental controls on iPhone) goes straight to the gallery, because the person can't change it; **permanently denied** opens Settings, without calling `pedir()`; **not asked** or **denied once** first shows the app's explanation: if the person gives up, gallery; if they continue, only then `pedir()`."),
     COD_FLUXO_INI,
     [teste(L("Já concedida: câmera, sem caixa nenhuma", "Already granted: camera, no dialog at all"), "await roteiro(Falso(Estado.concedida))", "camera: status"),
      teste(L("Primeira vez, a pessoa aceita", "First time, the person accepts"), "await roteiro(Falso(Estado.naoPerguntado))", "camera: status, explicar, pedir"),
      teste(L("Primeira vez, a pessoa desiste na explicação", "First time, the person gives up at the explanation"), "await roteiro(Falso(Estado.naoPerguntado, continua: false))", "galeria: status, explicar"),
      teste(L("Negou uma vez e nega de novo na caixa", "Refused once and refuses again in the dialog"), "await roteiro(Falso(Estado.negada, caixa: Estado.negada))", "galeria: status, explicar, pedir"),
      teste(L("Negada permanentemente: Ajustes, sem pedir", "Permanently denied: Settings, without asking"), "await roteiro(Falso(Estado.negadaPermanente))", "ajustes: status, ajustes"),
      teste(L("Restrita: galeria, sem pedir nem explicar", "Restricted: gallery, without asking or explaining"), "await roteiro(Falso(Estado.restrita))", "galeria: status")],
     COD_FLUXO_SOL,
     L("Primeiro **ler** o status, que não mostra nada. Cada estado tem um caminho: concedida e restrita não perguntam nada; a recusa definitiva leva aos **Ajustes** (no app de verdade, uma caixa do próprio app com **Abrir Ajustes** e **Escolher da galeria**); e só quem ainda pode responder vê a **explicação** e depois a caixa do sistema. O dublê `Falso` registra cada chamada, e é assim que o teste prova que `pedir()` nunca roda à toa.",
       "First **read** the status, which shows nothing. Each state has a path: granted and restricted ask nothing; the final refusal leads to **Settings** (in the real app, a dialog of your own with **Open Settings** and **Choose from gallery**); and only people who can still answer see the **explanation** and then the system dialog. The `Falso` double records every call, and that's how the test proves `pedir()` never runs for nothing."),
     [L("Antes de pedir qualquer coisa, descubra em que estado a permissão está: ler o estado não mostra caixa nenhuma.", "Before asking for anything, find out what state the permission is in: reading the state shows no dialog at all."),
      L("Pense em quem ainda pode responder à caixa do sistema e em quem já não pode: só os primeiros devem ver a explicação e, depois, o pedido.", "Think about who can still answer the system dialog and who no longer can: only the former should see the explanation and, after it, the request.")],
     preludio=PRE_FLUXO),
   escolha(L("A Apple recusou a versão da farmácia citando a diretriz 5.1.1. O que está errado no Info.plist?", "Apple rejected the pharmacy version citing guideline 5.1.1. What's wrong in the Info.plist?"),
     [(L("A frase não diz para que a câmera serve nem o que acontece com a foto depois", "The sentence doesn't say what the camera is for or what happens to the photo afterwards"), True, L("Isso: a Apple exige um propósito claro, como \"Usamos a câmera para fotografar sua receita e enviá-la só à farmácia\".", "Right: Apple requires a clear purpose, such as \"We use the camera to photograph your prescription and send it only to the pharmacy\".")),
      (L("A chave certa seria `NSCameraPermission`, com o mesmo nome usado no Android", "The right key would be `NSCameraPermission`, named just the same as on Android"), False, L("A chave existe com esse nome mesmo; o problema é o texto dela.", "The key does exist under that name; the problem is its text.")),
      (L("Falta traduzir a frase em InfoPlist.strings para todas as línguas da ficha da loja", "The sentence still needs translating in InfoPlist.strings for every language in the store listing"), False, L("Traduzir é bom para quem lê, mas a Apple não recusa por falta de tradução; recusa pela frase vaga.", "Translating helps readers, but Apple doesn't reject for a missing translation; it rejects the vague sentence."))],
     L("A frase de uso aparece dentro da caixa do sistema. **\"Camera\"** não diz nada; a Apple recusa frases vagas e pede o **propósito concreto**, em linguagem da pessoa.", "The usage sentence appears inside the system dialog. **\"Camera\"** says nothing; Apple rejects vague sentences and asks for the **concrete purpose**, in the person's language."),
     [L("Leia a frase como se você fosse a Dona Lurdes.", "Read the sentence as if you were Dona Lurdes."), L("A caixa mostra exatamente esse texto.", "The dialog shows exactly that text.")],
     contexto=codigo(COD_PLIST, arquivo="ios/Runner/Info.plist"))],
  escolha(L("O posto de saúde quer mostrar \"postos perto de você\" no app novo. Qual plano você defende?", "The health post wants to show \"posts near you\" in the new app. Which plan do you back?"),
     [(L("Pedir localização aproximada no toque em \"Perto de mim\" e deixar digitar o bairro se negarem", "Ask for approximate location on tapping \"Near me\" and let people type their area if they refuse"), True, L("Isso: no contexto, o mínimo que resolve e com plano B.", "Yes: in context, the minimum that works and with a plan B.")),
      (L("Pedir localização precisa logo na abertura, já que o app inteiro gira em torno dos postos de saúde da vila", "Ask for precise location right at launch, since the whole app revolves around the village health posts"), False, L("Precisão de metros não muda a lista de postos, e o pedido sem contexto vira recusa.", "Metre-level precision doesn't change the list of posts, and an out-of-context request turns into a refusal.")),
      (L("Pedir localização em segundo plano, para avisar quando a pessoa passar perto de um posto", "Ask for background location, to alert people when they pass near a post"), False, L("Segundo plano é o acesso mais sensível e exige justificativa forte às lojas; aqui ninguém pediu isso.", "Background is the most sensitive access and needs a strong case for the stores; nobody asked for it here."))],
     L("Mesmas regras, outro serviço: **no contexto**, **o mínimo** (aproximada basta para achar postos do bairro) e **plano B** (digitar o bairro).", "Same rules, different service: **in context**, **the minimum** (approximate is enough to find posts in the area) and a **plan B** (typing the area)."),
     [L("Para listar postos do bairro, quantos metros de precisão você precisa?", "To list posts in the area, how many metres of precision do you need?"), L("E se a pessoa negar?", "And if the person refuses?")]),
  L("Peça **no momento do uso**, **explique antes**, peça **só o necessário** e tenha **um plano B**. Recusa definitiva se resolve com **openAppSettings()**, não com outro `request()`.", "Ask **at the moment of use**, **explain first**, ask **only for what you need** and have **a plan B**. A permanent refusal is solved with **openAppSettings()**, not another `request()`."),
  [linha(L("No iPhone da farmácia, `Permission.camera.request()` volta negado na hora, sem mostrar caixa nenhuma, mesmo numa instalação nova. O Info.plist tem a frase da câmera. Qual linha do Podfile explica isso?", "On the pharmacy iPhone, `Permission.camera.request()` comes back denied instantly, without showing any dialog, even on a fresh install. Info.plist has the camera sentence. Which Podfile line explains it?"),
     COD_PODFILE, 7,
     L("Com CocoaPods, o permission_handler só compila no iOS as permissões com a macro em **1**. `PERMISSION_CAMERA=0` tira o código da câmera do app: o pedido devolve negado sem caixa, e parece que a pessoa recusou. Troque para `=1` e faça um build limpo. Com Swift Package Manager (Flutter 3.44 ou mais novo), o pacote lê as chaves de uso do Info.plist para decidir quais compilar.",
       "With CocoaPods, permission_handler only compiles on iOS the permissions whose macro is **1**. `PERMISSION_CAMERA=0` strips the camera code from the app: the request returns denied with no dialog, and it looks as if the person refused. Switch it to `=1` and do a clean build. With Swift Package Manager (Flutter 3.44 or newer), the package reads the Info.plist usage keys to decide which to compile."),
     [L("O pacote compila só as permissões que o projeto liga explicitamente.", "The package only compiles the permissions the project explicitly turns on."), L("Procure a câmera na lista e veja o valor dela.", "Look for the camera in the list and check its value.")],
     porques={8: L("Fotos desligadas não afetam a câmera; e a receita pode vir pelo seletor, que nem precisa dessa permissão.", "Photos being off doesn't affect the camera; and the prescription can come through the picker, which doesn't need that permission."),
              9: L("Localização ligada está certa para o Perto de mim; o problema é outra linha.", "Location on is right for Near me; the problem is another line."),
              3: L("Essa linha aplica as configurações do Flutter; tirar quebraria o build inteiro.", "That line applies Flutter's settings; removing it would break the whole build.")},
     contexto=None),
   escolha(L("No app do ônibus, a Dona Lurdes negou a localização duas vezes, no Android. Hoje ela mesma toca em **Perto de mim**. O que o app faz?", "In the bus app, Dona Lurdes refused location twice, on Android. Today she taps **Near me** herself. What does the app do?"),
     [(L("Chama `request()` de novo, já que agora foi ela mesma quem pediu a localização", "Calls `request()` again, since this time she herself asked for location"), False, L("Com recusa permanente, a caixa não aparece: o pedido devolve a recusa na hora, em silêncio.", "With a permanent refusal, the dialog won't appear: the request returns the refusal instantly, silently.")),
      (L("Explica que a localização está desligada e oferece os Ajustes ou digitar o bairro", "Explains location is off and offers Settings or typing her area"), True, L("Isso: a caixa não volta, então o app mostra os dois caminhos.", "Right: the dialog won't come back, so the app shows both paths.")),
      (L("Mostra todos os pontos da cidade em ordem alfabética, sem comentar nada sobre a permissão", "Shows every stop in town in alphabetical order, without saying anything about the permission"), False, L("Funciona, mas ela fica sem saber por que o Perto de mim não fez nada.", "It works, but she's left not knowing why Near me did nothing."))],
     L("Negada permanentemente = **a caixa não volta**. O app explica e oferece os Ajustes e um plano B.", "Permanently denied = **the dialog won't come back**. The app explains and offers Settings and a plan B."),
     [L("Depois de duas recusas no Android, a caixa aparece?", "After two refusals on Android, does the dialog appear?"), L("Ela precisa saber o que aconteceu.", "She needs to know what happened.")])],
  resumo=L("O app da farmácia pede tudo na abertura, e depois de duas recusas o botão Enviar receita fica mudo.", "The pharmacy app asks for everything on launch, and after two refusals the Send prescription button goes silent.")))

COD_PICKER = """final picker = ImagePicker();
final XFile? foto = await picker.pickImage(
  source: ImageSource.gallery,
  maxWidth: 1600,
  imageQuality: 80,
);"""

COD_MANIFESTO = """<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.CAMERA"/>
    <uses-permission android:name="android.permission.READ_MEDIA_IMAGES"/>
    <uses-permission android:name="android.permission.INTERNET"/>
    <application android:label="Farmácia de Kora">
    </application>
</manifest>"""

PRE_APAGAR = """abstract interface class Servicos {
  Future<void> apagarNoServidor(String usuarioId); // pode lançar ErroRede
  Future<void> apagarCofre();      // token e chaves do aparelho
  Future<void> apagarBanco();      // pedidos guardados offline
  Future<void> apagarPrefs();      // preferências
  Future<void> zerarAnalytics();   // novo id anônimo; o antigo nunca mais
}

class ErroRede implements Exception {
  final String motivo;
  ErroRede(this.motivo);
}

// dublê usado pelos testes: registra cada chamada e guarda o id do analytics
class Falso implements Servicos {
  final bool semRede;
  final bool discoCheio; // o servidor responde com um defeito que não é de rede
  final log = <String>[];
  String idAnalytics = 'anon-7';
  Falso({this.semRede = false, this.discoCheio = false});
  Future<void> apagarNoServidor(String id) async {
    log.add('servidor:$id');
    if (semRede) throw ErroRede('sem sinal');
    if (discoCheio) throw StateError('disco cheio no servidor');
  }
  Future<void> apagarCofre() async => log.add('cofre');
  Future<void> apagarBanco() async => log.add('banco');
  Future<void> apagarPrefs() async => log.add('prefs');
  Future<void> zerarAnalytics() async { log.add('analytics'); idAnalytics = 'anon-8'; }
}

Future<List<String>> registro({bool semRede = false, bool discoCheio = false}) async {
  final f = Falso(semRede: semRede, discoCheio: discoCheio);
  try {
    await apagarConta(f, 'u42');
  } catch (e) {
    f.log.add('estourou');
  }
  return f.log;
}

Future<String> idDepois({bool semRede = false}) async {
  final f = Falso(semRede: semRede);
  await apagarConta(f, 'u42');
  return f.idAnalytics;
}"""

COD_APAGAR_INI = """/// true = conta apagada. false = o servidor falhou por falta de rede: nada local é apagado, para a pessoa tentar de novo.
/// Qualquer outro defeito do servidor não é engolido: ele sobe para quem chamou.
Future<bool> apagarConta(Servicos s, String usuarioId) async {
  await s.apagarCofre();
  await s.apagarBanco();
  await s.apagarNoServidor(usuarioId);
  return true;
}"""

COD_APAGAR_SOL = COD_APAGAR_INI.replace("""Future<bool> apagarConta(Servicos s, String usuarioId) async {
  await s.apagarCofre();
  await s.apagarBanco();
  await s.apagarNoServidor(usuarioId);
  return true;
}""", """Future<bool> apagarConta(Servicos s, String usuarioId) async {
  try {
    await s.apagarNoServidor(usuarioId); // primeiro, ainda com o token no cofre
  } on ErroRede {
    return false;
  }
  await s.apagarBanco();
  await s.apagarPrefs();
  await s.apagarCofre();
  await s.zerarAnalytics();
  return true;
}""")
assert COD_APAGAR_SOL != COD_APAGAR_INI

M.append(missao("m10b", 10, L("O que o app não precisa saber", "What the app doesn't need to know"), "lurdes",
  L("A Dona Lurdes chega na oficina com o celular na mão e a letra no máximo: \"Por que o app da padaria quer saber onde eu estou o dia inteiro, quem são meus contatos e a data do meu aniversário? Eu só quero encomendar pão!\" O Pipo abre o código e descobre que metade desses pedidos nem é dele: vem de um pacote de \"engajamento\" que ele instalou.",
    "Dona Lurdes arrives at the workshop with her phone in hand and the text at maximum size: \"Why does the bakery app want to know where I am all day, who my contacts are and my birthday? I just want to order bread!\" Pipo opens the code and finds half of those requests aren't even his: they come from an \"engagement\" package he installed."),
  L("Privacidade é decisão de projeto, não texto jurídico no rodapé. A **LGPD** (Lei 13.709/2018) pede **finalidade** (para que serve cada dado), **necessidade** (o mínimo para essa finalidade) e uma **base legal** (por exemplo, executar o serviço pedido, ou **consentimento** livre e revogável para o que é extra). Dado de **saúde** é **sensível** (art. 11): a foto de uma receita na farmácia revela doença, e as bases ficam mais estreitas; usar ou repassar dado de saúde para **ganho econômico**, como anúncios, é vedado. A pessoa tem **direitos** (art. 18): saber o que você guarda, corrigir, levar consigo, pedir a eliminação do que foi coletado com consentimento e revogar esse consentimento. Vazou? Avise a **ANPD** e as pessoas afetadas (a regra da ANPD dá três dias úteis). Na prática do app: o **seletor de fotos do sistema** entrega só a foto escolhida; no Android 14 e no iOS, quem pede a galeria pode receber **acesso só às fotos que a pessoa escolheu**, e o app precisa funcionar assim; o que os **SDKs de terceiros** coletam entra na sua conta (formulário **Data safety** do Google Play, **rótulos** e **manifesto de privacidade** da App Store); no iOS, rastrear entre apps ou ler o **identificador de publicidade** exige a caixa do **App Tracking Transparency**; e quem cria conta precisa conseguir **apagá-la dentro do app**, e o Google Play pede também um **link na web** para pedir a exclusão sem reinstalar nada.",
    "Privacy is a design decision, not legal text in the footer. Brazil's **LGPD** (Law 13,709/2018, close to the GDPR) asks for **purpose** (what each piece of data is for), **necessity** (the minimum for that purpose) and a **legal basis** (for example, delivering the requested service, or free, revocable **consent** for anything extra). **Health** data is **sensitive** (art. 11): a photo of a prescription at the pharmacy reveals illness, and the legal bases get narrower; using or passing on health data for **economic gain**, such as ads, is forbidden. People have **rights** (art. 18): to know what you keep, correct it, take it with them, ask for deletion of what was collected by consent and withdraw that consent. A leak? Notify the **ANPD** (the data protection authority) and the people affected (the ANPD rule gives three working days). In the app itself: the **system photo picker** returns only the chosen photo; on Android 14 and iOS, an app asking for the gallery may get **access only to the photos the person picked**, and it must work like that; whatever **third-party SDKs** collect counts as yours (Google Play's **Data safety** form, the App Store's **privacy labels** and **privacy manifest**); on iOS, tracking across apps or reading the **advertising identifier** requires the **App Tracking Transparency** prompt; and anyone who creates an account must be able to **delete it inside the app**, and Google Play also asks for a **web link** to request deletion without reinstalling anything."),
  [termo(L("Minimização de dados", "Data minimisation"), L("Coletar só o que serve a uma finalidade declarada, e nada \"para o caso de precisar\".", "Collecting only what serves a declared purpose, and nothing \"just in case\".")),
   termo(L("Seletor de fotos do sistema", "System photo picker"), L("Tela do Android e do iOS que deixa escolher fotos e entrega só as escolhidas ao app, sem permissão de galeria.", "An Android and iOS screen that lets people pick photos and hands only those to the app, with no gallery permission.")),
   termo(L("Data safety", "Data safety"), L("Formulário do Google Play que declara o que o app coleta e compartilha, incluindo os SDKs.", "Google Play form declaring what the app collects and shares, including its SDKs."))],
  [multipla(L("O app vai só receber encomendas de pão para retirar no balcão. Quais dados ele realmente precisa?", "The app will only take bread orders for counter pick-up. Which data does it really need?"),
     [(L("Um nome para chamar a pessoa no balcão", "A name to call the person at the counter"), True),
      (L("Um telefone para avisar se a fornada atrasar", "A phone number to warn if the batch is late"), True),
      (L("Os itens escolhidos e o horário de retirada", "The chosen items and the pick-up time"), True),
      (L("A data de nascimento, para mandar um parabéns", "The date of birth, to send a birthday message"), False),
      (L("A localização precisa, o tempo todo", "Precise location, all the time"), False),
      (L("A lista de contatos, para o botão \"indique um amigo\"", "The contact list, for the \"refer a friend\" button"), False)],
     L("Retirada no balcão precisa de **quem**, **o quê**, **quando** e **como avisar**. Aniversário, contatos e localização contínua não servem a essa finalidade; se um dia virarem recurso, entram com **consentimento separado**, que a pessoa pode recusar sem perder o pão.", "Counter pick-up needs **who**, **what**, **when** and **how to warn**. Birthday, contacts and continuous location don't serve that purpose; if they ever become features, they come with **separate consent** the person can refuse without losing the bread."),
     [L("Para cada dado, pergunte: sem ele, o pão chega?", "For each piece of data, ask: without it, does the bread still arrive?"), L("Um dado que só serviria a um recurso futuro ainda não tem finalidade.", "Data that would only serve a future feature has no purpose yet.")]),
   escolha(L("No Android 13 ou mais novo, este código precisa da permissão `READ_MEDIA_IMAGES` no manifesto?", "On Android 13 or newer, does this code need the `READ_MEDIA_IMAGES` permission in the manifest?"),
     [(L("Não: abre o seletor de fotos do sistema, que entrega só a foto escolhida", "No: it opens the system photo picker, which hands over only the chosen photo"), True, L("Isso: o image_picker usa o Photo Picker do Android e o PHPicker do iOS, e nenhum dos dois pede acesso à galeria inteira.", "Right: image_picker uses Android's Photo Picker and iOS's PHPicker, and neither asks for access to the whole gallery.")),
      (L("Sim: desde o Android 13, qualquer foto da galeria exige `READ_MEDIA_IMAGES`", "Yes: since Android 13, any photo from the gallery requires `READ_MEDIA_IMAGES`"), False, L("Essa permissão é para apps que leem a galeria por conta própria, não para quem usa o seletor.", "That permission is for apps that read the gallery themselves, not for those using the picker.")),
      (L("Sim, e ainda `READ_EXTERNAL_STORAGE` para os aparelhos mais antigos da vila", "Yes, plus `READ_EXTERNAL_STORAGE` for the village's older devices"), False, L("Nos aparelhos antigos, o seletor chega pelo Google Play; pedir armazenamento seria acesso demais.", "On older devices the picker arrives through Google Play; asking for storage would be far too much access."))],
     L("O **seletor do sistema** é a saída mais respeitosa: a pessoa escolhe, o app recebe **só aquela foto**. Por isso ele é o plano B perfeito quando a câmera é negada, e muitas vezes dispensa até o plano A. E mais: pela política de fotos e vídeos do Google Play, só pode declarar `READ_MEDIA_IMAGES` o app cuja função **central** é mexer na galeria inteira (um app de galeria, por exemplo), e ainda com uma **declaração** no Play Console explicando por que o seletor não basta. Uma farmácia que pede a permissão só para anexar uma receita é recusada.", "The **system picker** is the most respectful option: the person chooses, the app receives **only that photo**. That makes it the perfect plan B when the camera is refused, and often it makes plan A unnecessary. What's more, under Google Play's photo and video permissions policy, only an app whose **core** function is handling the whole gallery (a gallery app, say) may declare `READ_MEDIA_IMAGES`, and even then with a **declaration** in Play Console explaining why the picker isn't enough. A pharmacy asking for it just to attach a prescription gets rejected."),
     [L("Quem mostra as fotos é o app ou o sistema?", "Who shows the photos, the app or the system?"), L("O app vê a galeria inteira?", "Does the app see the whole gallery?")],
     contexto=codigo(COD_PICKER, titulo=L("Receita pela galeria", "Prescription from the gallery"))),
   classificar(L("O Pipo listou o que os apps da vila coletam. Com que base cada coisa pode ser coletada?", "Pipo listed what the village apps collect. On what basis may each one be collected?"),
     [("servico", L("Necessário para o serviço pedido", "Needed for the requested service")), ("consent", L("Só com consentimento, recusável", "Only with refusable consent")), ("nao", L("Não coletar", "Don't collect"))],
     [(L("Endereço de entrega, quando a pessoa pede pão em casa", "Delivery address, when the person orders bread to their home"), "servico"),
      (L("Telefone para avisar que o pedido ficou pronto", "Phone number to say the order is ready"), "servico"),
      (L("Histórico de compras de pão repassado a um parceiro de anúncios", "Bread purchase history passed on to an advertising partner"), "consent"),
      (L("Identificador de publicidade para anúncios personalizados", "Advertising ID for personalised ads"), "consent"),
      (L("CPF para comprar pão no balcão", "Tax ID number to buy bread at the counter"), "nao"),
      (L("Histórico de localização em segundo plano, \"para melhorar o app\"", "Background location history, \"to improve the app\""), "nao")],
     L("O que **entrega o serviço pedido** tem base no próprio serviço. O que é **extra** (repassar a parceiros, anúncios personalizados) pede **consentimento** separado e revogável, e no iPhone o identificador de publicidade só sai depois da caixa do App Tracking Transparency. E o que **não serve a finalidade nenhuma** declarada, como CPF para pão ou rastreio \"para melhorar\", simplesmente não se coleta.", "What **delivers the requested service** rests on the service itself. What's **extra** (sharing with partners, personalised ads) needs separate, revocable **consent**, and on iPhone the advertising identifier only comes out after the App Tracking Transparency prompt. And what **serves no declared purpose**, like a tax ID for bread or tracking \"to improve things\", simply isn't collected."),
     [L("Pergunte: a pessoa pediu algo que depende disso?", "Ask: did the person request something that depends on it?"), L("\"Para melhorar o app\" não é finalidade concreta.", "\"To improve the app\" isn't a concrete purpose.")]),
   multipla(L("A farmácia vai lançar o envio de receitas. O banco fica no Firebase, com servidores fora do Brasil, e o app aceita cadastro de dependentes, inclusive crianças. O que precisa estar pronto antes do lançamento?", "The pharmacy is launching prescription uploads. The database lives in Firebase, with servers outside Brazil, and the app accepts dependants, including children. What must be ready before launch?"),
     [(L("Um encarregado de dados nomeado, com um canal de contato publicado no app", "A named data protection officer, with a contact channel published in the app"), True),
      (L("Um relatório de impacto (RIPD), porque receita é dado de saúde tratado em volume", "A data protection impact report (RIPD), because prescriptions are health data processed at scale"), True),
      (L("Uma base para a transferência internacional, como cláusulas-padrão no contrato com o provedor", "A basis for the international transfer, such as standard clauses in the contract with the provider"), True),
      (L("Consentimento específico de um dos pais para os dados das crianças, tratados no melhor interesse delas", "Specific consent from a parent for the children's data, processed in their best interest"), True),
      (L("Uma política de privacidade hospedada num link público, que as duas lojas também pedem", "A privacy policy hosted at a public link, which both stores also ask for"), True),
      (L("Um registro do app na ANPD, aprovado antes de a versão ir para as lojas", "A registration of the app with the ANPD, approved before the version goes to the stores"), False),
      (L("Servidores obrigatoriamente no Brasil, porque a LGPD proíbe guardar dado de saúde fora", "Servers that must be in Brazil, because the LGPD forbids storing health data abroad"), False)],
     L("A LGPD aplicada vira lista de tarefas: **encarregado** com canal público (art. 41), **RIPD** quando o risco é alto, como saúde em volume (art. 38), **transferência internacional** só com um mecanismo válido, como as cláusulas-padrão da ANPD (art. 33), dados de **crianças** com consentimento específico de um dos pais e no melhor interesse delas (art. 14) e uma **política de privacidade** num link público, que o Google Play e a App Store exigem na ficha. Não existe registro prévio de app na ANPD, e a lei não obriga servidor no Brasil: obriga uma base para a transferência.",
       "Applied LGPD turns into a to-do list: a **data protection officer** with a public channel (art. 41), a **RIPD** (impact report) when risk is high, such as health data at scale (art. 38), **international transfer** only with a valid mechanism, such as the ANPD's standard clauses (art. 33), **children's** data with specific consent from a parent and in their best interest (art. 14), and a **privacy policy** at a public link, which Google Play and the App Store require on the listing. There is no prior app registration with the ANPD, and the law doesn't require servers in Brazil: it requires a basis for the transfer."),
     [L("Para cada item, pergunte qual artigo ou loja pede aquilo; o que ninguém pede é invenção.", "For each item, ask which article or store requires it; whatever nobody requires is made up."), L("A lei pede mecanismos e responsáveis, não carimbo prévio nem endereço fixo para o servidor.", "The law asks for mechanisms and accountable people, not prior stamps or a fixed server address.")]),
   dart(L("A pessoa tocou em **Apagar minha conta**. Escreva `apagarConta`: primeiro o **servidor** (enquanto o token ainda está no cofre, para o pedido ser autenticado); se ele falhar com `ErroRede`, **não apague nada** no aparelho e devolva `false`; se der certo, apague **banco, preferências e cofre** e **zere o analytics** (um id novo e anônimo, nunca o antigo de novo), e devolva `true`.",
          "The person tapped **Delete my account**. Write `apagarConta`: the **server** first (while the token is still in the vault, so the request is authenticated); if it fails with `ErroRede`, **delete nothing** on the device and return `false`; if it works, wipe the **database, preferences and vault**, **reset analytics** (a new anonymous id, never the old one again), and return `true`."),
     COD_APAGAR_INI,
     [teste(L("O servidor vem primeiro", "The server comes first"), "(await registro()).first", "servidor:u42"),
      teste(L("Tudo o que é local é apagado, e o analytics zerado", "Everything local is wiped, and analytics reset"), "((await registro()).skip(1).toList()..sort())", "[analytics, banco, cofre, prefs]"),
      teste(L("Devolve true quando deu certo", "Returns true when it worked"), "await apagarConta(Falso(), 'u42')", "true"),
      teste(L("Sem rede: devolve false, sem estourar", "No network: returns false, without blowing up"), "await apagarConta(Falso(semRede: true), 'u42')", "false"),
      teste(L("Sem rede: nada local é apagado", "No network: nothing local is wiped"), "await registro(semRede: true)", "[servidor:u42]"),
      teste(L("Defeito que não é de rede: sobe, sem apagar nada local", "A fault that isn't a network one: it propagates, wiping nothing local"), "await registro(discoCheio: true)", "[servidor:u42, estourou]"),
      teste(L("O id do analytics mudou", "The analytics id changed"), "await idDepois()", "anon-8"),
      teste(L("Sem rede, o id do analytics fica como estava", "Without network, the analytics id stays as it was"), "await idDepois(semRede: true)", "anon-7")],
     COD_APAGAR_SOL,
     L("Apagar o cofre antes do servidor deixaria o pedido **sem token**: a conta continuaria viva no servidor e a pessoa, deslogada, sem como tentar de novo. Por isso o servidor vem **primeiro**, e uma falha de rede **para tudo**. Depois, o aparelho fica limpo, e o analytics recebe um **id novo**: identificar a pessoa de novo com o id antigo desfaria o pedido dela. No servidor, a exclusão alcança também o que foi para terceiros; o que a lei manda guardar (como nota fiscal) fica retido só pelo prazo legal, e a pessoa é avisada disso.",
       "Wiping the vault before the server would leave the request **without a token**: the account would stay alive on the server and the person, signed out, with no way to retry. That's why the server comes **first**, and a network failure **stops everything**. Then the device is wiped, and analytics gets a **new id**: identifying the person again with the old id would undo their request. On the server, deletion also reaches what went to third parties; what the law requires you to keep (such as invoices) is retained only for the legal period, and the person is told so."),
     [L("Qual passo precisa do token para ser autenticado? Ele não pode vir depois de o token sumir do cofre.", "Which step needs the token to be authenticated? It can't come after the token has left the vault."),
      L("Uma falha de rede no primeiro passo deve deixar o aparelho exatamente como estava: trate só esse tipo de erro (um defeito diferente precisa continuar subindo), devolva cedo, e só depois limpe tudo e troque o id de analytics.", "A network failure on the first step must leave the device exactly as it was: handle just that type of error (a different fault must keep propagating), return early, and only then wipe everything and swap the analytics id.")],
     preludio=PRE_APAGAR),
   escolha(L("A farmácia de Kora passou a usar o app para receitas. Um parceiro de anúncios oferece dinheiro pela lista de remédios comprados e pelo identificador de publicidade do aparelho. O que você responde?", "The Kora pharmacy now uses the app for prescriptions. An advertising partner offers money for the list of medicines bought and the device's advertising identifier. What do you answer?"),
     [(L("Aceitar, desde que a política de privacidade cite o parceiro e a pessoa marque uma caixa de concordo no cadastro", "Accept, as long as the privacy policy names the partner and the person ticks an I agree box at sign-up"), False, L("Remédio comprado é dado de saúde, e a LGPD veda repassá-lo para ganho econômico; uma caixa no cadastro não muda isso.", "Medicines bought are health data, and the LGPD forbids passing them on for economic gain; a box at sign-up doesn't change that.")),
      (L("Recusar a lista de remédios, que é dado de saúde, e usar o identificador só com consentimento e o ATT", "Refuse the medicine list, which is health data, and use the identifier only with consent and ATT"), True, L("Isso: saúde não vira anúncio, e o identificador de publicidade depende do consentimento da pessoa (e do ATT, no iOS).", "Right: health doesn't become ads, and the advertising identifier depends on the person's consent (and on ATT, on iOS).")),
      (L("Aceitar só com os dados anonimizados, trocando o nome da pessoa pelo identificador de publicidade do aparelho", "Accept only with anonymised data, swapping the person's name for the device's advertising identifier"), False, L("O identificador de publicidade existe justamente para ligar dados à mesma pessoa: isso é pseudônimo, não anônimo.", "The advertising identifier exists precisely to link data to the same person: that's pseudonymous, not anonymous."))],
     L("Dado de **saúde** é sensível (art. 11), e o **§ 4** veda o uso compartilhado de dados de saúde para obter **vantagem econômica**. O identificador de publicidade é dado pessoal: anúncio personalizado pede **consentimento**, e no iOS o app precisa da caixa do **App Tracking Transparency** antes de ler o IDFA ou rastrear entre apps.", "**Health** data is sensitive (art. 11), and **§ 4** forbids sharing health data to obtain **economic advantage**. The advertising identifier is personal data: personalised ads need **consent**, and on iOS the app needs the **App Tracking Transparency** prompt before reading the IDFA or tracking across apps."),
     [L("O que uma lista de remédios revela sobre alguém?", "What does a list of medicines reveal about someone?"), L("Trocar o nome por um identificador fixo torna o dado anônimo?", "Does swapping a name for a fixed identifier make the data anonymous?")]),
   multipla(L("A Dona Lurdes escreveu para a farmácia pelo app. Quais pedidos dela a farmácia precisa atender pela LGPD (art. 18)?", "Dona Lurdes wrote to the pharmacy through the app. Which of her requests must the pharmacy meet under the LGPD (art. 18)?"),
     [(L("Ver uma cópia dos dados que a farmácia guarda sobre ela, do cadastro às compras", "See a copy of the data the pharmacy keeps about her, from sign-up to purchases"), True),
      (L("Corrigir o telefone do cadastro, que mudou no mês passado quando ela trocou de chip", "Correct the phone number on file, which changed last month when she got a new SIM"), True),
      (L("Saber com quais empresas parceiras os dados dela foram compartilhados até hoje", "Know which partner companies her data has been shared with so far"), True),
      (L("Retirar o consentimento que deu no cadastro para receber ofertas pelo aplicativo", "Withdraw the consent she gave at sign-up to receive offers through the app"), True),
      (L("Apagar as receitas de remédio controlado que a farmácia é obrigada a reter", "Delete the controlled-medicine prescriptions the pharmacy is required to retain"), False),
      (L("Impedir que a farmácia use o CPF dela para emitir a nota fiscal das compras", "Stop the pharmacy using her tax ID to issue the invoices for her purchases"), False)],
     L("O art. 18 garante **acesso**, **correção**, **informação sobre compartilhamento**, **portabilidade**, **revogação do consentimento** e **eliminação** do que foi tratado com consentimento. O que a lei **obriga** a guardar ou a fazer (receitas retidas pela vigilância sanitária, a nota fiscal da compra) segue valendo, e a pessoa é informada.", "Art. 18 guarantees **access**, **correction**, **information about sharing**, **portability**, **withdrawal of consent** and **deletion** of what was processed by consent. What the law **requires** you to keep or do (prescriptions retained under health regulations, the purchase invoice) still applies, and the person is told."),
     [L("O art. 18 dá controle sobre o que a farmácia guarda por escolha, não sobre o que a lei a manda guardar.", "Art. 18 gives control over what the pharmacy keeps by choice, not over what the law makes it keep."), L("Uma obrigação legal pesa mais que o pedido da pessoa.", "A legal duty outweighs the person's request.")])],
  escolha(L("O posto de saúde quer usar um SDK gratuito de \"engajamento\" que lê a lista de apps instalados no aparelho. O que você recomenda?", "The health post wants to use a free \"engagement\" SDK that reads the list of apps installed on the device. What do you recommend?"),
     [(L("Instalar e declarar tudo no Data safety, já que a declaração honesta resolve o problema", "Install it and declare everything in Data safety, since an honest declaration solves the problem"), False, L("Declarar não torna necessário: a lista de apps revela saúde, religião e finanças sem servir à vacinação.", "Declaring doesn't make it necessary: the app list reveals health, religion and finances without serving vaccination.")),
      (L("Instalar, mas pedir consentimento numa caixa na abertura, com o botão Aceitar em destaque e letra grande", "Install it, but ask for consent in a launch dialog, with the Accept button highlighted in large text"), False, L("Consentimento empurrado na abertura não é livre, e o dado continua sem finalidade.", "Consent pushed at launch isn't free, and the data still has no purpose.")),
      (L("Não usar: o SDK coleta algo sem relação com vacinas, e o Google Play restringe essa leitura", "Don't use it: the SDK collects something unrelated to vaccines, and Google Play restricts that read"), True, L("Isso: sem finalidade, não há base; e a loja limita a consulta de apps instalados a casos justificados.", "Right: no purpose, no basis; and the store limits querying installed apps to justified cases."))],
     L("Gratuito para quem? Um SDK que coleta **além da finalidade** do app é custo para a pessoa e risco para o posto. Minimização vale para o que você escreve **e para o que você instala**: tudo o que um SDK coleta entra no formulário **Data safety** do Google Play e no manifesto de privacidade da App Store em seu nome.", "Free for whom? An SDK that collects **beyond the app's purpose** costs the person and endangers the health post. Minimisation applies to what you write **and to what you install**: everything an SDK collects goes into Google Play's **Data safety** form and the App Store privacy manifest under your name."),
     [L("Que finalidade do app de vacinas depende da lista de apps?", "Which purpose of the vaccine app depends on the app list?"), L("Declarar algo o torna necessário?", "Does declaring something make it necessary?")]),
  L("Cada dado precisa de **finalidade**, **necessidade** e **base legal**. Prefira o **seletor do sistema** e a **localização aproximada**, responda pelos **SDKs** que instala, nunca transforme **dado de saúde** em anúncio, tenha **encarregado**, **RIPD** e base para **transferência internacional**, atenda os **direitos do titular** e deixe **apagar a conta** no app (e por um link na web, no Google Play).", "Every piece of data needs a **purpose**, **necessity** and a **legal basis**. Prefer the **system picker** and **approximate location**, answer for the **SDKs** you install, never turn **health data** into ads, have a **DPO**, an **impact report** and a basis for **international transfers**, honour **data subject rights** and let people **delete their account** in the app (and through a web link, on Google Play)."),
  [linha(L("A atualização da farmácia foi recusada pelo Google Play com a política de fotos e vídeos. O app só anexa a foto da receita. Qual linha do manifesto causou a recusa?", "The pharmacy update was rejected by Google Play under the photo and video policy. The app only attaches the prescription photo. Which manifest line caused the rejection?"),
     COD_MANIFESTO, 3,
     L("`READ_MEDIA_IMAGES` dá acesso à galeria inteira e, no Google Play, só passa para apps cuja função central é a galeria, com declaração. Para anexar uma receita, o **seletor de fotos** (que o image_picker já usa) entrega a foto escolhida sem permissão nenhuma: apague a linha e a declaração.",
       "`READ_MEDIA_IMAGES` grants access to the whole gallery and, on Google Play, only passes for apps whose core function is the gallery, with a declaration. To attach a prescription, the **photo picker** (which image_picker already uses) returns the chosen photo with no permission at all: delete the line and the declaration."),
     [L("O seletor do sistema não precisa de permissão de galeria.", "The system picker needs no gallery permission."), L("Procure a permissão que lê todas as fotos.", "Look for the permission that reads every photo.")],
     porques={2: L("A farmácia fotografa a receita com a câmera dentro do próprio app (pacote camera), e aí a permissão de câmera é necessária.", "The pharmacy photographs the prescription with the camera inside its own app (camera package), and then the camera permission is needed."),
              4: L("Internet é necessária para enviar a receita e não passa por política especial.", "Internet is needed to send the prescription and isn't under any special policy.")}),
   escolha(L("Num Android 14, a Dona Lurdes respondeu à caixa da galeria com **Selecionar fotos** e escolheu só a foto da receita. Na semana seguinte, o app mostra a galeria vazia. O que o app deveria fazer?", "On Android 14, Dona Lurdes answered the gallery dialog with **Select photos** and picked only the prescription photo. The next week, the app shows an empty gallery. What should the app do?"),
     [(L("Tratar o acesso parcial como normal e oferecer um botão para escolher mais fotos quando ela quiser", "Treat partial access as normal and offer a button to pick more photos whenever she wants"), True, L("Isso: acesso parcial é uma resposta válida, e o app pede de novo só quando a pessoa quer mais.", "Right: partial access is a valid answer, and the app asks again only when the person wants more.")),
      (L("Mostrar um aviso de erro dizendo que sem acesso total o envio de receitas não funciona", "Show an error saying that without full access sending prescriptions doesn't work"), False, L("Funciona, sim: a foto escolhida está lá. Exigir tudo pune quem escolheu o mínimo.", "It does work: the chosen photo is there. Demanding everything punishes the person who chose the minimum.")),
      (L("Pedir a permissão de novo a cada abertura até a pessoa liberar a galeria inteira", "Ask for the permission again on every launch until the person unlocks the whole gallery"), False, L("Insistir vira cansaço, e o sistema logo para de mostrar a caixa.", "Nagging wears people down, and the system soon stops showing the dialog."))],
     L("No Android 14 (e no iOS, com o acesso **limitado**), a pessoa pode liberar **só algumas fotos**. O app trata isso como estado normal; melhor ainda é usar o **seletor do sistema**, que nem precisa de permissão.", "On Android 14 (and on iOS, with **limited** access), people can grant **only some photos**. The app treats that as a normal state; better still is the **system picker**, which needs no permission at all."),
     [L("Escolher poucas fotos é erro ou decisão?", "Is picking a few photos an error or a decision?"), L("Quem decide quando liberar mais?", "Who decides when to grant more?")]),
   escolha(L("Domingo à noite, o Pipo descobre que o backup do banco de receitas ficou público por dois dias. O que a farmácia faz?", "On Sunday night, Pipo finds out that the prescription database backup was public for two days. What does the pharmacy do?"),
     [(L("Fechar o acesso, apurar o que vazou e comunicar à ANPD e às pessoas em até três dias úteis", "Close access, find out what leaked and notify the ANPD and the people within three working days"), True, L("Isso: dado de saúde exposto é risco relevante, e a comunicação tem prazo.", "Right: exposed health data is a relevant risk, and notification has a deadline.")),
      (L("Fechar o acesso e só comunicar se aparecer prova de que alguém baixou o arquivo", "Close access and only notify if proof turns up that someone downloaded the file"), False, L("O risco já existe com a exposição; esperar prova de cópia pode nunca terminar.", "The risk already exists from the exposure; waiting for proof of copying may never end.")),
      (L("Fechar o acesso e esperar a perícia completa, mesmo que leve um mês, para avisar com o laudo", "Close access and wait for the full forensic report, even if it takes a month, to notify with it"), False, L("A comunicação pode ser feita em etapas: primeiro o que se sabe, depois o resto.", "Notification can happen in stages: first what's known, then the rest."))],
     L("Incidente com risco às pessoas: **conter**, **avaliar** e **comunicar** à ANPD e aos titulares no prazo (três dias úteis pela regra da ANPD), dizendo o que vazou, os riscos e o que foi feito. O que falta apurar segue depois.", "An incident with risk to people: **contain**, **assess** and **notify** the ANPD and the data subjects on time (three working days under the ANPD rule), saying what leaked, the risks and what was done. Whatever is still unknown follows later."),
     [L("Receita é que tipo de dado?", "What kind of data is a prescription?"), L("Dá para avisar antes de saber tudo?", "Can you notify before knowing everything?")])],
  resumo=L("O app da padaria pede localização, contatos e aniversário para vender pão, e parte disso vem de um pacote de terceiros.", "The bakery app asks for location, contacts and birthday to sell bread, and part of it comes from a third-party package.")))

COD_LEMBRETE_INI = """/// consulta: instante da consulta, em UTC.
/// agora: instante atual, em UTC.
/// fuso: quanto o relógio da pessoa está à frente de UTC (Kora: -3 h).
/// Devolve o instante do lembrete, em UTC, ou null se não der mais tempo.
DateTime? agendarLembrete(DateTime consulta, DateTime agora, Duration fuso) {
  return consulta.subtract(const Duration(hours: 24));
}

String mostrar(DateTime? d) => d == null ? 'sem lembrete' : d.toIso8601String();"""

COD_LEMBRETE_SOL = COD_LEMBRETE_INI.replace("""DateTime? agendarLembrete(DateTime consulta, DateTime agora, Duration fuso) {
  return consulta.subtract(const Duration(hours: 24));
}""", """DateTime? agendarLembrete(DateTime consulta, DateTime agora, Duration fuso) {
  var alvo = consulta.subtract(const Duration(hours: 24));
  final relogio = alvo.add(fuso); // a hora que a pessoa vê, guardada num DateTime em UTC
  if (relogio.hour >= 22 || relogio.hour < 7) {
    var noite = DateTime.utc(relogio.year, relogio.month, relogio.day, 21);
    if (relogio.hour < 7) noite = noite.subtract(const Duration(days: 1));
    alvo = noite.subtract(fuso); // de volta para UTC
  }
  if (alvo.isBefore(agora)) {
    final emCimaDaHora = consulta.subtract(const Duration(hours: 2));
    return emCimaDaHora.isAfter(agora) ? emCimaDaHora : null;
  }
  return alvo;
}""")
assert COD_LEMBRETE_SOL != COD_LEMBRETE_INI

COD_LEMBRETES_INI = """import 'package:material_ui/material_ui.dart';

class TelaLembretes extends StatefulWidget {
  const TelaLembretes({super.key});
  @override
  State<TelaLembretes> createState() => _TelaLembretesState();
}

class _TelaLembretesState extends State<TelaLembretes> {
  bool consultas = false;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Lembretes')),
      body: Column(
        children: [
          SwitchListTile(
            title: const Text('Lembrar consultas'),
            value: consultas,
            onChanged: (v) {
              consultas = v;
            },
          ),
        ],
      ),
    );
  }
}"""

COD_LEMBRETES_SOL = """import 'package:material_ui/material_ui.dart';

class TelaLembretes extends StatefulWidget {
  const TelaLembretes({super.key});
  @override
  State<TelaLembretes> createState() => _TelaLembretesState();
}

class _TelaLembretesState extends State<TelaLembretes> {
  bool consultas = false;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Lembretes')),
      body: Column(
        children: [
          SwitchListTile(
            title: const Text('Lembrar consultas'),
            value: consultas,
            onChanged: (v) => setState(() => consultas = v),
          ),
          if (consultas)
            const Padding(
              padding: EdgeInsets.symmetric(horizontal: 16),
              child: Text('Avisamos 24 horas antes, nunca entre 22h e 7h.'),
            ),
        ],
      ),
    );
  }
}"""

COD_90_DIAS = """Future<void> agendarRemedio(Notificacoes n, DateTime primeira) async {
  for (var d = 0; d < 90; d++) {
    await n.zonedSchedule(
      id: d,
      quando: primeira.add(Duration(days: d)),
      titulo: 'Hora do remédio',
      modo: AndroidScheduleMode.inexactAllowWhileIdle,
    );
  }
}"""

COD_CANAIS = """const consultas = AndroidNotificationChannel(
  'consultas',
  'Lembretes de consulta',
  importance: Importance.high,
);
const ofertas = AndroidNotificationChannel(
  'ofertas',
  'Ofertas da padaria',
  importance: Importance.low,
);"""

PRE_PUSH = """class Mensagem {
  final Map<String, Object?> data; // como RemoteMessage.data
  const Mensagem(this.data);
}

/// Como o FirebaseMessaging:
/// getInitialMessage() = a notificação que abriu o app que estava fechado (ou null);
/// aoAbrir(f) = o mesmo que FirebaseMessaging.onMessageOpenedApp.listen(f), com o app em segundo plano.
abstract interface class Push {
  Future<Mensagem?> getInitialMessage();
  void aoAbrir(void Function(Mensagem) f);
}

// dublê usado pelos testes
class PushFalso implements Push {
  final Mensagem? inicial;
  void Function(Mensagem)? _ouvinte;
  PushFalso([this.inicial]);
  Future<Mensagem?> getInitialMessage() async => inicial;
  void aoAbrir(void Function(Mensagem) f) => _ouvinte = f;
  void tocar(Mensagem m) => _ouvinte?.call(m);
}

Future<String> abrir({Mensagem? inicial, List<Mensagem> depois = const []}) async {
  final rotas = <String>[];
  final p = PushFalso(inicial);
  await configurarAberturas(p, rotas.add);
  for (final m in depois) {
    p.tocar(m);
  }
  return rotas.isEmpty ? '(nenhuma)' : rotas.join(' ');
}"""

COD_PUSH_INI = """/// Rota para a notificação tocada. Payload estranho volta para '/'.
String rotaDaNotificacao(Map<String, Object?> dados) {
  return '/${dados['tipo']}/${dados['id']}';
}

/// Liga as portas de entrada pela notificação.
Future<void> configurarAberturas(Push push, void Function(String rota) ir) async {
  push.aoAbrir((m) => ir(rotaDaNotificacao(m.data)));
}"""

COD_PUSH_SOL = """final _soDigitos = RegExp(r'^[0-9]{1,9}$');
const _lojas = {'padaria', 'farmacia'};

/// Rota para a notificação tocada. Payload estranho volta para '/'.
String rotaDaNotificacao(Map<String, Object?> dados) {
  final id = dados['id'];
  final idOk = id is String && _soDigitos.hasMatch(id);
  switch (dados['tipo']) {
    case 'consulta':
      return idOk ? '/consultas/$id' : '/';
    case 'pedido':
      final loja = dados['loja'];
      return idOk && _lojas.contains(loja) ? '/pedidos/$loja/$id' : '/';
    case 'ofertas':
      return '/ofertas';
  }
  return '/';
}

/// Liga as portas de entrada pela notificação.
Future<void> configurarAberturas(Push push, void Function(String rota) ir) async {
  final inicial = await push.getInitialMessage(); // o app estava fechado
  if (inicial != null) ir(rotaDaNotificacao(inicial.data));
  push.aoAbrir((m) => ir(rotaDaNotificacao(m.data))); // estava em segundo plano
}"""

PRE_AVALIAR = """class Sessao {
  final String momento;          // 'abriu', 'pedido_retirado', 'erro_pagamento' ou 'cancelou'
  final int pedidosOk;           // pedidos concluídos desde que instalou
  final bool teveErro;           // alguma falha ou erro nesta sessão
  final DateTime? ultimoPedido;  // última vez que o app chamou requestReview()
  final DateTime agora;
  const Sessao(this.momento, this.pedidosOk, this.teveErro, this.ultimoPedido, this.agora);
}

final hoje = DateTime.utc(2026, 12, 20, 10);

Sessao sessao({String momento = 'pedido_retirado', int pedidosOk = 5, bool teveErro = false, int? diasDesdePedido}) =>
    Sessao(momento, pedidosOk, teveErro,
        diasDesdePedido == null ? null : hoje.subtract(Duration(days: diasDesdePedido)), hoje);"""

COD_AVALIAR_INI = """/// true = é uma boa hora para chamar InAppReview.instance.requestReview().
bool deveAvaliar(Sessao s) {
  return s.momento == 'pedido_retirado';
}"""

COD_AVALIAR_SOL = """/// true = é uma boa hora para chamar InAppReview.instance.requestReview().
bool deveAvaliar(Sessao s) {
  if (s.momento != 'pedido_retirado') return false; // logo depois de dar certo
  if (s.pedidosOk < 3) return false;                // já viu o app funcionar
  if (s.teveErro) return false;                     // nunca depois de um tropeço
  final ultimo = s.ultimoPedido;
  if (ultimo != null && s.agora.difference(ultimo) < const Duration(days: 120)) return false;
  return true;
}"""


M.append(missao("m10c", 10, L("O lembrete que chegou de madrugada", "The reminder that arrived in the small hours"), "pipo",
  L("O posto de saúde pediu um lembrete um dia antes de cada consulta. O Pipo fez em uma tarde. Resultado da primeira semana: a Dona Lurdes, com consulta às 6h30, foi acordada às 6h30 do dia anterior; o Seu Anselmo, que estava visitando a filha em Manaus, recebeu o aviso uma hora fora do combinado; e quem tem celular novo não recebeu nada. Para piorar, a padaria usa o mesmo canal para mandar ofertas três vezes por dia, e metade da vila desligou as notificações do app.",
    "The health post asked for a reminder one day before each appointment. Pipo built it in an afternoon. First week's results: Dona Lurdes, with a 6:30 appointment, was woken at 6:30 the day before; Seu Anselmo, visiting his daughter in Manaus, got the alert an hour off; and people with new phones got nothing at all. To make it worse, the bakery uses the same channel for offers three times a day, and half the village has turned off the app's notifications."),
  L("Há dois tipos de notificação. A **local** é agendada pelo próprio app no aparelho (com o flutter_local_notifications): serve quando o horário já é conhecido, como o lembrete de uma consulta marcada, e funciona sem rede. A **push** vem do servidor: o app obtém um **token** do **Firebase Cloud Messaging (FCM)**, envia ao servidor, e o servidor manda a mensagem pelo FCM, que entrega direto no Android e passa pelo **APNs** da Apple no iPhone (para isso, a chave do APNs fica cadastrada no Firebase). Serve para o que muda fora do aparelho: consulta remarcada, pedido pronto. Nos dois casos, **mostrar** depende da pessoa: no **Android 13+** é a permissão **POST_NOTIFICATIONS**, pedida em tempo de execução, e no iOS a autorização de alertas. Horário é coisa séria: o instante da consulta fica em **UTC**, e o lembrete é calculado no **fuso** de quem vai receber, com o pacote **timezone**, que conhece as regras de cada lugar (inclusive horário de verão, onde existe). No Android, cada notificação pertence a um **canal** que a pessoa liga e desliga separadamente. Três pegadinhas do agendamento: na versão atual do flutter_local_notifications, o `zonedSchedule` **exige** o `androidScheduleMode` (por exemplo, `AndroidScheduleMode.inexactAllowWhileIdle`) e já não tem o antigo `uiLocalNotificationDateInterpretation`; no Android, o que foi agendado **some quando o aparelho reinicia**, a não ser que o app declare `RECEIVE_BOOT_COMPLETED` e o receiver do pacote, que reagenda tudo; e o iOS guarda **no máximo 64** notificações pendentes por app, então \"um lembrete por dia pelos próximos 90 dias\" perde a maioria: use repetição pela hora do relógio ou reagende aos poucos. E respeito: nada de madrugada, nada de oferta disfarçada de aviso.",
    "There are two kinds of notification. A **local** one is scheduled by the app itself on the device (with flutter_local_notifications): it fits when the time is already known, like the reminder for a booked appointment, and works offline. A **push** one comes from the server: the app gets a **token** from **Firebase Cloud Messaging (FCM)**, sends it to the server, and the server sends the message through FCM, which delivers straight to Android and goes through Apple's **APNs** on iPhone (for that, the APNs key is registered in Firebase). It fits what changes outside the device: a rescheduled appointment, an order ready. Either way, **showing** it depends on the person: on **Android 13+** it's the **POST_NOTIFICATIONS** permission, requested at runtime, and on iOS the alert authorisation. Time is serious business: the appointment instant is stored in **UTC**, and the reminder is worked out in the recipient's **time zone**, with the **timezone** package, which knows each place's rules (including daylight saving, where it exists). On Android, every notification belongs to a **channel** the person can switch on and off separately. Three scheduling traps: in the current flutter_local_notifications, `zonedSchedule` **requires** `androidScheduleMode` (for example, `AndroidScheduleMode.inexactAllowWhileIdle`) and no longer has the old `uiLocalNotificationDateInterpretation`; on Android, whatever was scheduled **disappears when the device restarts**, unless the app declares `RECEIVE_BOOT_COMPLETED` and the package's receiver, which reschedules everything; and iOS keeps **at most 64** pending notifications per app, so \"one reminder a day for the next 90 days\" loses most of them: repeat by clock time or reschedule a few at a time. And respect: nothing in the small hours, no offers dressed up as alerts."),
  [termo(L("Notificação local", "Local notification"), L("Agendada pelo app no próprio aparelho, sem servidor e sem rede.", "Scheduled by the app on the device itself, with no server and no network.")),
   termo(L("Token de push", "Push token"), L("Endereço do aparelho no FCM (ou no APNs); o servidor usa para mandar a mensagem certa ao aparelho certo.", "The device's address in FCM (or APNs); the server uses it to send the right message to the right device.")),
   termo(L("Canal de notificação", "Notification channel"), L("Categoria do Android, com importância própria, que a pessoa pode desligar sem desligar o resto.", "An Android category, with its own importance, which the person can turn off without turning off the rest."))],
  [classificar(L("Para cada aviso, o que resolve: notificação local agendada no aparelho ou push vinda do servidor?", "For each alert, which fits: a local notification scheduled on the device or a push from the server?"),
     [("local", L("Local, agendada no aparelho", "Local, scheduled on the device")), ("push", L("Push, vinda do servidor", "Push, from the server"))],
     [(L("Lembrete um dia antes de uma consulta já marcada", "Reminder one day before an appointment already booked"), "local"),
      (L("Aviso de que o posto remarcou a consulta para outro dia", "Alert that the health post moved the appointment to another day"), "push"),
      (L("Lembrete diário de tomar o remédio às 8h", "Daily reminder to take the medicine at 8:00"), "local"),
      (L("Aviso de que o pedido da padaria ficou pronto", "Alert that the bakery order is ready"), "push"),
      (L("Ônibus 110 atrasado 15 minutos agora", "Bus 110 running 15 minutes late right now"), "push"),
      (L("Lembrete duas horas antes da retirada que a própria pessoa marcou", "Reminder two hours before the pick-up the person booked themselves"), "local")],
     L("Se o aparelho **já sabe quando**, a notificação é **local**: não depende de rede nem de servidor. Se a novidade **acontece fora do aparelho** (o posto remarcou, o forno terminou, o ônibus atrasou), só o servidor sabe, e o caminho é **push**. Um app de verdade usa os dois, e reagenda o local quando chega uma push de remarcação.", "If the device **already knows when**, the notification is **local**: it needs no network or server. If the news **happens outside the device** (the post rescheduled, the oven finished, the bus is late), only the server knows, and the route is **push**. A real app uses both, and reschedules the local one when a rescheduling push arrives."),
     [L("Quem sabe primeiro que aquilo aconteceu: o aparelho ou o servidor?", "Who knows first that it happened: the device or the server?"), L("Hora marcada com antecedência cabe no aparelho.", "A time set in advance fits on the device.")]),
   dart(L("Escreva `agendarLembrete`. Regras: o lembrete sai **24 h antes** da consulta. Se isso cair entre **22h e 7h** no relógio da pessoa (22h conta, 7h não), ele é **antecipado para as 21h** da noite anterior a esse horário. Se o lembrete calculado **já passou**, avise **2 h antes** da consulta, desde que isso ainda esteja no futuro; senão, `null`. Tudo entra e sai em UTC; o `fuso` diz quanto o relógio da pessoa está à frente de UTC (Kora: −3 h; Manaus: −4 h).",
          "Write `agendarLembrete`. Rules: the reminder goes out **24 h before** the appointment. If that falls between **22:00 and 07:00** on the person's clock (22:00 counts, 07:00 doesn't), it's **brought forward to 21:00** on the evening before that time. If the calculated reminder **has already passed**, alert **2 h before** the appointment, as long as that's still in the future; otherwise, `null`. Everything goes in and out in UTC; `fuso` says how far the person's clock is ahead of UTC (Kora: −3 h; Manaus: −4 h)."),
     COD_LEMBRETE_INI,
     [teste(L("Consulta às 9h de Kora: lembrete às 9h do dia anterior", "Appointment at 9:00 Kora time: reminder at 9:00 the day before"), "mostrar(agendarLembrete(DateTime.utc(2026, 12, 10, 12), DateTime.utc(2026, 12, 1), const Duration(hours: -3)))", "2026-12-09T12:00:00.000Z"),
      teste(L("Às 7h em ponto já pode", "At 7:00 sharp it's allowed"), "mostrar(agendarLembrete(DateTime.utc(2026, 12, 10, 10), DateTime.utc(2026, 12, 1), const Duration(hours: -3)))", "2026-12-09T10:00:00.000Z"),
      teste(L("Consulta às 6h30: vai para as 21h de duas noites antes", "Appointment at 6:30: moves to 21:00 two evenings before"), "mostrar(agendarLembrete(DateTime.utc(2026, 12, 10, 9, 30), DateTime.utc(2026, 12, 1), const Duration(hours: -3)))", "2026-12-09T00:00:00.000Z"),
      teste(L("Consulta às 23h: vai para as 21h da véspera", "Appointment at 23:00: moves to 21:00 the day before"), "mostrar(agendarLembrete(DateTime.utc(2026, 12, 11, 2), DateTime.utc(2026, 12, 1), const Duration(hours: -3)))", "2026-12-10T00:00:00.000Z"),
      teste(L("Em Manaus, o mesmo instante cai às 6h30 e é antecipado", "In Manaus, the same instant falls at 6:30 and is brought forward"), "mostrar(agendarLembrete(DateTime.utc(2026, 12, 10, 10, 30), DateTime.utc(2026, 12, 1), const Duration(hours: -4)))", "2026-12-09T01:00:00.000Z"),
      teste(L("Marcou em cima da hora: 2 h antes", "Booked at short notice: 2 h before"), "mostrar(agendarLembrete(DateTime.utc(2026, 12, 10, 12), DateTime.utc(2026, 12, 10, 8), const Duration(hours: -3)))", "2026-12-10T10:00:00.000Z"),
      teste(L("Antecipado para um horário que já passou: 2 h antes", "Brought forward to a time already past: 2 h before"), "mostrar(agendarLembrete(DateTime.utc(2026, 12, 10, 9, 30), DateTime.utc(2026, 12, 9, 3), const Duration(hours: -3)))", "2026-12-10T07:30:00.000Z"),
      teste(L("Falta menos de 2 h: sem lembrete", "Less than 2 h left: no reminder"), "mostrar(agendarLembrete(DateTime.utc(2026, 12, 10, 12), DateTime.utc(2026, 12, 10, 11), const Duration(hours: -3)))", "sem lembrete")],
     COD_LEMBRETE_SOL,
     L("O truque é separar **instante** de **relógio**: o instante (UTC) é o mesmo no mundo todo; a hora que a pessoa vê é o instante **mais o fuso**. A regra do silêncio é decidida no relógio dela e convertida de volta para UTC. Aqui o fuso é um número fixo; no app de verdade, use o pacote **timezone** com a zona da pessoa (como `America/Manaus`) e o `zonedSchedule` do flutter_local_notifications, porque onde há horário de verão o deslocamento muda ao longo do ano. E reagende os lembretes quando a consulta mudar ou o fuso do aparelho mudar.",
       "The trick is to separate **instant** from **clock**: the instant (UTC) is the same worldwide; the time the person sees is the instant **plus the offset**. The quiet-hours rule is decided on their clock and converted back to UTC. Here the offset is a fixed number; in the real app, use the **timezone** package with the person's zone (such as `America/Manaus`) and flutter_local_notifications' `zonedSchedule`, because where there's daylight saving the offset changes through the year. And reschedule reminders when the appointment changes or the device's time zone does."),
     [L("Separe instante de relógio: decida a regra do silêncio na hora que a pessoa vê (o instante mais o fuso) e converta o resultado de volta para UTC.", "Separate instant from clock: decide the quiet-hours rule on the time the person sees (the instant plus the offset) and convert the result back to UTC."),
      L("A madrugada antes das 7h pertence à noite do dia anterior. Só depois de ajustar o horário confira se ele já passou, e aí tente o aviso de 2 h.", "The small hours before 7:00 belong to the previous evening. Only after adjusting the time check whether it has already passed, and then try the 2 h alert.")]),
   escolha(L("Quem comprou celular novo, com Android 15, não recebe lembrete nenhum. O app mira o Android 16 e nunca pediu nada. O que falta?", "People who bought a new phone, with Android 15, get no reminders at all. The app targets Android 16 and never asked for anything. What's missing?"),
     [(L("Declarar e pedir a permissão POST_NOTIFICATIONS quando a pessoa liga os lembretes", "Declare and request the POST_NOTIFICATIONS permission when the person turns reminders on"), True, L("Isso: desde o Android 13, mostrar notificação é permissão de tempo de execução, e em instalação nova ela começa desligada.", "Right: since Android 13, showing notifications is a runtime permission, and on a new install it starts off.")),
      (L("Trocar a notificação local por push do FCM, que o Android 13 em diante não bloqueia", "Swap the local notification for an FCM push, which Android 13 onwards doesn't block"), False, L("A permissão vale para qualquer notificação mostrada, venha de onde vier.", "The permission applies to any notification shown, wherever it comes from.")),
      (L("Pedir a permissão de alarme exato, já que lembrete de consulta tem hora marcada", "Request the exact alarm permission, since an appointment reminder has a set time"), False, L("Alarme exato muda a precisão do disparo, não a licença para mostrar; e um lembrete de véspera não precisa de precisão de segundos.", "Exact alarms change how precisely it fires, not the licence to show it; and a day-before reminder doesn't need to-the-second precision."))],
     L("No **Android 13+**, notificação é uma **permissão em tempo de execução** (POST_NOTIFICATIONS), com as mesmas regras da câmera: pedir **no contexto** (quando a pessoa liga os lembretes), explicar antes e ter plano B. Já o **alarme exato** é outra coisa, restrita desde o Android 14 a apps de despertador e agenda; para um lembrete de véspera, o agendamento **inexato** (alguns minutos de folga) basta.", "On **Android 13+**, notifications are a **runtime permission** (POST_NOTIFICATIONS), with the same rules as the camera: ask **in context** (when the person turns reminders on), explain first and have a plan B. The **exact alarm** is something else, restricted since Android 14 to alarm-clock and calendar apps; for a day-before reminder, **inexact** scheduling (a few minutes of slack) is enough."),
     [L("O que mudou no Android 13 para notificações?", "What changed in Android 13 for notifications?"), L("Precisão de disparo e licença para mostrar são a mesma coisa?", "Are firing precision and the licence to show the same thing?")]),
   ordenar(L("Ponha em ordem o caminho de uma push de \"consulta remarcada\" até o iPhone da Dona Lurdes.", "Put in order the path of a \"appointment rescheduled\" push to Dona Lurdes's iPhone."),
     [L("O app pede autorização de alertas, no momento em que ela liga os avisos", "The app asks for alert authorisation, when she turns alerts on"),
      L("O iPhone registra o app no APNs e o SDK do Firebase obtém o token do FCM", "The iPhone registers the app with APNs and the Firebase SDK gets the FCM token"),
      L("O app envia o token ao servidor do posto, ligado à conta dela", "The app sends the token to the health post's server, tied to her account"),
      L("O posto remarca a consulta e o servidor chama a API do FCM com aquele token", "The post reschedules the appointment and the server calls the FCM API with that token"),
      L("O FCM entrega pelo APNs, e o iPhone mostra o aviso", "FCM delivers through APNs, and the iPhone shows the alert")],
     L("Primeiro a **licença** (autorização), depois o **endereço** (registro no APNs e token do FCM), o **cadastro** do endereço no servidor, o **envio** pelo FCM e a **entrega** pelo APNs. O token pode mudar (reinstalação, restauração): o app escuta a troca e manda o novo ao servidor.", "First the **licence** (authorisation), then the **address** (APNs registration and FCM token), **registering** that address on the server, **sending** through FCM and **delivery** through APNs. The token can change (reinstall, restore): the app listens for the change and sends the new one to the server."),
     [L("Sem autorização, o aviso não aparece; sem token, o servidor não acha o aparelho.", "Without authorisation, the alert won't show; without a token, the server can't find the device."), L("No iPhone, quem entrega de fato é o serviço da Apple.", "On iPhone, Apple's service is what actually delivers.")]),
   dart(L("A push de \"consulta remarcada\" chega, a Dona Lurdes toca nela e o app abre na tela inicial, não na consulta. Escreva as duas partes. `rotaDaNotificacao`: `consulta` com `id` → `/consultas/<id>`; `pedido` com `id` e `loja` (`padaria` ou `farmacia`) → `/pedidos/<loja>/<id>`; `ofertas` → `/ofertas`. O `id` só vale se for **texto com até 9 dígitos**; qualquer outra coisa (tipo desconhecido, link, id com barra, número em vez de texto) → `/`. E `configurarAberturas`, que leva para a rota certa nos **dois** jeitos de abrir pela notificação: com o app **fechado** e com o app **em segundo plano**.",
          "The \"appointment rescheduled\" push arrives, Dona Lurdes taps it and the app opens on the home screen, not on the appointment. Write both parts. `rotaDaNotificacao`: `consulta` with `id` → `/consultas/<id>`; `pedido` with `id` and `loja` (`padaria` or `farmacia`) → `/pedidos/<loja>/<id>`; `ofertas` → `/ofertas`. The `id` only counts if it's **text with up to 9 digits**; anything else (unknown type, a link, an id with a slash, a number instead of text) → `/`. And `configurarAberturas`, which leads to the right route in **both** ways of opening from the notification: with the app **closed** and with the app **in the background**."),
     COD_PUSH_INI,
     [teste(L("Consulta remarcada", "Rescheduled appointment"), "rotaDaNotificacao({'tipo': 'consulta', 'id': '381'})", "/consultas/381"),
      teste(L("Pedido pronto na farmácia", "Order ready at the pharmacy"), "rotaDaNotificacao({'tipo': 'pedido', 'loja': 'farmacia', 'id': '77'})", "/pedidos/farmacia/77"),
      teste(L("Ofertas", "Offers"), "rotaDaNotificacao({'tipo': 'ofertas'})", "/ofertas"),
      teste(L("Id com barras não monta caminho", "An id with slashes builds no path"), "rotaDaNotificacao({'tipo': 'consulta', 'id': '381/../../conta/apagar'})", "/"),
      teste(L("Loja que não existe", "A store that doesn't exist"), "rotaDaNotificacao({'tipo': 'pedido', 'loja': 'banco', 'id': '5'})", "/"),
      teste(L("Link de fora é ignorado", "An outside link is ignored"), "rotaDaNotificacao({'tipo': 'link', 'url': 'https://premio.example'})", "/"),
      teste(L("Id que não é texto", "An id that isn't text"), "rotaDaNotificacao({'tipo': 'consulta', 'id': 381})", "/"),
      teste(L("Payload vazio", "Empty payload"), "rotaDaNotificacao({})", "/"),
      teste(L("App fechado, aberto pela notificação", "Closed app, opened from the notification"), "await abrir(inicial: const Mensagem({'tipo': 'consulta', 'id': '12'}))", "/consultas/12"),
      teste(L("App em segundo plano", "App in the background"), "await abrir(depois: const [Mensagem({'tipo': 'ofertas'})])", "/ofertas"),
      teste(L("Aberto pelo ícone: não navega", "Opened from the icon: no navigation"), "await abrir()", "(nenhuma)"),
      teste(L("As duas portas na mesma sessão", "Both doors in the same session"), "await abrir(inicial: const Mensagem({'tipo': 'consulta', 'id': '12'}), depois: const [Mensagem({'tipo': 'ofertas'})])", "/consultas/12 /ofertas")],
     COD_PUSH_SOL,
     L("Tocar numa notificação é uma **porta de entrada**, como o deep link do mundo 6, e o payload é **dado de fora**: pode estar velho, vir de uma versão antiga do servidor ou ser montado por alguém. Por isso o app aceita só os tipos que conhece e só monta a rota com um id que passa na validação; o resto cai na tela inicial, sem estourar. No FCM, os valores de `data` chegam como texto, então um número ali já é sinal de payload errado. E são duas portas: `getInitialMessage()` devolve a notificação que abriu o app **fechado** (uma vez só), e `onMessageOpenedApp` avisa quando ela traz o app de **segundo plano**. Quem trata só uma delas tem metade dos toques caindo na tela errada.",
       "Tapping a notification is an **entry point**, like world 6's deep link, and the payload is **outside data**: it may be stale, come from an old server version or be crafted by someone. So the app accepts only the types it knows and builds the route only with an id that passes validation; everything else lands on the home screen, without blowing up. In FCM, `data` values arrive as text, so a number there already signals a bad payload. And there are two doors: `getInitialMessage()` returns the notification that opened the **closed** app (just once), and `onMessageOpenedApp` tells you when it brings the app back from the **background**. Handle only one and half the taps land on the wrong screen."),
     [L("Trate o payload como dado de fora: decida pelo tipo, e só use o id depois de conferir que ele é texto e só tem dígitos.", "Treat the payload as outside data: decide by type, and only use the id after checking it's text made only of digits."),
      L("O app pode estar fechado de vez ou só parado quando a pessoa toca; cada situação chega por um caminho diferente.", "The app may be fully closed or just paused when the person taps; each situation arrives by a different path.")],
     preludio=PRE_PUSH),
   escolha(L("Com os dois canais abaixo, a Dona Lurdes desligou só as ofertas. Antes, com um canal só, o que ela fez?", "With the two channels below, Dona Lurdes turned off only the offers. Before, with a single channel, what did she do?"),
     [(L("Desligou tudo, inclusive os lembretes de consulta, porque não dava para separar", "Turned off everything, including appointment reminders, because they couldn't be separated"), True, L("Isso: com um canal só, calar as ofertas cala o lembrete junto.", "Right: with a single channel, silencing offers silences the reminder too.")),
      (L("Silenciou as ofertas pelo modo Não Perturbe, que deixa passar só o que é importante", "Silenced the offers with Do Not Disturb, which lets through only what matters"), False, L("O Não Perturbe não sabe o que é oferta e o que é consulta: ele olha o canal e a importância.", "Do Not Disturb doesn't know offers from appointments: it looks at the channel and its importance.")),
      (L("Pediu à padaria para mandar menos ofertas, e o app reduziu o volume do canal sozinho", "Asked the bakery to send fewer offers, and the app turned the channel volume down on its own"), False, L("O app não muda sozinho o canal que a pessoa ajustou; só ela muda.", "The app can't change a channel the person adjusted on its own; only she can."))],
     L("No Android, **canal** é a unidade de controle da pessoa. Separe por **tipo e importância** (consultas em alta, ofertas em baixa), dê nomes claros e mande pouco. Quem abusa perde o canal inteiro, e com ele o aviso que importava.", "On Android, the **channel** is the person's unit of control. Separate by **type and importance** (appointments high, offers low), give clear names and send little. Abuse it and you lose the whole channel, and with it the alert that mattered."),
     [L("Num canal só, dá para desligar só uma parte?", "With a single channel, can you turn off just one part?"), L("O que ela perdeu junto com as ofertas?", "What did she lose along with the offers?")],
     contexto=codigo(COD_CANAIS, titulo=L("Canais do app de serviços", "The services app's channels"))),
   tela(L("A tela **Lembretes** tem um interruptor **Lembrar consultas**, mas tocar nele não muda nada: o interruptor não liga. Conserte, e quando os lembretes estiverem ligados mostre logo abaixo a promessa do app: **Avisamos 24 horas antes, nunca entre 22h e 7h.** O jogo vai tocar no interruptor e conferir o que aparece.",
          "The **Lembretes** screen has a **Lembrar consultas** switch, but tapping it changes nothing: the switch won't turn on. Fix it, and when reminders are on, show the app's promise right below: **Avisamos 24 horas antes, nunca entre 22h e 7h.** The game will tap the switch and check what appears."),
     COD_LEMBRETES_INI, "TelaLembretes",
     [{"tipo": "existe", "filtro": {"w": "Switch", "value": True}, "rotulo": L("Depois do toque, o interruptor está ligado.", "After the tap, the switch is on.")},
      {"tipo": "textos", "textos": ["Avisamos 24 horas antes"]},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2}],
     COD_LEMBRETES_SOL,
     L("Mudar o campo sem `setState` muda o valor guardado, mas o Flutter não fica sabendo que precisa redesenhar: o interruptor continua desligado na tela. Com `setState`, o `build` roda de novo, o interruptor liga e a promessa aparece. No app de verdade, é nesse toque (e não na abertura) que o app pede POST_NOTIFICATIONS, com a promessa servindo de explicação.",
       "Changing the field without `setState` changes the stored value, but Flutter never learns it must redraw: the switch stays off on screen. With `setState`, `build` runs again, the switch turns on and the promise appears. In the real app, this tap (not app launch) is when the app requests POST_NOTIFICATIONS, with the promise serving as the explanation."),
     [L("O valor mudou, mas quem avisou o Flutter que a tela precisa ser desenhada de novo?", "The value changed, but who told Flutter the screen must be drawn again?"),
      L("A frase só deve existir quando o interruptor está ligado; dentro de uma lista de filhos dá para incluir um widget condicionalmente.", "The sentence should only exist when the switch is on; inside a list of children you can include a widget conditionally.")],
     toques=["Lembrar consultas"])],
  escolha(L("A farmácia quer um lembrete diário do remédio às 8h. O Pipo agendou a primeira vez e somou 24 horas para cada dia seguinte, num aparelho de uma cidade com horário de verão. O que acontece?", "The pharmacy wants a daily medicine reminder at 8:00. Pipo scheduled the first one and added 24 hours for each following day, on a phone in a city with daylight saving. What happens?"),
     [(L("O lembrete continua às 8h, porque somar 24 horas por dia mantém o mesmo horário o ano inteiro", "The reminder stays at 8:00, because adding 24 hours a day keeps the same time the whole year round"), False, L("No dia em que o relógio muda, aquele dia tem 23 ou 25 horas.", "On the day the clocks change, that day has 23 or 25 hours.")),
      (L("Depois da troca de horário, chega às 7h ou às 9h; o certo é repetir pela hora do relógio", "After the clocks change, it arrives at 7:00 or 9:00; the right way is to repeat by clock time"), True, L("Isso: repetir \"todo dia às 8h\" na zona da pessoa (matchDateTimeComponents) acompanha a troca.", "Right: repeating \"every day at 8:00\" in the person's zone (matchDateTimeComponents) follows the change.")),
      (L("O sistema corrige sozinho, porque a notificação agendada segue o relógio do aparelho", "The system fixes it on its own, because a scheduled notification follows the device clock"), False, L("Agendar \"daqui a 24 horas\" fixa um instante, e o sistema dispara naquele instante.", "Scheduling \"24 hours from now\" fixes an instant, and the system fires at that instant."))],
     L("Mesma ideia, outro caso: **instante** não é **hora do relógio**. Lembrete que repete pela hora do relógio usa a **zona** (pacote timezone) e repete pelo **horário** (`matchDateTimeComponents: DateTimeComponents.time`), não por somas de 24 horas.", "Same idea, another case: an **instant** is not a **clock time**. A reminder that repeats by clock time uses the **zone** (timezone package) and repeats by **time of day** (`matchDateTimeComponents: DateTimeComponents.time`), not by adding 24 hours."),
     [L("Quantas horas tem o dia da troca de horário?", "How many hours does the clock-change day have?"), L("A pessoa quer o lembrete num instante fixo ou às 8h?", "Does the person want the reminder at a fixed instant or at 8:00?")]),
  L("Hora **conhecida no aparelho** é notificação **local**; novidade **do servidor** é **push** (FCM, e APNs no iPhone). No Android 13+, peça **POST_NOTIFICATIONS** no contexto. Informe o `androidScheduleMode`, reagende depois do **reboot** e lembre do teto de **64** pendentes no iOS. Guarde o instante em **UTC** e calcule no **fuso** da pessoa, sem madrugada. **Canais** separados e pouca mensagem.", "A time **known on the device** is a **local** notification; news **from the server** is **push** (FCM, and APNs on iPhone). On Android 13+, request **POST_NOTIFICATIONS** in context. Set `androidScheduleMode`, reschedule after a **reboot** and remember iOS's cap of **64** pending. Store the instant in **UTC** and work it out in the person's **zone**, never in the small hours. Separate **channels** and few messages."),
  [linha(L("A farmácia agendou o lembrete do remédio para os próximos 90 dias. No Android funciona; no iPhone, os lembretes param depois de umas duas semanas. Qual linha causa isso?", "The pharmacy scheduled the medicine reminder for the next 90 days. On Android it works; on iPhone, reminders stop after about two weeks. Which line causes it?"),
     COD_90_DIAS, 2,
     L("O iOS guarda **no máximo 64** notificações pendentes por app: das 90 agendadas uma a uma, as que passam do limite são descartadas. Para algo diário, agende **uma** notificação que repete pela hora do relógio (`matchDateTimeComponents: DateTimeComponents.time`), ou reagende poucas de cada vez quando o app abrir. Somar dias com `Duration` ainda tem o problema do horário de verão.",
       "iOS keeps **at most 64** pending notifications per app: of the 90 scheduled one by one, those past the limit are dropped. For something daily, schedule **one** notification that repeats by clock time (`matchDateTimeComponents: DateTimeComponents.time`), or reschedule a few at a time when the app opens. Adding days with `Duration` also has the daylight-saving problem."),
     [L("Um dos sistemas tem um teto de notificações pendentes por app.", "One of the systems has a cap on pending notifications per app."), L("Quantas este laço agenda de uma vez?", "How many does this loop schedule at once?")],
     porques={7: L("O modo inexato está certo para um lembrete de remédio e é exigido pelo pacote; não para depois de duas semanas.", "Inexact mode is right for a medicine reminder and is required by the package; it doesn't stop after two weeks."),
              5: L("Somar dias tem o problema do horário de verão, mas não faria os avisos sumirem só no iPhone.", "Adding days has the daylight-saving problem, but wouldn't make alerts vanish only on iPhone.")}),
   escolha(L("O servidor do posto manda a push, mas só o iPhone do Seu Anselmo não recebe; os Android recebem. O app pediu autorização e ele aceitou. Qual a suspeita mais forte?", "The post's server sends the push, but only Seu Anselmo's iPhone doesn't get it; Androids do. The app asked for authorisation and he accepted. What's the strongest suspect?"),
     [(L("Projeto iOS sem a capacidade de push, ou a chave do APNs fora do Firebase", "An iOS project without the push capability, or the APNs key missing from Firebase"), True, L("Isso: no iPhone, o FCM depende do APNs, e sem a chave ele não tem como entregar.", "Right: on iPhone, FCM depends on APNs, and without the key it can't deliver.")),
      (L("O canal de notificação do Android configurado com importância baixa demais", "The Android notification channel set to an importance that's too low"), False, L("Canal é coisa do Android; o problema está só no iPhone.", "Channels are an Android thing; the problem is only on iPhone.")),
      (L("A permissão POST_NOTIFICATIONS esquecida no AndroidManifest do projeto", "The POST_NOTIFICATIONS permission left out of the project's AndroidManifest"), False, L("Os Android recebem, então o manifesto está certo.", "The Androids receive, so the manifest is fine."))],
     L("Falha **só no iPhone**, com autorização dada: olhe o elo da Apple, **APNs** (capacidade de push no Xcode e chave cadastrada no Firebase).", "Failure **only on iPhone**, with authorisation granted: look at Apple's link, **APNs** (push capability in Xcode and the key registered in Firebase)."),
     [L("O que só o iPhone tem no caminho?", "What does only the iPhone have on the path?"), L("Quem entrega a mensagem no iOS?", "Who delivers the message on iOS?")])],
  resumo=L("Os lembretes de consulta chegam de madrugada, fora do fuso, ou nem chegam, e as ofertas no mesmo canal fizeram a vila desligar tudo.", "Appointment reminders arrive in the small hours, in the wrong time zone, or not at all, and offers on the same channel made the village turn everything off.")))

# ---------- m10d · código nativo e segundo plano ----------

COD_CANAL_NOME = """// lib/impressora.dart
const _canal = MethodChannel('vila.kora/impressora');

Future<String> imprimir(Map<String, Object?> dados) async {
  final id = await _canal.invokeMethod<String>('imprimir', dados);
  return id ?? '';
}

// android/app/src/main/kotlin/vila/kora/MainActivity.kt
override fun configureFlutterEngine(engine: FlutterEngine) {
  super.configureFlutterEngine(engine)
  MethodChannel(engine.dartExecutor.binaryMessenger, "vila.kora/impresora")
    .setMethodCallHandler { chamada, resultado ->
      if (chamada.method == "imprimir") {
        resultado.success(Impressora.imprimir(chamada.arguments))
      } else {
        resultado.notImplemented()
      }
    }
}"""

PRE_IMPRIMIR = """class ErroPlataforma implements Exception {
  final String code;
  ErroPlataforma(this.code);
}

class ErroSemPlugin implements Exception {}

abstract interface class Canal {
  /// Como um MethodChannel: os argumentos só podem ser texto, número, bool, null, lista ou mapa.
  Future<Object?> invocar(String metodo, Map<String, Object?> args);
}

class Comprovante {
  final String nome;
  final String vacina;
  final DateTime data;
  Comprovante(this.nome, this.vacina, this.data);
}

// dublê usado pelos testes
class CanalFalso implements Canal {
  final List<Object> respostas; // texto = id impresso; ErroPlataforma ou ErroSemPlugin = lança
  final chamadas = <String>[];
  int _i = 0;
  CanalFalso(this.respostas);
  Future<Object?> invocar(String metodo, Map<String, Object?> args) async {
    for (final v in args.values) {
      if (v != null && v is! String && v is! int && v is! double && v is! bool) {
        throw ArgumentError('o canal não sabe codificar $v');
      }
    }
    chamadas.add('$metodo ${args['nome']} ${args['vacina']} ${args['data']}');
    final r = respostas[_i < respostas.length - 1 ? _i++ : respostas.length - 1];
    if (r is ErroPlataforma) throw r;
    if (r is ErroSemPlugin) throw r;
    return r;
  }
}

final comp = Comprovante('Lurdes', 'Gripe', DateTime.utc(2026, 12, 10, 9));

Future<String> registro(List<Object> respostas) async {
  final f = CanalFalso(respostas);
  final s = await imprimir(f, comp);
  return '$s | ${f.chamadas.length}';
}"""

COD_IMPRIMIR_INI = """/// Devolve 'ok:<id>', 'sem_papel', 'indisponivel' ou 'erro:<code>'.
Future<String> imprimir(Canal c, Comprovante comp) async {
  final r = await c.invocar('imprimir', {'nome': comp.nome, 'vacina': comp.vacina, 'data': comp.data});
  return 'ok:$r';
}"""

COD_IMPRIMIR_SOL = COD_IMPRIMIR_INI.replace("""Future<String> imprimir(Canal c, Comprovante comp) async {
  final r = await c.invocar('imprimir', {'nome': comp.nome, 'vacina': comp.vacina, 'data': comp.data});
  return 'ok:$r';
}""", """Future<String> imprimir(Canal c, Comprovante comp) async {
  // DateTime não passa pelo canal: vai como texto ISO 8601, em UTC
  final args = <String, Object?>{'nome': comp.nome, 'vacina': comp.vacina, 'data': comp.data.toUtc().toIso8601String()};
  var tentativas = 0;
  while (true) {
    tentativas++;
    try {
      final r = await c.invocar('imprimir', args);
      return 'ok:$r';
    } on ErroSemPlugin {
      return 'indisponivel';
    } on ErroPlataforma catch (e) {
      if (e.code == 'SEM_PAPEL') return 'sem_papel';
      if (e.code != 'OCUPADA' || tentativas == 2) return 'erro:${e.code}';
    }
  }
}""")
assert COD_IMPRIMIR_SOL != COD_IMPRIMIR_INI

COD_ONDE_INI = """class Tarefa {
  final bool pessoaVendo;   // a pessoa começou agora e acompanha (progresso, mapa, áudio)
  final bool adiavel;       // pode esperar o sistema escolher a hora (Wi-Fi, carregando)
  final DateTime? avisarEm; // só precisa avisar numa hora marcada
  final int minutos;        // duração estimada
  final String tipo;        // 'upload', 'localizacao', 'audio' ou 'outro'
  const Tarefa({this.pessoaVendo = false, this.adiavel = false, this.avisarEm, this.minutos = 1, this.tipo = 'outro'});
}

/// Onde a tarefa roda no Android 14 ou mais novo:
/// 'notificacao', 'fgs:location', 'fgs:mediaPlayback', 'fgs:shortService', 'uidt', 'workmanager' ou 'app'.
String ondeRodar(Tarefa t) {
  return 'app';
}"""

COD_ONDE_SOL = COD_ONDE_INI.replace("""String ondeRodar(Tarefa t) {
  return 'app';
}""", """String ondeRodar(Tarefa t) {
  if (t.avisarEm != null) return 'notificacao';
  if (t.pessoaVendo) {
    switch (t.tipo) {
      case 'localizacao':
        return 'fgs:location';
      case 'audio':
        return 'fgs:mediaPlayback';
      case 'upload':
        if (t.minutos <= 3) return 'fgs:shortService';
        return 'uidt'; // job de transferência iniciada pelo usuário, no lugar do dataSync
    }
    return 'app';
  }
  if (t.adiavel) return 'workmanager';
  return 'app';
}""")
assert COD_ONDE_SOL != COD_ONDE_INI

COD_SERVICO = """<manifest xmlns:android="http://schemas.android.com/apk/res/android">
  <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
  <uses-permission android:name="android.permission.FOREGROUND_SERVICE_DATA_SYNC"/>
  <application android:label="Posto de Kora">
    <service
      android:name=".EnvioDeFotos"
      android:exported="false"/>
  </application>
</manifest>"""

M.append(missao("m10d", 10, L("O app que conversa com o sistema", "The app that talks to the system"), "koala",
  L("O posto de saúde de Kora tem três pedidos para o app. Imprimir o comprovante de vacina na impressora térmica do balcão, que só tem biblioteca em Kotlin e Swift. Mostrar a próxima vacina num widget na tela inicial. E sincronizar a fila de vacinas de madrugada, quando o Wi-Fi do posto está livre. O Pipo já tentou o terceiro com um `Timer.periodic` no Dart: funciona com o app aberto e morre minutos depois de a tela apagar. No Android 14 do tablet, a versão com serviço em primeiro plano fecha na hora, com `MissingForegroundServiceTypeException`.",
    "Kora's health post has three requests for the app. Print the vaccine receipt on the counter's thermal printer, which only has a Kotlin and Swift library. Show the next vaccine in a home-screen widget. And sync the vaccine queue in the small hours, when the post's Wi-Fi is free. Pipo already tried the third one with a `Timer.periodic` in Dart: it works with the app open and dies minutes after the screen goes off. On the tablet's Android 14, the version with a foreground service crashes at once, with `MissingForegroundServiceTypeException`."),
  L("O Flutter conversa com o código nativo por **platform channels**: um `MethodChannel` com nome único manda o método e os argumentos, codificados pelo **StandardMessageCodec** (texto, número, bool, null, listas, mapas e bytes; `DateTime` não passa), e a resposta volta como `Future`. Do outro lado, Kotlin ou Swift respondem com sucesso, erro (que chega como `PlatformException`, com um `code`) ou \"não implementado\"; se ninguém registrou aquele canal, o Dart recebe `MissingPluginException`. Escrever os dois lados à mão é frágil, porque o nome de um argumento pode mudar de um lado só. O **Pigeon** gera o contrato tipado nos dois lados a partir de uma interface em Dart, e o erro vira erro de compilação. Juntando a parte Dart com a nativa num pacote, nasce um **plugin**. Para bibliotecas em C há o `dart:ffi` (com o ffigen) e, para Java e Kotlin, o JNIgen, que chamam o nativo sem canal. Já o **segundo plano** é decisão do sistema, não do app. No Android, trabalho que pode esperar vai para o **WorkManager**, que respeita condições (Wi-Fi, carregando), sobrevive ao reinício e não roda periódico abaixo de 15 minutos. Trabalho que a pessoa **está vendo agora** (um envio com barra de progresso, navegação, áudio) é um **serviço em primeiro plano** com notificação, e desde o Android 14 todo serviço declara o seu **tipo** no manifesto (`dataSync`, `location`, `mediaPlayback`, `shortService`), com a permissão daquele tipo. Para um envio longo que a **própria pessoa iniciou** e acompanha, o Android 14 trouxe o **job de transferência iniciada pelo usuário** (user-initiated data transfer, pelo JobScheduler, agendado com o app visível, com notificação e sem cota de standby). O Android recomenda migrar para ele, ou para o WorkManager, o que hoje roda como serviço do tipo `dataSync`, que no Android 15 ganhou teto de 6 horas por dia. No iOS não há serviço em primeiro plano: o **BGTaskScheduler** roda tarefas curtas (refresh) ou longas (processing) quando o sistema achar melhor, sem garantia, e quem fecha o app à força no seletor impede as duas. Hora marcada só para avisar é **notificação agendada**. E o **widget da tela inicial** é desenhado pelo sistema (SwiftUI no iOS, Jetpack Glance no Android): o pacote home_widget guarda os dados num lugar compartilhado e pede a atualização.",
    "Flutter talks to native code through **platform channels**: a `MethodChannel` with a unique name sends the method and arguments, encoded by the **StandardMessageCodec** (text, numbers, bools, null, lists, maps and bytes; `DateTime` doesn't pass), and the reply comes back as a `Future`. On the other side, Kotlin or Swift answer with success, an error (which arrives as a `PlatformException`, with a `code`) or \"not implemented\"; if nobody registered that channel, Dart gets a `MissingPluginException`. Writing both sides by hand is fragile, because an argument name can change on one side only. **Pigeon** generates the typed contract on both sides from a Dart interface, and the mistake becomes a compile error. Packaging the Dart part with the native one gives you a **plugin**. For C libraries there's `dart:ffi` (with ffigen) and, for Java and Kotlin, JNIgen, which call native code without a channel. **Background** work, though, is the system's call, not the app's. On Android, work that can wait goes to **WorkManager**, which honours conditions (Wi-Fi, charging), survives reboots and won't run periodic work under 15 minutes. Work the person **is watching right now** (an upload with a progress bar, navigation, audio) is a **foreground service** with a notification, and since Android 14 every service declares its **type** in the manifest (`dataSync`, `location`, `mediaPlayback`, `shortService`), with that type's permission. For a long upload that the **person started** and is following, Android 14 added the **user-initiated data transfer job** (through JobScheduler, scheduled while the app is visible, with a notification and no standby quota). Android recommends moving what runs today as a `dataSync` service to it, or to WorkManager; on Android 15, `dataSync` got a 6-hour daily cap. iOS has no foreground service: **BGTaskScheduler** runs short (refresh) or long (processing) tasks whenever the system sees fit, with no guarantee, and force-quitting the app in the switcher prevents both. A set time that only needs an alert is a **scheduled notification**. And the **home-screen widget** is drawn by the system (SwiftUI on iOS, Jetpack Glance on Android): the home_widget package stores the data in a shared place and requests the update."),
  [termo(L("Platform channel", "Platform channel"), L("Canal com nome único por onde o Dart chama Kotlin ou Swift e recebe a resposta.", "A uniquely named channel through which Dart calls Kotlin or Swift and gets the reply.")),
   termo(L("Pigeon", "Pigeon"), L("Gerador que cria, a partir de uma interface Dart, o código tipado dos dois lados do canal.", "A generator that creates, from a Dart interface, the typed code for both sides of the channel.")),
   termo(L("Serviço em primeiro plano", "Foreground service"), L("Trabalho do Android que a pessoa percebe agora, com notificação fixa e um tipo declarado.", "Android work the person notices right now, with a persistent notification and a declared type."))],
  [classificar(L("Onde cada tarefa do app de serviços deve rodar no Android?", "Where should each task of the services app run on Android?"),
     [("work", L("WorkManager (pode esperar)", "WorkManager (can wait)")), ("fgs", L("Serviço em primeiro plano", "Foreground service")), ("uidt", L("Transferência iniciada pela pessoa", "User-initiated transfer")), ("notif", L("Notificação agendada", "Scheduled notification")), ("app", L("Com o app aberto", "With the app open"))],
     [(L("Sincronizar a fila de vacinas de madrugada, só com Wi-Fi", "Sync the vaccine queue overnight, on Wi-Fi only"), "work"),
      (L("Enviar agora as 40 fotos de receitas que a farmacêutica escolheu, com barra de progresso", "Upload now the 40 prescription photos the pharmacist picked, with a progress bar"), "uidt"),
      (L("Avisar no dia 10, às 9h, que a vacina da gripe está disponível", "Alert on the 10th at 9:00 that the flu vaccine is available"), "notif"),
      (L("Atualizar a vitrine de pães quando a pessoa abre a padaria", "Refresh the bread showcase when the person opens the bakery"), "app"),
      (L("Guiar a pé até o posto, com o mapa aberto no bolso", "Walk someone to the post, with the map running in their pocket"), "fgs"),
      (L("Apagar uma vez por semana as fotos antigas do cache", "Delete old cached photos once a week"), "work"),
      (L("Baixar agora o catálogo de vacinas de 2 GB que o enfermeiro pediu, acompanhando na notificação", "Download now the 2 GB vaccine catalogue the nurse asked for, following it in the notification"), "uidt")],
     L("A pergunta é **quem está esperando**. Se ninguém está olhando e dá para esperar, o **WorkManager** escolhe a hora (e respeita bateria e rede). Se a pessoa começou e acompanha agora, é **serviço em primeiro plano**, com notificação e tipo declarado; quando o que ela começou é uma **transferência longa de dados**, o caminho recomendado é o **job de transferência iniciada pelo usuário**. Se é só um aviso numa hora conhecida, **notificação agendada**. E o que só faz sentido com a tela na frente fica **no app**.", "The question is **who is waiting**. If nobody's watching and it can wait, **WorkManager** picks the time (and respects battery and network). If the person started it and is following it now, it's a **foreground service**, with a notification and a declared type. If it's just an alert at a known time, a **scheduled notification**. And whatever only makes sense with the screen in front stays **in the app**."),
     [L("Pergunte: a pessoa está acompanhando agora, ou dá para esperar?", "Ask: is the person following it now, or can it wait?"), L("Hora marcada só para avisar não precisa rodar código longo.", "A set time just to alert doesn't need long-running code.")]),
   linha(L("Ao tocar em **Imprimir**, o Dart recebe `MissingPluginException`. O Kotlin está compilando e a impressora funciona no app de teste do fabricante. Qual linha explica?", "On tapping **Print**, Dart gets `MissingPluginException`. The Kotlin compiles and the printer works in the manufacturer's test app. Which line explains it?"),
     COD_CANAL_NOME, 12,
     L("O canal é achado **pelo nome**, letra por letra: o Dart chama `vila.kora/impressora` e o Kotlin registrou `vila.kora/impresora`, sem um **s**. Para o Dart, ninguém atende aquele canal, e a resposta é `MissingPluginException`. É exatamente o tipo de erro que o **Pigeon** elimina, porque os dois lados saem do mesmo arquivo.", "The channel is found **by name**, letter by letter: Dart calls `vila.kora/impressora` and Kotlin registered `vila.kora/impresora`, missing an **s**. As far as Dart knows, nobody answers that channel, and the reply is `MissingPluginException`. It's exactly the kind of error **Pigeon** removes, because both sides come from the same file."),
     [L("Como o Dart encontra o outro lado do canal?", "How does Dart find the other side of the channel?"), L("Compare, letra por letra, os dois nomes.", "Compare the two names, letter by letter.")],
     porques={2: L("Esse é o nome que o Dart chama; o outro lado é que está diferente.", "That's the name Dart calls; it's the other side that differs."),
              17: L("`notImplemented` daria outro erro, e só para um método desconhecido; aqui o canal nem é encontrado.", "`notImplemented` would give a different error, and only for an unknown method; here the channel isn't even found."),
              15: L("Chamar a biblioteca do fabricante está certo; a chamada nem chega ali.", "Calling the manufacturer's library is right; the call never gets there.")}),
   dart(L("Escreva o lado Dart da impressora contra uma interface parecida com o `MethodChannel`. Regras: a data vai como **texto ISO 8601 em UTC** (o canal não sabe codificar `DateTime`); `OCUPADA` tenta **mais uma vez** e, se ocupar de novo, devolve o erro; `SEM_PAPEL` vira `sem_papel`; canal sem ninguém do outro lado (`ErroSemPlugin`) vira `indisponivel`; qualquer outro código vira `erro:<code>`; deu certo, `ok:<id>`.",
          "Write the printer's Dart side against an interface similar to `MethodChannel`. Rules: the date goes as **ISO 8601 text in UTC** (the channel can't encode `DateTime`); `OCUPADA` tries **once more** and, if busy again, returns the error; `SEM_PAPEL` becomes `sem_papel`; a channel with nobody on the other side (`ErroSemPlugin`) becomes `indisponivel`; any other code becomes `erro:<code>`; success, `ok:<id>`."),
     COD_IMPRIMIR_INI,
     [teste(L("Imprime de primeira", "Prints first time"), "await registro(['A7'])", "ok:A7 | 1"),
      teste(L("A data vai como texto ISO, em UTC", "The date goes as ISO text, in UTC"), "await (() async { final f = CanalFalso(['A7']); await imprimir(f, comp); return f.chamadas.first; })()", "imprimir Lurdes Gripe 2026-12-10T09:00:00.000Z"),
      teste(L("Ocupada: tenta de novo e imprime", "Busy: tries again and prints"), "await registro([ErroPlataforma('OCUPADA'), 'B2'])", "ok:B2 | 2"),
      teste(L("Ocupada duas vezes: desiste", "Busy twice: gives up"), "await registro([ErroPlataforma('OCUPADA'), ErroPlataforma('OCUPADA'), 'C3'])", "erro:OCUPADA | 2"),
      teste(L("Sem papel: avisa sem repetir", "Out of paper: says so without retrying"), "await registro([ErroPlataforma('SEM_PAPEL'), 'D4'])", "sem_papel | 1"),
      teste(L("Sem plugin do outro lado", "No plugin on the other side"), "await registro([ErroSemPlugin()])", "indisponivel | 1"),
      teste(L("Outro erro: devolve o código", "Another error: returns the code"), "await registro([ErroPlataforma('TAMPA_ABERTA'), 'E5'])", "erro:TAMPA_ABERTA | 1")],
     COD_IMPRIMIR_SOL,
     L("O canal é uma fronteira: tudo que passa por ele vira **mensagem**, e a mensagem só aceita tipos simples. Por isso a data vira texto ISO (em UTC, para o Kotlin e o Swift lerem igual). Do outro lado, os erros chegam como **códigos** (`PlatformException.code`), e cada código pede uma decisão: repetir o que é passageiro, explicar o que a pessoa resolve (o papel acabou) e não fingir que existe o que não existe (sem plugin). No app de verdade, o Pigeon gera esse contrato e os tipos certos dos dois lados.",
       "The channel is a border: everything crossing it becomes a **message**, and the message only accepts simple types. That's why the date becomes ISO text (in UTC, so Kotlin and Swift read it the same way). From the other side, errors arrive as **codes** (`PlatformException.code`), and each code calls for a decision: retry what's temporary, explain what the person can fix (paper ran out) and don't pretend something exists when it doesn't (no plugin). In the real app, Pigeon generates this contract and the right types on both sides."),
     [L("O teste da data quebra antes de tudo: o que o canal aceita, e como uma data vira algo que ele aceita?", "The date test breaks first of all: what does the channel accept, and how does a date become something it accepts?"),
      L("Cada erro pede uma decisão diferente; só o passageiro merece outra tentativa, e só uma.", "Each error calls for a different decision; only the temporary one deserves another attempt, and just one.")],
     preludio=PRE_IMPRIMIR),
   escolha(L("No mês seguinte, alguém renomeou no Kotlin o argumento `data` para `dataVacina`. Tudo compilou, e os comprovantes saíram sem data por uma semana. O que teria barrado isso antes do lançamento?", "The next month, someone renamed the `data` argument to `dataVacina` in Kotlin. Everything compiled, and receipts came out with no date for a week. What would have stopped this before release?"),
     [(L("Gerar o canal com o Pigeon, que tira os dois lados de um arquivo só e acusa a troca ao compilar", "Generate the channel with Pigeon, so both sides come from one file and the rename fails to compile"), True, L("Isso: com o mesmo contrato nos dois lados, a mudança num lado só nem compila.", "Right: with the same contract on both sides, a change on one side won't even compile.")),
      (L("Trocar o MethodChannel por um EventChannel, que avisa o Dart quando algo muda do outro lado", "Swap the MethodChannel for an EventChannel, which tells Dart when something changes on the other side"), False, L("EventChannel serve para fluxos de eventos (como sensores); o contrato continua escrito à mão.", "EventChannel is for event streams (like sensors); the contract is still written by hand.")),
      (L("Mandar os argumentos como um texto JSON único, que o Kotlin e o Swift decodificam do jeito deles", "Send the arguments as a single JSON text, which Kotlin and Swift decode their own way"), False, L("O nome do campo continua solto dentro do texto, e a troca segue passando em silêncio.", "The field name is still loose inside the text, and the rename still slips through silently."))],
     L("Canal escrito à mão é um contrato **implícito**: cada lado guarda os nomes de cabeça. O **Pigeon** transforma em contrato **explícito**: uma interface Dart gera o código Dart, Kotlin e Swift, com tipos. Junto com um teste de integração no aparelho, isso pega a troca antes da loja.", "A hand-written channel is an **implicit** contract: each side keeps the names in its head. **Pigeon** turns it into an **explicit** contract: one Dart interface generates the Dart, Kotlin and Swift code, with types. Together with an on-device integration test, that catches the rename before the store does."),
     [L("Quantos lugares guardam o nome do argumento hoje?", "How many places hold the argument's name today?"), L("Que ferramenta faz os dois lados nascerem do mesmo arquivo?", "Which tool makes both sides come from the same file?")]),
   dart(L("Escreva `ondeRodar`, que decide onde cada tarefa roda no Android 14 ou mais novo. Regras, nesta ordem: só avisar numa hora marcada → `notificacao`. A pessoa está vendo: localização → `fgs:location`; áudio → `fgs:mediaPlayback`; envio de até 3 minutos → `fgs:shortService`; envio mais longo → `uidt` (o job de transferência iniciada pelo usuário, que o Android recomenda no lugar do serviço `dataSync`); qualquer outra coisa que ela vê → `app`. Ninguém vendo: pode esperar → `workmanager`; senão → `app` (faça quando o app abrir).",
          "Write `ondeRodar`, which decides where each task runs on Android 14 or newer. Rules, in this order: only an alert at a set time → `notificacao`. The person is watching: location → `fgs:location`; audio → `fgs:mediaPlayback`; an upload of up to 3 minutes → `fgs:shortService`; a longer upload → `uidt` (the user-initiated data transfer job, which Android recommends instead of a `dataSync` service); anything else they're watching → `app`. Nobody watching: can wait → `workmanager`; otherwise → `app` (do it when the app opens)."),
     COD_ONDE_INI,
     [teste(L("Lembrete da vacina", "Vaccine reminder"), "ondeRodar(Tarefa(avisarEm: DateTime(2026, 12, 10, 9)))", "notificacao"),
      teste(L("Caminho a pé com o mapa", "Walking route with the map"), "ondeRodar(const Tarefa(pessoaVendo: true, tipo: 'localizacao', minutos: 20))", "fgs:location"),
      teste(L("Ouvir o aviso do posto em áudio", "Listening to the post's audio notice"), "ondeRodar(const Tarefa(pessoaVendo: true, tipo: 'audio'))", "fgs:mediaPlayback"),
      teste(L("Enviar uma receita (1 minuto)", "Upload one prescription (1 minute)"), "ondeRodar(const Tarefa(pessoaVendo: true, tipo: 'upload', minutos: 1))", "fgs:shortService"),
      teste(L("Enviar 40 fotos (20 minutos)", "Upload 40 photos (20 minutes)"), "ondeRodar(const Tarefa(pessoaVendo: true, tipo: 'upload', minutos: 20))", "uidt"),
      teste(L("Enviar o arquivo do ano inteiro (8 horas)", "Upload the whole year's archive (8 hours)"), "ondeRodar(const Tarefa(pessoaVendo: true, tipo: 'upload', minutos: 480))", "uidt"),
      teste(L("Enviar exatamente 3 minutos", "Upload exactly 3 minutes"), "ondeRodar(const Tarefa(pessoaVendo: true, tipo: 'upload', minutos: 3))", "fgs:shortService"),
      teste(L("Sincronizar de madrugada", "Sync overnight"), "ondeRodar(const Tarefa(adiavel: true, minutos: 5))", "workmanager"),
      teste(L("Nem vendo, nem adiável", "Neither watched nor deferrable"), "ondeRodar(const Tarefa())", "app")],
     COD_ONDE_SOL,
     L("O Android 14 obriga a dizer **por que** um serviço fica em primeiro plano, e o tipo precisa bater com o que a pessoa vê: mapa é `location`, áudio é `mediaPlayback`, envio curto é `shortService` (acaba em uns 3 minutos e não pede permissão extra). Para o envio longo que a pessoa iniciou, a recomendação atual do Android é o **job de transferência iniciada pelo usuário**, agendado com o app visível e com notificação, no lugar do serviço `dataSync`. O que ninguém está olhando não merece notificação fixa: vai para o **WorkManager**. No iOS a régua é parecida, com outras peças: BGTaskScheduler para o adiável e uma sessão de envio em segundo plano (URLSession) para o envio que a pessoa iniciou.",
       "Android 14 makes you say **why** a service stays in the foreground, and the type must match what the person sees: a map is `location`, audio is `mediaPlayback`, a short upload is `shortService` (it ends in about 3 minutes and needs no extra permission). For a long upload the person started, Android's current advice is the **user-initiated data transfer job**, scheduled while the app is visible and with a notification, instead of a `dataSync` service. What nobody is watching doesn't deserve a persistent notification: it goes to **WorkManager**. On iOS the rule is similar, with other pieces: BGTaskScheduler for deferrable work and a background upload session (URLSession) for an upload the person started."),
     [L("Siga a ordem das regras: a primeira pergunta é se basta um aviso; a segunda, se alguém está vendo.", "Follow the order of the rules: the first question is whether an alert is enough; the second, whether anyone is watching."),
      L("Dentro de quem está vendo, o tipo decide; e no envio, a duração separa dois destinos, com o limite de 3 minutos ficando no curto.", "Among the watched tasks, the type decides; and for uploads, the duration separates two destinations, with the 3-minute limit staying in the short one.")]),
   multipla(L("O posto quer a próxima vacina num widget da tela inicial. Quais afirmações sobre isso são verdadeiras?", "The post wants the next vaccine in a home-screen widget. Which statements about it are true?"),
     [(L("O widget é desenhado pelo sistema: SwiftUI no iOS, Jetpack Glance no Android", "The widget is drawn by the system: SwiftUI on iOS, Jetpack Glance on Android"), True),
      (L("O app grava os dados num lugar compartilhado (App Group no iOS) e pede a atualização", "The app writes the data to a shared place (an App Group on iOS) and requests the update"), True),
      (L("O sistema limita as atualizações por dia, e o widget não serve para segundos", "The system limits refreshes per day, so the widget won't do for seconds"), True),
      (L("O widget roda o mesmo `build()` do Flutter, só que num quadro menor", "The widget runs the same Flutter `build()`, just in a smaller frame"), False),
      (L("O widget busca a próxima vacina na API sozinho a cada minuto, sem limite", "The widget fetches the next vaccine from the API by itself each minute, with no limit"), False)],
     L("Widget da tela inicial é **nativo**: o motor do Flutter não roda lá dentro. O caminho comum é o app Flutter gravar o dado (com o pacote home_widget) num armazenamento compartilhado com a extensão do widget e pedir a atualização; o sistema decide quando redesenha, com uma **cota diária**. Por isso o widget mostra o que muda pouco, como a próxima vacina, e não um contador ao vivo.", "A home-screen widget is **native**: the Flutter engine doesn't run inside it. The usual path is for the Flutter app to write the data (with the home_widget package) to storage shared with the widget extension and request the update; the system decides when to redraw, with a **daily budget**. That's why the widget shows things that change little, like the next vaccine, not a live counter."),
     [L("Quem desenha o widget: o app ou o sistema?", "Who draws the widget: the app or the system?"), L("O motor do Flutter roda dentro da tela inicial?", "Does the Flutter engine run inside the home screen?")]),
   escolha(L("No tablet com Android 14, iniciar o envio das fotos fecha o app com `MissingForegroundServiceTypeException`. O manifesto está abaixo. O que falta?", "On the Android 14 tablet, starting the photo upload crashes the app with `MissingForegroundServiceTypeException`. The manifest is below. What's missing?"),
     [(L("Declarar `android:foregroundServiceType=\"dataSync\"` no serviço e passar o tipo ao iniciá-lo", "Declare `android:foregroundServiceType=\"dataSync\"` on the service and pass the type when starting it"), True, L("Isso: a permissão do tipo já está lá; falta o serviço dizer que é um envio de dados.", "Right: the type's permission is already there; the service still has to say it's a data upload.")),
      (L("Pedir a permissão POST_NOTIFICATIONS antes de iniciar, porque o serviço mostra uma notificação fixa", "Request the POST_NOTIFICATIONS permission before starting, since the service shows a persistent notification"), False, L("Sem essa permissão a notificação não aparece, mas o serviço não fecha por isso; o erro fala de tipo.", "Without that permission the notification won't show, but the service doesn't crash over it; the error mentions a type.")),
      (L("Trocar o serviço por um `Timer.periodic` no Dart, que não precisa de nada no manifesto do Android", "Replace the service with a `Timer.periodic` in Dart, which needs nothing in the Android manifest"), False, L("O timer para quando o sistema suspende o app; foi o primeiro erro do Pipo.", "The timer stops when the system suspends the app; that was Pipo's first mistake."))],
     L("Desde o **Android 14**, todo serviço em primeiro plano precisa de um **tipo** no `<service>` (e na chamada que o inicia), além da permissão `FOREGROUND_SERVICE_<TIPO>`. O tipo é uma promessa à loja e à pessoa: o Google Play pede que você declare e justifique cada tipo usado. Declarar o tipo conserta o erro hoje; no passo seguinte, vale migrar o envio longo para o job de transferência iniciada pelo usuário, que o Android recomenda no lugar do `dataSync`.", "Since **Android 14**, every foreground service needs a **type** on the `<service>` (and on the call that starts it), plus the `FOREGROUND_SERVICE_<TYPE>` permission. The type is a promise to the store and to the person: Google Play asks you to declare and justify each type you use. Declaring the type fixes the crash today; as a next step, move the long upload to the user-initiated data transfer job, which Android recommends instead of `dataSync`."),
     [L("O erro diz exatamente o que falta.", "The error says exactly what's missing."), L("Compare as permissões com o que o `<service>` declara.", "Compare the permissions with what the `<service>` declares.")],
     contexto=codigo(COD_SERVICO, arquivo="android/app/src/main/AndroidManifest.xml"))],
  escolha(L("No iPhone, a sincronização da madrugada usa um BGProcessingTask. O Seu Anselmo diz que a fila dele nunca está em dia de manhã. Ele costuma fechar todos os apps no seletor antes de dormir. O que você faz?", "On iPhone, the overnight sync uses a BGProcessingTask. Seu Anselmo says his queue is never up to date in the morning. He usually closes every app in the switcher before bed. What do you do?"),
     [(L("Sincronizar também ao abrir o app e mandar uma push silenciosa quando houver novidade", "Also sync when the app opens and send a silent push whenever there's news"), True, L("Isso: a tarefa em segundo plano vira bônus, e o app funciona mesmo quando o sistema não a roda.", "Right: the background task becomes a bonus, and the app works even when the system doesn't run it.")),
      (L("Agendar a mesma tarefa de 15 em 15 minutos, para o iOS ter mais chances de rodar alguma delas", "Schedule the same task every 15 minutes, so iOS has more chances to run one of them"), False, L("Fechar o app à força impede qualquer tarefa até ele ser aberto de novo, por mais que se agende.", "Force-quitting stops every task until the app is opened again, however much you schedule.")),
      (L("Pedir a ele que pare de fechar os apps, explicando o problema numa tela na hora da instalação", "Ask him to stop closing apps, explaining the problem on a screen at install time"), False, L("O app tem que funcionar com o hábito dele, não o contrário.", "The app has to work with his habit, not the other way round."))],
     L("Mesma ideia, outro sistema: segundo plano é **pedido**, não garantia. No iOS, quem fecha o app no seletor desliga as tarefas até a próxima abertura. Projete para o pior caso: **sincronize ao abrir**, use **push** (silenciosa, com moderação) para novidades e trate a tarefa agendada como ganho.", "Same idea, another system: background work is a **request**, not a guarantee. On iOS, closing the app in the switcher turns tasks off until the next launch. Design for the worst case: **sync on open**, use **push** (silent, sparingly) for news and treat the scheduled task as a bonus."),
     [L("A tarefa agendada roda depois de o app ser fechado à força?", "Does the scheduled task run after the app is force-quit?"), L("Quando o app com certeza tem chance de rodar?", "When does the app definitely get a chance to run?")]),
  L("Nativo pelo **canal** (com o **Pigeon** gerando o contrato), C pelo **FFI**. Segundo plano é do sistema: **WorkManager** ou **BGTaskScheduler** para o que espera, **serviço em primeiro plano com tipo** para o que a pessoa vê, **notificação** para hora marcada e **sincronizar ao abrir** como garantia. Widget da tela inicial é **nativo**, alimentado pelo app.", "Native through the **channel** (with **Pigeon** generating the contract), C through **FFI**. Background work belongs to the system: **WorkManager** or **BGTaskScheduler** for what can wait, a **typed foreground service** for what the person sees, a **notification** for a set time and **sync on open** as the guarantee. A home-screen widget is **native**, fed by the app."),
  [linha(L("O envio das fotos fecha no Android 14 com `MissingForegroundServiceTypeException`. Qual linha do manifesto precisa ganhar o tipo do serviço?", "The photo upload crashes on Android 14 with `MissingForegroundServiceTypeException`. Which manifest line needs to gain the service type?"),
     COD_SERVICO, 5,
     L("O `<service>` (linha 5) precisa de `android:foregroundServiceType=\"dataSync\"`. As permissões já estão certas, inclusive a do tipo; falta o próprio serviço dizer o que faz.", "The `<service>` (line 5) needs `android:foregroundServiceType=\"dataSync\"`. The permissions are already right, including the type's; the service itself still has to say what it does."),
     [L("O tipo é um atributo de quem roda, não de quem pede licença.", "The type is an attribute of what runs, not of what asks for permission."), L("Procure a tag do serviço.", "Look for the service tag.")],
     porques={3: L("A permissão do tipo está certa; ela sozinha não diz qual serviço usa o tipo.", "The type's permission is right; on its own it doesn't say which service uses the type."),
              7: L("`exported=false` está certo: ninguém de fora precisa iniciar o envio.", "`exported=false` is right: nobody outside needs to start the upload.")}),
   escolha(L("O laboratório da vila tem uma biblioteca em C, já testada, que calcula a validade dos lotes de vacina. O app precisa chamar essa conta centenas de vezes por tela. Qual caminho você escolhe?", "The village lab has a tested C library that works out vaccine batch expiry. The app needs to call that calculation hundreds of times per screen. Which path do you choose?"),
     [(L("Reescrever a conta em Dart do zero, para não depender de nada nativo dentro do app de serviços", "Rewrite the calculation in Dart from scratch, so the services app depends on nothing native"), False, L("Jogaria fora uma biblioteca já testada, e o risco de errar uma regra de validade é alto.", "It would throw away an already tested library, and the risk of getting an expiry rule wrong is high.")),
      (L("Chamar a biblioteca pelo `dart:ffi`, com ligações geradas pelo ffigen, sem canal no meio", "Call the library through `dart:ffi`, with ffigen bindings and no channel in between"), True, L("Isso: FFI chama o C direto, de forma síncrona e barata, ideal para muitas chamadas.", "Right: FFI calls the C directly, synchronously and cheaply, ideal for many calls.")),
      (L("Embrulhar a biblioteca em Kotlin e em Swift e chamar cada conta por um MethodChannel", "Wrap the library in Kotlin and in Swift and call each calculation through a MethodChannel"), False, L("Funciona, mas cada chamada atravessa o canal de forma assíncrona e codificada; centenas por tela pesam.", "It works, but each call crosses the channel asynchronously and encoded; hundreds per screen add up."))],
     L("Canal é bom para **APIs da plataforma** (impressora, sensores, SDKs nativos). Para **bibliotecas em C**, o `dart:ffi` chama direto, sem codificar mensagens, e o ffigen gera as ligações a partir do cabeçalho `.h`.", "A channel is good for **platform APIs** (printers, sensors, native SDKs). For **C libraries**, `dart:ffi` calls directly, with no message encoding, and ffigen generates the bindings from the `.h` header."),
     [L("A biblioteca é de uma plataforma ou é C puro?", "Is the library tied to a platform or pure C?"), L("Quanto custa cada chamada pelo canal?", "What does each call through the channel cost?")])],
  resumo=L("A impressora do posto só fala Kotlin e Swift, a sincronização da madrugada morre com a tela apagada, e o serviço do envio fecha no Android 14.", "The post's printer only speaks Kotlin and Swift, the overnight sync dies when the screen goes off, and the upload service crashes on Android 14.")))

# ======================= Mundo 11 · Inclusive =======================

COD_CARTAO = """Row(
  children: [
    Image.network(pao.foto, width: 56),
    const SizedBox(width: 12),
    Expanded(child: Text(pao.nome)),
    Text(pao.precoFormatado),
    GestureDetector(
      onTap: () => carrinho.adicionar(pao),
      child: const Icon(Icons.add_shopping_cart, size: 20),
    ),
  ],
)"""

COD_MERGE = """MergeSemantics(
  child: Column(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Text(pao.nome),
      Text(pao.precoFormatado),
    ],
  ),
)"""

COD_ICONES = """Row(
  children: [
    IconButton(
      icon: const Icon(Icons.edit),
      tooltip: 'Editar telefone',
      onPressed: editar,
    ),
    const Spacer(),
    IconButton(
      icon: const Icon(Icons.delete),
      onPressed: apagar,
    ),
    const SizedBox(width: 8),
    IconButton(
      icon: const Icon(Icons.add),
      tooltip: 'Novo telefone',
      onPressed: adicionar,
    ),
  ],
)"""

COD_CONTRASTE_INI = """import 'dart:math';

/// Luminância relativa da WCAG para uma cor 0xRRGGBB.
double luminancia(int cor) {
  final r = ((cor >> 16) & 0xFF) / 255;
  final g = ((cor >> 8) & 0xFF) / 255;
  final b = (cor & 0xFF) / 255;
  return (r + g + b) / 3; // a WCAG lineariza cada canal e usa pesos diferentes
}

double contraste(int a, int b) {
  return luminancia(a) / luminancia(b);
}

/// grande = texto grande (24 px, ou 18,7 px em negrito) ou componente (ícone, borda).
bool passa(int texto, int fundo, {bool grande = false}) {
  return contraste(texto, fundo) >= 4.5;
}"""

COD_CONTRASTE_SOL = """import 'dart:math';

/// Luminância relativa da WCAG para uma cor 0xRRGGBB.
double luminancia(int cor) {
  double canal(int v) {
    final s = v / 255;
    return s <= 0.04045 ? s / 12.92 : pow((s + 0.055) / 1.055, 2.4).toDouble();
  }
  return 0.2126 * canal((cor >> 16) & 0xFF) + 0.7152 * canal((cor >> 8) & 0xFF) + 0.0722 * canal(cor & 0xFF);
}

double contraste(int a, int b) {
  final x = luminancia(a), y = luminancia(b);
  return (max(x, y) + 0.05) / (min(x, y) + 0.05);
}

/// grande = texto grande (24 px, ou 18,7 px em negrito) ou componente (ícone, borda).
bool passa(int texto, int fundo, {bool grande = false}) {
  return contraste(texto, fundo) >= (grande ? 3.0 : 4.5);
}"""

COD_CARTAO_INI = r"""import 'package:material_ui/material_ui.dart';

class CartaoPao extends StatelessWidget {
  const CartaoPao({super.key});

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(
          children: [
            const Icon(Icons.bakery_dining, size: 40),
            const SizedBox(width: 12),
            const Text('Pão integral de fermentação natural'),
            const SizedBox(width: 8),
            const Text('R\$ 12,50'),
            IconButton(
              icon: const Icon(Icons.add),
              onPressed: () {},
            ),
          ],
        ),
      ),
    );
  }
}"""

COD_CARTAO_SOL = r"""import 'package:material_ui/material_ui.dart';

class CartaoPao extends StatelessWidget {
  const CartaoPao({super.key});

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(12),
        child: Row(
          children: [
            const ExcludeSemantics(child: Icon(Icons.bakery_dining, size: 40)),
            const SizedBox(width: 12),
            const Expanded(
              child: Text(
                'Pão integral de fermentação natural',
                maxLines: 2,
                overflow: TextOverflow.ellipsis,
              ),
            ),
            const SizedBox(width: 8),
            const Text('R\$ 12,50'),
            IconButton(
              tooltip: 'Adicionar pão integral ao carrinho',
              icon: const Icon(Icons.add),
              onPressed: () {},
            ),
          ],
        ),
      ),
    );
  }
}"""

COD_ORDEM = """Stack(
  children: [
    Semantics(
      sortKey: const OrdinalSortKey(1),
      child: ResumoDoPedido(total: total),
    ),
    Positioned(
      top: 8,
      right: 8,
      child: Semantics(
        sortKey: const OrdinalSortKey(2),
        child: FilledButton(onPressed: confirmar, child: const Text('Confirmar')),
      ),
    ),
  ],
)"""

M.append(missao("m11a", 11, L("Um app para quem não enxerga a tela", "An app for people who can't see the screen"), "pipo",
  L("O Seu Anselmo, que perdeu a visão há anos, encomenda pão pelo telefone fixo. A filha instalou o app da padaria com o **TalkBack** ligado. Ele desliza o dedo pelo cartão do pão integral e ouve: \"pão integral... doze e cinquenta... botão\". Botão de quê? Ele toca, nada acontece; o botão é tão pequeno que o dedo caiu do lado. O Pipo jura que o app \"funciona\".",
    "Seu Anselmo, who lost his sight years ago, orders bread by landline. His daughter installed the bakery app with **TalkBack** on. He slides his finger over the wholegrain loaf card and hears: \"wholegrain loaf... twelve fifty... button\". A button for what? He taps, nothing happens; the button is so small his finger landed beside it. Pipo swears the app \"works\"."),
  L("O Flutter monta, ao lado da árvore de widgets, uma **árvore de semântica**: é ela que o **TalkBack** (Android) e o **VoiceOver** (iOS) leem. Widgets do Material já vêm com nome, papel (botão, campo) e estado; um **ícone solto** não diz nada, então precisa de **tooltip**, **semanticLabel** ou um **Semantics** com rótulo. **MergeSemantics** junta pedaços numa leitura só; **ExcludeSemantics** esconde o que é só decoração. Além do leitor de tela: **alvo de toque** de pelo menos **48 × 48 dp** (o Material e o Android pedem 48; a Apple, 44 pt), **contraste** de **4,5:1** para texto comum e **3:1** para texto grande e para ícones e bordas, e **nunca depender só de cor**. O leitor segue a **ordem da árvore**; quando o desenho engana (um botão por cima, numa Stack), `Semantics(sortKey: OrdinalSortKey(...))` acerta a ordem sem mexer no visual. E o que muda sem levar o foco (o contador do carrinho) precisa ser **anunciado**, com uma **região viva** (`Semantics(liveRegion: true)`).",
    "Next to the widget tree, Flutter builds a **semantics tree**: that's what **TalkBack** (Android) and **VoiceOver** (iOS) read. Material widgets come with a name, role (button, field) and state; a **bare icon** says nothing, so it needs a **tooltip**, a **semanticLabel** or a **Semantics** with a label. **MergeSemantics** joins pieces into a single reading; **ExcludeSemantics** hides what's mere decoration. Beyond the screen reader: a **tap target** of at least **48 × 48 dp** (Material and Android ask for 48; Apple, 44 pt), **contrast** of **4.5:1** for normal text and **3:1** for large text and for icons and borders, and **never relying on colour alone**. The reader follows **tree order**; when the drawing misleads (a button on top, in a Stack), `Semantics(sortKey: OrdinalSortKey(...))` fixes the order without touching the visuals. And what changes without taking focus (the cart counter) must be **announced**, with a **live region** (`Semantics(liveRegion: true)`)."),
  [termo(L("Árvore de semântica", "Semantics tree"), L("Versão da tela que os leitores de tela leem: nome, papel, estado e ações de cada parte.", "The version of the screen that screen readers read: name, role, state and actions of each part.")),
   termo(L("Alvo de toque", "Tap target"), L("A área que responde ao dedo; pode ser maior que o ícone desenhado.", "The area that responds to a finger; it can be larger than the drawn icon.")),
   termo(L("Razão de contraste", "Contrast ratio"), L("Comparação da luminância do texto com a do fundo, de 1:1 a 21:1.", "Comparison of the text's luminance with the background's, from 1:1 to 21:1."))],
  [linha(L("No cartão abaixo, o TalkBack anuncia tudo, menos o que a ação principal faz. Em que linha começa o widget que deveria virar um IconButton com tooltip?", "In the card below, TalkBack announces everything except what the main action does. On which line does the widget that should become an IconButton with a tooltip start?"),
     COD_CARTAO, 7,
     L("O **GestureDetector** recebe o toque, mas não diz o que faz e só ocupa os 20 px do ícone. Um `IconButton(tooltip: 'Adicionar pão ao carrinho', icon: ..., onPressed: ...)` resolve os dois de uma vez: o leitor anuncia \"Adicionar pão ao carrinho, botão\" e o alvo passa a ter 48 × 48.", "The **GestureDetector** takes the tap, but doesn't say what it does and only covers the icon's 20 px. An `IconButton(tooltip: 'Add bread to cart', icon: ..., onPressed: ...)` fixes both at once: the reader announces \"Add bread to cart, button\" and the target becomes 48 × 48."),
     [L("Qual widget recebe o toque?", "Which widget takes the tap?"), L("Ele tem rótulo? Qual o tamanho dele?", "Does it have a label? How big is it?")],
     porques={3: L("A foto é decorativa: o nome já está no texto. Dá para tirá-la da leitura com excludeFromSemantics: true, mas não é a ação principal.", "The photo is decorative: the name is already in the text. You can drop it from the reading with excludeFromSemantics: true, but it's not the main action."),
              9: L("O ícone é o desenho dentro do widget que recebe o toque; olhe uma linha acima, onde ele começa.", "The icon is the drawing inside the widget that takes the tap; look further up, where it starts.")}),
   lab(L("Deixe o botão de adicionar usável por todo mundo: alvo, rótulo, letra do sistema e contraste.", "Make the add button usable by everyone: target, label, system text and contrast."),
     "acessivel", ["alvo", "rotulo", "texto", "cor"], {"alvo": 32, "rotulo": "nenhum", "texto": "fixo", "cor": "claro"},
     ["alvo_48", "rotulo", "escala", "contraste"], {"alvo": 48, "rotulo": "semantics", "texto": "sistema", "cor": "escuro"},
     L("Quatro barreiras, quatro ajustes: **48 × 48** para o dedo, **tooltip** para o leitor de tela, **respeitar a letra do sistema** em vez de `TextScaler.noScaling` e o **coral escuro**, que chega a 6,4:1 sobre o branco (texto pede 4,5:1; ícones e bordas, 3:1).", "Four barriers, four settings: **48 × 48** for the finger, a **tooltip** for the screen reader, **following the system text size** instead of `TextScaler.noScaling`, and the **dark coral**, which reaches 6.4:1 on white (text needs 4.5:1; icons and borders, 3:1)."),
     [L("Leia cada checagem vermelha: ela diz quem fica de fora.", "Read each red check: it says who is left out."), L("O coral claro é bonito, mas some no branco.", "The light coral is pretty, but fades on white.")]),
   dart(L("O coral claro do app (0xE0674E) some no branco? Em vez de chutar, escreva a conta da **WCAG 2**. Para cada canal (0 a 255), `s = v / 255`; linearize: `s <= 0.04045 ? s / 12.92 : pow((s + 0.055) / 1.055, 2.4)`. A **luminância** é `0.2126 R + 0.7152 G + 0.0722 B` (canais já linearizados). O **contraste** é `(clara + 0.05) / (escura + 0.05)`, não importa a ordem das cores. `passa` exige **4,5** para texto comum e **3** para texto grande e componentes.",
          "Does the app's light coral (0xE0674E, the same one as in the workshop) vanish on white? Instead of guessing, write the **WCAG 2** formula. For each channel (0 to 255), `s = v / 255`; linearise: `s <= 0.04045 ? s / 12.92 : pow((s + 0.055) / 1.055, 2.4)`. **Luminance** is `0.2126 R + 0.7152 G + 0.0722 B` (with linearised channels). **Contrast** is `(lighter + 0.05) / (darker + 0.05)`, whatever the order of the colours. `passa` requires **4.5** for normal text and **3** for large text and components."),
     COD_CONTRASTE_INI,
     [teste(L("Preto no branco: 21:1", "Black on white: 21:1"), "contraste(0x000000, 0xFFFFFF).toStringAsFixed(1)", "21.0"),
      teste(L("A ordem das cores não importa", "The order of the colours doesn't matter"), "contraste(0xFFFFFF, 0x000000).toStringAsFixed(1)", "21.0"),
      teste(L("Coral escuro do app no branco", "The app's dark coral on white"), "contraste(0xA8391F, 0xFFFFFF).toStringAsFixed(2)", "6.42"),
      teste(L("Coral claro no branco", "Light coral on white"), "contraste(0xE0674E, 0xFFFFFF).toStringAsFixed(2)", "3.38"),
      teste(L("Coral claro não serve para texto comum", "Light coral won't do for normal text"), "passa(0xE0674E, 0xFFFFFF)", "false"),
      teste(L("Mas serve para ícone ou texto grande", "But it will for an icon or large text"), "passa(0xE0674E, 0xFFFFFF, grande: true)", "true"),
      teste(L("O cinza #767676 passa raspando", "Grey #767676 just passes"), "passa(0x767676, 0xFFFFFF)", "true"),
      teste(L("O cinza #777777 já não passa", "Grey #777777 no longer passes"), "passa(0x777777, 0xFFFFFF)", "false")],
     COD_CONTRASTE_SOL,
     L("A soma simples erra porque o olho não percebe os canais por igual: o **verde** pesa 71%, o **azul** só 7%, e o brilho não é linear (daí a curva com expoente 2,4). Com a conta certa, o coral claro dá **3,38:1**: bom para um ícone ou um título grande, reprovado para texto comum. #767676 é o cinza mais claro que passa no branco (4,54:1); #777777 já cai para 4,48:1. Ferramentas de design fazem essa conta, e os testes do Flutter também (`textContrastGuideline`).",
       "The simple average is wrong because the eye doesn't perceive the channels equally: **green** weighs 71%, **blue** only 7%, and brightness isn't linear (hence the curve with the 2.4 exponent). With the right formula, the light coral gives **3.38:1**: fine for an icon or a large heading, failing for normal text. #767676 is the lightest grey that passes on white (4.54:1); #777777 already drops to 4.48:1. Design tools do this sum, and so do Flutter's tests (`textContrastGuideline`)."),
     [L("Cada canal precisa ser linearizado antes de entrar na soma com pesos; uma função auxiliar evita repetir a mesma conta três vezes.", "Each channel must be linearised before going into the weighted sum; a helper function saves you repeating the same sum three times."),
      L("O contraste não depende da ordem das cores: descubra qual é a mais clara antes de dividir. E o limite muda com o tamanho do texto.", "Contrast doesn't depend on the order of the colours: work out which is lighter before dividing. And the threshold changes with text size.")]),
   escolha(L("No cadastro da farmácia, o campo inválido só fica com a borda vermelha. O que resolve de verdade?", "On the pharmacy sign-up, an invalid field only gets a red border. What really fixes it?"),
     [(L("Trocar por um vermelho mais escuro, com contraste de 7:1, para ninguém deixar de ver o erro", "Switch to a darker red, with 7:1 contrast, so that nobody anywhere ever misses the error"), False, L("Mais contraste ajuda quem vê cores, mas daltônicos e leitores de tela continuam sem saber o erro.", "More contrast helps people who see colour, but colour-blind people and screen readers still don't know the error.")),
      (L("Mostrar o texto do erro embaixo do campo, com `errorText`, que o leitor também anuncia", "Show the error text under the field, with `errorText`, which the reader also announces"), True, L("Isso: a informação passa a existir em palavras, não só em cor.", "Right: the information now exists in words, not just colour.")),
      (L("Fazer o campo tremer de leve, para chamar a atenção de quem estiver olhando", "Make the field shake gently, to catch the eye of whoever is looking"), False, L("Movimento ainda depende da visão, e quem pediu menos movimento nem vê.", "Movement still depends on sight, and people who asked for reduced motion won't even see it."))],
     L("Cor pode **reforçar**, nunca **carregar sozinha** a informação. Com `InputDecoration(errorText: ...)`, o erro vira texto na tela e na árvore de semântica.", "Colour may **reinforce**, never **carry alone** the information. With `InputDecoration(errorText: ...)`, the error becomes text on screen and in the semantics tree."),
     [L("E quem não distingue vermelho de verde?", "And people who can't tell red from green?"), L("E quem não vê a tela?", "And people who can't see the screen?")]),
   escolha(L("Sem o código abaixo, o leitor de tela parava no nome e depois no preço, duas paradas para uma informação só. O que este código faz?", "Before this code, the screen reader stopped on the name and then on the price, two stops for one piece of information. What does this code do?"),
     [(L("Junta nome e preço numa só parada, lida como \"Pão integral, R$ 12,50\"", "Joins name and price into a single stop, read as \"Wholegrain loaf, R$ 12.50\""), True, L("Isso: MergeSemantics funde os filhos num nó só.", "Right: MergeSemantics fuses its children into one node.")),
      (L("Esconde o preço do leitor de tela, para o cartão ficar com uma parada só", "Hides the price from the screen reader, so the card has a single stop"), False, L("Esconder é o que ExcludeSemantics faz; aqui nada some.", "Hiding is what ExcludeSemantics does; here nothing disappears.")),
      (L("Muda a ordem de leitura, para o preço ser anunciado antes do nome do pão", "Changes the reading order, so that the price is announced before the loaf's name"), False, L("A ordem continua a da árvore; MergeSemantics só junta.", "The order stays the tree's; MergeSemantics only joins.")),],
     L("Cada parada custa um gesto para quem usa leitor de tela. **MergeSemantics** agrupa o que faz sentido junto; **ExcludeSemantics** tira decoração; **Semantics(label: ...)** dá nome ao que não tem.", "Every stop costs a gesture for screen reader users. **MergeSemantics** groups what belongs together; **ExcludeSemantics** removes decoration; **Semantics(label: ...)** names what has no name."),
     [L("\"Merge\" quer dizer o quê?", "What does \"merge\" mean?"), L("Algum dos dois textos some?", "Does either text disappear?")],
     contexto=codigo(COD_MERGE)),
   escolha(L("No resumo do pedido, o botão Confirmar fica desenhado por cima, no canto. O TalkBack lia \"Confirmar\" antes do total, e as pessoas confirmavam sem ouvir o valor. O que este código faz?", "In the order summary, the Confirm button is drawn on top, in the corner. TalkBack read \"Confirm\" before the total, and people confirmed without hearing the amount. What does this code do?"),
     [(L("Faz o leitor ler o total primeiro e o botão depois, sem mudar nada no desenho", "Makes the reader read the total first and the button after, without changing the drawing"), True, L("Isso: OrdinalSortKey ordena a leitura entre irmãos, e o visual fica igual.", "Right: OrdinalSortKey orders the reading among siblings, and the visuals stay the same.")),
      (L("Move o botão para baixo do resumo na tela, para a ordem visual bater com a ordem de leitura", "Moves the button below the summary on screen, so the visual order matches the reading order"), False, L("Semantics não mexe em posição; o Positioned continua no canto.", "Semantics doesn't move anything; the Positioned stays in the corner.")),
      (L("Esconde o botão do leitor de tela até a pessoa ouvir o total do pedido inteiro", "Hides the button from the screen reader until the person has heard the whole order total"), False, L("Nada some: os dois continuam na leitura, só que em ordem.", "Nothing disappears: both stay in the reading, just in order."))],
     L("O leitor segue a **ordem da árvore de semântica**, que nem sempre é a que o olho vê. `Semantics(sortKey: OrdinalSortKey(n))` define a ordem entre irmãos: **o total antes do Confirmar**. O teclado externo segue a mesma ideia com `FocusTraversalOrder`.", "The reader follows the **semantics tree order**, which isn't always what the eye sees. `Semantics(sortKey: OrdinalSortKey(n))` sets the order among siblings: **the total before Confirm**. An external keyboard follows the same idea with `FocusTraversalOrder`."),
     [L("Qual número vem primeiro?", "Which number comes first?"), L("Algum widget muda de lugar?", "Does any widget move?")],
     contexto=codigo(COD_ORDEM)),
   tela(L("Conserte o cartão do pão para o Seu Anselmo e para a Dona Lurdes: o botão de adicionar precisa de **rótulo** (tooltip) para o leitor, a foto é só decoração, e com a **letra em 200%** num celular de 320 de largura nada pode estourar: o nome do pão divide o espaço que sobra e quebra em até duas linhas.",
          "Fix the bread card for Seu Anselmo and Dona Lurdes: the add button needs a **label** (tooltip) for the reader, the picture is just decoration, and with **text at 200%** on a 320-wide phone nothing may overflow: the loaf's name shares the leftover space and wraps to at most two lines."),
     COD_CARTAO_INI, "CartaoPao",
     [{"tipo": "rotulos"},
      {"tipo": "existe", "filtro": {"w": "Expanded"}, "rotulo": L("O nome do pão divide o espaço que sobra (Expanded).", "The loaf's name shares the leftover space (Expanded).")},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2},
      {"tipo": "textos", "textos": ["Pão integral", "12,50"]}],
     COD_CARTAO_SOL,
     L("Com `tooltip`, o IconButton passa a ser lido como \"Adicionar pão integral ao carrinho, botão\", e ainda ganha alvo de 48 × 48. O nome em `Expanded` com `maxLines: 2` e reticências deixa o preço e o botão sempre visíveis, mesmo com letra em 200%. A foto em `ExcludeSemantics` tira uma parada inútil da leitura, porque o nome já está escrito ao lado.",
       "With `tooltip`, the IconButton is read as \"Add wholegrain loaf to cart, button\", and it also gets a 48 × 48 target. The name in `Expanded` with `maxLines: 2` and an ellipsis keeps the price and the button always visible, even with text at 200%. The picture in `ExcludeSemantics` removes a useless stop from the reading, because the name is already written beside it."),
     [L("Dois ajustes resolvem o essencial: `tooltip:` no IconButton e o texto do nome dentro de um `Expanded`.", "Two changes cover the essentials: `tooltip:` on the IconButton and the name text inside an `Expanded`."),
      L("Um nome comprido precisa ocupar só o espaço que sobra na linha e poder quebrar; e a foto, que só enfeita, não precisa ser anunciada.", "A long name must take only the space left on the row and be able to wrap; and the photo, which is only decoration, doesn't need to be announced.")])],
  escolha(L("No app do ônibus 110, o tempo de chegada aparece verde (chegando), amarelo ou vermelho (atrasado), sem texto. O que você muda?", "In the bus 110 app, the arrival time shows green (arriving), yellow or red (late), with no text. What do you change?"),
     [(L("Escrever \"chega em 3 min\" ou \"atrasado 10 min\", e deixar a cor só como um reforço para bater o olho", "Write \"arrives in 3 min\" or \"10 min late\", and keep colour only as reinforcement at a glance"), True, L("Isso: a informação vira palavra, que todo mundo e o leitor de tela entendem.", "Right: the information becomes words, which everyone and the screen reader understand.")),
      (L("Trocar verde e vermelho por azul e laranja, que os daltônicos distinguem melhor", "Swap green and red for blue and orange, which colour-blind people tell apart better"), False, L("Melhora para alguns daltônicos, mas cego e leitor de tela continuam sem nada.", "Better for some colour-blind people, but blind users and screen readers still get nothing.")),
      (L("Adicionar uma legenda das cores no rodapé da tela, explicando o que cada uma quer dizer", "Add a colour legend at the bottom of the screen, explaining what each one means"), False, L("Obriga a decorar e voltar à legenda; a cor continua carregando a informação.", "It forces people to memorise and check the legend; colour still carries the information."))],
     L("Mesma regra, outro serviço: **nunca só cor**. O texto é a informação; a cor ajuda a bater o olho.", "Same rule, different service: **never colour alone**. The text is the information; colour helps at a glance."),
     [L("Quem não vê a cor fica sabendo como?", "How do people who can't see the colour find out?"), L("Palavras servem a todos.", "Words serve everyone.")]),
  L("Dê **nome e papel** a tudo que se toca, **48 × 48 dp** de alvo, **4,5:1** para texto (3:1 para texto grande e ícones) e **nunca só cor**. Teste ouvindo o app com TalkBack e VoiceOver.", "Give everything you can touch a **name and role**, a **48 × 48 dp** target, **4.5:1** for text (3:1 for large text and icons) and **never colour alone**. Test by listening to the app with TalkBack and VoiceOver."),
  [linha(L("No cadastro da farmácia, o TalkBack anuncia \"botão\" num dos ícones e o Seu Anselmo não sabe se ali apaga ou edita o telefone. Qual linha começa o widget sem rótulo?", "On the pharmacy sign-up, TalkBack announces \"button\" on one of the icons and Seu Anselmo can't tell whether it deletes or edits the phone number. Which line starts the widget with no label?"),
     COD_ICONES, 9,
     L("O `IconButton` da linha 9 tem só o ícone: o leitor sabe o **papel** (botão), mas não o **nome**. Os outros dois têm `tooltip`, que vira rótulo para o leitor e dica ao segurar. Acrescente `tooltip: 'Apagar telefone'`.",
       "The `IconButton` on line 9 has only the icon: the reader knows the **role** (button), but not the **name**. The other two have a `tooltip`, which becomes the reader's label and a hint on long press. Add `tooltip: 'Apagar telefone'`."),
     [L("O nome da constante do ícone não vira rótulo.", "The icon constant's name doesn't become a label."), L("Compare os três botões: o que um deles não tem?", "Compare the three buttons: what does one of them lack?")],
     porques={3: L("Esse tem tooltip: o leitor diz \"Editar telefone, botão\".", "That one has a tooltip: the reader says \"Editar telefone, button\"."),
              14: L("Esse tem tooltip também; o problema é o do meio.", "That one has a tooltip too; the problem is the middle one.")}),
   escolha(L("O Seu Anselmo toca em Adicionar e o número do carrinho, lá no topo, muda de 2 para 3. O TalkBack não diz nada, e ele toca de novo. Como ele fica sabendo, sem perder o lugar na lista?", "Seu Anselmo taps Add and the cart number, up at the top, changes from 2 to 3. TalkBack says nothing, and he taps again. How does he find out, without losing his place in the list?"),
     [(L("Mover o foco do leitor para o ícone do carrinho a cada pão adicionado, para ele ouvir o número", "Move the reader's focus to the cart icon every time a loaf is added, so he hears the number"), False, L("Ele perde o lugar na lista a cada toque e precisa voltar deslizando.", "He loses his place in the list on every tap and has to swipe back.")),
      (L("Pôr o contador numa região viva, `Semantics(liveRegion: true)`, que é anunciada quando muda", "Put the counter in a live region, `Semantics(liveRegion: true)`, which is announced when it changes"), True, L("Isso: a mudança é falada e o foco fica onde estava.", "Right: the change is spoken and the focus stays where it was.")),
      (L("Fazer o celular vibrar a cada pão adicionado, como confirmação de que o toque funcionou", "Make the phone vibrate each time a loaf is added, as confirmation that the tap worked"), False, L("A vibração diz que algo aconteceu, não o quê nem quantos itens há.", "A vibration says something happened, not what or how many items there are."))],
     L("Mudança fora do foco precisa ser **anunciada**. A **região viva** fala o novo valor sem mexer no foco.", "A change outside the focus must be **announced**. A **live region** speaks the new value without moving focus."),
     [L("Onde está o foco dele?", "Where is his focus?"), L("O que é falado quando algo muda?", "What gets spoken when something changes?")])],
  resumo=L("Com o TalkBack, o Seu Anselmo ouve \"botão\" no cartão do pão e não acerta o botão minúsculo.", "With TalkBack, Seu Anselmo hears \"button\" on the bread card and can't hit the tiny button.")))

COD_ALTURA = """Container(
  height: 48,
  padding: const EdgeInsets.symmetric(horizontal: 16),
  child: Row(
    children: [
      const Icon(Icons.schedule),
      const SizedBox(width: 8),
      Text('Retirada às 7h30', style: tema.textTheme.titleMedium),
    ],
  ),
)"""

COD_ARB = """{
  "itensNoCarrinho": "{quantidade, plural, =0{Carrinho vazio} =1{1 item} other{{quantidade} itens}}",
  "@itensNoCarrinho": {
    "placeholders": { "quantidade": { "type": "int" } }
  }
}"""

COD_MOVIMENTO = """final semMovimento = MediaQuery.disableAnimationsOf(context);
return AnimatedSwitcher(
  duration: semMovimento
      ? Duration.zero
      : const Duration(milliseconds: 300),
  child: CartaoPedido(key: ValueKey(pedido.id), pedido: pedido),
);"""

COD_GUIA = """testWidgets('cartão do pão segue as diretrizes', (tester) async {
  final handle = tester.ensureSemantics();
  await tester.pumpWidget(const MaterialApp(home: CartaoPao(pao: paoIntegral)));
  await expectLater(tester, meetsGuideline(androidTapTargetGuideline));
  await expectLater(tester, meetsGuideline(labeledTapTargetGuideline));
  await expectLater(tester, meetsGuideline(textContrastGuideline));
  handle.dispose();
});"""

COD_SEM_ESCALA = """MaterialApp(
  title: 'Padaria de Kora',
  builder: (context, child) {
    final mq = MediaQuery.of(context);
    return MediaQuery(
      data: mq.copyWith(textScaler: TextScaler.noScaling),
      child: child!,
    );
  },
  theme: temaPadaria,
  home: const Vitrine(),
)"""

COD_PLURAL_INI = """/// Texto do carrinho em 'pt', 'en' ou 'pl', com as regras de plural de cada língua.
String rotuloCarrinho(int n, String idioma) {
  return n == 1 ? '1 pão' : '$n pães';
}"""

COD_PLURAL_SOL = """/// Texto do carrinho em 'pt', 'en' ou 'pl', com as regras de plural de cada língua.
String rotuloCarrinho(int n, String idioma) {
  if (idioma == 'en') {
    if (n == 0) return 'Empty basket';
    return n == 1 ? '1 loaf' : '$n loaves';
  }
  if (idioma == 'pl') {
    if (n == 0) return 'Pusty koszyk';
    if (n == 1) return '1 bochenek';
    final d = n % 10, c = n % 100;
    final poucos = d >= 2 && d <= 4 && !(c >= 12 && c <= 14);
    return poucos ? '$n bochenki' : '$n bochenków';
  }
  if (n == 0) return 'Carrinho vazio';
  return n == 1 ? '1 pão' : '$n pães';
}"""

COD_RETIRADA_INI = """import 'package:material_ui/material_ui.dart';

class CartaoRetirada extends StatelessWidget {
  const CartaoRetirada({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      height: 48,
      padding: const EdgeInsets.symmetric(horizontal: 16),
      child: Row(
        children: [
          const Icon(Icons.calendar_today),
          const SizedBox(width: 8),
          const Text('Retirada às 7h30 no balcão da padaria'),
          const Spacer(),
          TextButton(
            onPressed: () {},
            child: const Text('Mudar horário'),
          ),
        ],
      ),
    );
  }
}"""

COD_RETIRADA_SOL = """import 'package:material_ui/material_ui.dart';

class CartaoRetirada extends StatelessWidget {
  const CartaoRetirada({super.key});

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        mainAxisSize: MainAxisSize.min,
        children: [
          const Row(
            children: [
              Icon(Icons.calendar_today),
              SizedBox(width: 8),
              Expanded(child: Text('Retirada às 7h30 no balcão da padaria')),
            ],
          ),
          TextButton(
            onPressed: () {},
            child: const Text('Mudar horário'),
          ),
        ],
      ),
    );
  }
}"""

M.append(missao("m11b", 11, L("Letra grande, tela pequena", "Big text, small screen"), "lurdes",
  L("A Dona Lurdes usa o celular com a letra em **200%**. No app da padaria, \"Retirada às 7h30\" aparece cortado no meio, os botões se sobrepõem e, à noite, com o modo escuro do aparelho, o app continua branco e ofusca. \"Esse app foi feito para gente de vinte anos\", ela diz. E ela tem razão.",
    "Dona Lurdes uses her phone with text at **200%**. In the bakery app, \"Pick-up at 7:30\" is cut in half, buttons overlap and, at night, with the phone in dark mode, the app stays white and dazzles. \"This app was made for twenty-year-olds\", she says. And she's right."),
  L("Adaptar é aceitar o que a pessoa já configurou no aparelho. A **escala de texto** chega pelo **TextScaler** do MediaQuery; o Android vai até 200% e o iOS passa disso nos tamanhos de acessibilidade. Travar com `TextScaler.noScaling` exclui quem mais precisa; o certo é **layout que cresce**: sem **altura fixa** em volta de texto, com Expanded, Wrap e rolagem. **Modo escuro** vem de `darkTheme` + `themeMode: ThemeMode.system`, com cores lidas do `colorScheme`. **Reduzir movimento** vem de `MediaQuery.disableAnimationsOf`. **Idiomas** com gen-l10n e arquivos **ARB**, onde **plurais** seguem as regras de cada língua. Quem usa **teclado externo** ou acesso por botão anda pela **ordem de foco**, que precisa ser lógica e visível. E dá para **testar no CI** (meetsGuideline), além de testar à mão com o leitor de tela.",
    "Adapting means accepting what the person has already set on their device. **Text scale** arrives through MediaQuery's **TextScaler**; Android goes up to 200% and iOS beyond that in the accessibility sizes. Locking it with `TextScaler.noScaling` excludes those who need it most; the right answer is a **layout that grows**: no **fixed height** around text, with Expanded, Wrap and scrolling. **Dark mode** comes from `darkTheme` + `themeMode: ThemeMode.system`, with colours read from the `colorScheme`. **Reduced motion** comes from `MediaQuery.disableAnimationsOf`. **Languages** come with gen-l10n and **ARB** files, where **plurals** follow each language's rules. People using an **external keyboard** or switch access move through the **focus order**, which must be logical and visible. And you can **test it in CI** (meetsGuideline), as well as by hand with the screen reader."),
  [termo(L("Escala de texto", "Text scale"), L("Multiplicador de tamanho de letra que a pessoa escolhe no aparelho e o app recebe pelo TextScaler.", "The text-size multiplier the person picks on the device, which the app receives through TextScaler.")),
   termo(L("ARB", "ARB"), L("Arquivo JSON de traduções do Flutter; o gen-l10n gera dele uma classe com um método por texto.", "Flutter's JSON translation file; gen-l10n generates a class from it with one method per string."))],
  [linha(L("Com a letra em 200%, \"Retirada às 7h30\" sai cortado. Qual linha causa o corte?", "With text at 200%, \"Pick-up at 7:30\" gets cut. Which line causes the cut?"),
     COD_ALTURA, 2,
     L("A **altura fixa de 48** não acompanha a letra: com 200%, o texto precisa de quase o dobro e é cortado. Troque por `constraints: const BoxConstraints(minHeight: 48)`: no mínimo 48, e cresce quando precisar.", "The **fixed height of 48** doesn't follow the text: at 200%, the text needs nearly double and gets cut. Swap it for `constraints: const BoxConstraints(minHeight: 48)`: at least 48, and growing when needed."),
     [L("O texto respeita a escala. Quem não deixa ele crescer?", "The text follows the scale. What stops it growing?"), L("Procure um número que deveria ser um mínimo.", "Look for a number that should be a minimum.")],
     porques={8: L("O texto está certo: ele cresce com a escala. Quem o corta é o contêiner.", "The text is fine: it grows with the scale. The container is what cuts it."),
              3: L("O espaçamento lateral não corta nada na vertical.", "The side padding cuts nothing vertically.")}),
   tela(L("Agora conserte o cartão de retirada para a letra em 200%: **nada de altura fixa** em volta do texto, e nada pode estourar em 320 ou 412 de largura. O botão **Mudar horário** pode ir para uma linha própria, embaixo.",
          "Now fix the pick-up card for text at 200%: **no fixed height** around the text, and nothing may overflow at 320 or 412 wide. The **Change time** button can move to its own line, underneath."),
     COD_RETIRADA_INI, "CartaoRetirada",
     [{"tipo": "texto_sem_altura_fixa"},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2},
      {"tipo": "textos", "textos": ["Retirada às 7h30", "Mudar horário"]}],
     COD_RETIRADA_SOL,
     L("Sem a altura fixa, o cartão cresce com a letra. Numa Row, texto e botão disputam a mesma linha; com letra grande, quem perde é o texto. Uma **Column** com o texto em `Expanded` na primeira linha e o botão na segunda funciona em qualquer escala. Outra saída boa é `Wrap`, que joga o botão para baixo só quando não cabe.",
       "Without the fixed height, the card grows with the text. In a Row, text and button fight for the same line; with large text, the text loses. A **Column** with the text in `Expanded` on the first line and the button on the second works at any scale. Another good option is `Wrap`, which pushes the button down only when it doesn't fit."),
     [L("O que impede o cartão de crescer junto com a letra? Tire a medida fixa e deixe o espaçamento interno dar o respiro.", "What stops the card growing with the text? Remove the fixed measurement and let inner padding provide the breathing room."),
      L("Texto e botão disputando a mesma linha estouram com letra grande: dê a cada um a sua linha, com o texto ocupando só o que sobra ao lado do ícone.", "Text and button fighting for one line overflow with large text: give each its own line, with the text taking only what's left beside the icon.")]),
   dart(L("Por que o plural vai no ARB e não num `'$n pães'`? Sinta na pele: escreva `rotuloCarrinho` para três línguas. **pt**: 0 → `Carrinho vazio`, 1 → `1 pão`, outros → `N pães`. **en**: 0 → `Empty basket`, 1 → `1 loaf`, outros → `N loaves`. **pl** (polonês, regra do ICU): 0 → `Pusty koszyk`, 1 → `1 bochenek`; termina em 2, 3 ou 4, mas não em 12, 13 ou 14 → `N bochenki`; o resto → `N bochenków`.",
          "Why does the plural live in the ARB and not in a `'$n loaves'`? Feel it first-hand: write `rotuloCarrinho` for three languages. **pt**: 0 → `Carrinho vazio`, 1 → `1 pão`, others → `N pães`. **en**: 0 → `Empty basket`, 1 → `1 loaf`, others → `N loaves`. **pl** (Polish, ICU rule): 0 → `Pusty koszyk`, 1 → `1 bochenek`; ending in 2, 3 or 4, but not 12, 13 or 14 → `N bochenki`; the rest → `N bochenków`."),
     COD_PLURAL_INI,
     [teste(L("pt, carrinho vazio", "pt, empty basket"), "rotuloCarrinho(0, 'pt')", "Carrinho vazio"),
      teste(L("pt, um", "pt, one"), "rotuloCarrinho(1, 'pt')", "1 pão"),
      teste(L("en, vários", "en, several"), "rotuloCarrinho(12, 'en')", "12 loaves"),
      teste(L("pl, dois", "pl, two"), "rotuloCarrinho(2, 'pl')", "2 bochenki"),
      teste(L("pl, cinco", "pl, five"), "rotuloCarrinho(5, 'pl')", "5 bochenków"),
      teste(L("pl, doze (a exceção)", "pl, twelve (the exception)"), "rotuloCarrinho(12, 'pl')", "12 bochenków"),
      teste(L("pl, vinte e dois", "pl, twenty-two"), "rotuloCarrinho(22, 'pl')", "22 bochenki"),
      teste(L("pl, vinte e um não é \"um\"", "pl, twenty-one isn't \"one\""), "rotuloCarrinho(21, 'pl')", "21 bochenków")],
     COD_PLURAL_SOL,
     L("Português e inglês têm \"um\" e \"outros\"; o polonês tem **três** formas, e 21 não é singular. O árabe tem seis. Por isso o app não escreve essas regras: o **ARB** guarda `{quantidade, plural, =0{...} =1{...} other{...}}` (com `few` e `many` no polonês), o **gen-l10n** gera o método, e cada tradução escreve as formas da própria língua, sem tocar no código.",
       "Portuguese and English have \"one\" and \"other\"; Polish has **three** forms, and 21 isn't singular. Arabic has six. That's why the app doesn't write these rules: the **ARB** holds `{quantidade, plural, =0{...} =1{...} other{...}}` (with `few` and `many` in Polish), **gen-l10n** generates the method, and each translation writes its own language's forms, without touching the code."),
     [L("Separe por `idioma` com `if`; dentro de cada um, trate o 0 e o 1 primeiro.", "Split by `idioma` with `if`; inside each, handle 0 and 1 first."),
      L("No polonês: `final d = n % 10, c = n % 100;` e `d >= 2 && d <= 4 && !(c >= 12 && c <= 14)` dá a forma `bochenki`.", "For Polish: `final d = n % 10, c = n % 100;` and `d >= 2 && d <= 4 && !(c >= 12 && c <= 14)` gives the `bochenki` form.")],
     contexto=codigo(COD_ARB, arquivo="lib/l10n/app_pt.arb")),
   escolha(L("O que `MediaQuery.disableAnimationsOf(context)` lê?", "What does `MediaQuery.disableAnimationsOf(context)` read?"),
     [(L("Se o aparelho está em economia de bateria e quer poupar o processador", "Whether the device is in battery saver and wants to spare the processor"), False, L("Economia de bateria é outro ajuste; este vem da acessibilidade.", "Battery saver is a different setting; this one comes from accessibility.")),
      (L("Se a pessoa pediu ao sistema para remover ou reduzir as animações", "Whether the person asked the system to remove or reduce animations"), True, L("Isso: \"Remover animações\" no Android, \"Reduzir movimento\" no iOS.", "Right: \"Remove animations\" on Android, \"Reduce motion\" on iOS.")),
      (L("Se o app roda em modo debug com as animações em câmera lenta", "Whether the app runs in debug mode with slow-motion animations"), False, L("Câmera lenta é ferramenta de desenvolvimento, não preferência da pessoa.", "Slow motion is a developer tool, not the person's preference."))],
     L("Quem sente tontura ou enjoo com movimento liga isso no aparelho. O app **troca a animação por corte seco** (Duration.zero) e mantém a mesma informação.", "People who get dizzy or queasy with motion turn this on. The app **swaps the animation for a straight cut** (Duration.zero) and keeps the same information."),
     [L("De onde vêm os valores do MediaQuery?", "Where do MediaQuery's values come from?"), L("É uma preferência de acessibilidade.", "It's an accessibility preference.")],
     contexto=codigo(COD_MOVIMENTO)),
   multipla(L("Quais atitudes fazem o modo escuro funcionar de verdade?", "Which actions make dark mode really work?"),
     [(L("Definir `darkTheme` e `themeMode: ThemeMode.system` no MaterialApp", "Set `darkTheme` and `themeMode: ThemeMode.system` on MaterialApp"), True),
      (L("Ler cores de `Theme.of(context).colorScheme` em vez de `Colors.white` fixo", "Read colours from `Theme.of(context).colorScheme` instead of a fixed `Colors.white`"), True),
      (L("Conferir o contraste de novo no tema escuro", "Check contrast again in the dark theme"), True),
      (L("Inverter as fotos dos pães com um filtro de cor, para combinarem com o fundo", "Invert the bread photos with a colour filter, so they match the background"), False),
      (L("Desenhar só o tema claro, porque o escuro é enfeite opcional", "Design only the light theme, because dark is optional decoration"), False)],
     L("Modo escuro é **outro tema completo**: cores vindas do `colorScheme` mudam sozinhas, as fixas não. Fotos ficam como são, e o contraste precisa ser medido de novo, porque cores que passam no claro podem falhar no escuro.", "Dark mode is **another full theme**: colours from the `colorScheme` change on their own, fixed ones don't. Photos stay as they are, and contrast must be measured again, because colours that pass in light can fail in dark."),
     [L("Cor fixa no código muda com o tema?", "Does a hard-coded colour change with the theme?"), L("Uma cor que passa no tema claro passa no escuro sem medir de novo?", "Does a colour that passes in the light theme pass in dark without measuring again?")]),
   escolha(L("O que este teste NÃO consegue garantir?", "What can this test NOT guarantee?"),
     [(L("Que cada alvo tocável do cartão tenha pelo menos 48 × 48 dp no Android", "That each tappable target in the card is at least 48 × 48 dp on Android"), False, L("Isso é exatamente o androidTapTargetGuideline.", "That's exactly androidTapTargetGuideline.")),
      (L("Que cada alvo tocável do cartão tenha um rótulo para o leitor de tela ler em voz alta", "That each tappable target in the card has a label for the screen reader to read aloud"), False, L("Isso é o labeledTapTargetGuideline.", "That's labeledTapTargetGuideline.")),
      (L("Que a ordem e o sentido do que o leitor fala façam sentido para uma pessoa", "That the order and meaning of what the reader says make sense to a person"), True, L("Isso: rótulo existir não quer dizer rótulo bom; só ouvindo se sabe.", "Right: a label existing doesn't mean a good label; only listening tells you."))],
     L("As diretrizes automáticas pegam **regras medíveis**: tamanho, rótulo presente, contraste. Se a leitura faz sentido, só um **teste manual** com TalkBack e VoiceOver (melhor ainda, com quem usa) responde.", "Automatic guidelines catch **measurable rules**: size, label present, contrast. Whether the reading makes sense, only a **manual test** with TalkBack and VoiceOver (better still, with people who use them) can answer."),
     [L("Duas das opções estão nos nomes das diretrizes.", "Two of the options are in the guideline names."), L("O que uma máquina não julga?", "What can't a machine judge?")],
     contexto=codigo(COD_GUIA, arquivo="test/cartao_pao_test.dart")),
   escolha(L("O Seu Anselmo também usa um teclado Bluetooth no tablet. No cadastro da farmácia, o Tab pula do Nome direto para o botão Enviar, e o foco não aparece na tela. O que você conserta?", "Seu Anselmo also uses a Bluetooth keyboard on his tablet. On the pharmacy sign-up, Tab jumps from Name straight to the Send button, and focus isn't visible on screen. What do you fix?"),
     [(L("Usar TextField de verdade no lugar dos campos com GestureDetector e mostrar o realce de foco", "Use real TextFields instead of the GestureDetector fields and show the focus highlight"), True, L("Isso: widgets de verdade entram na ordem de foco sozinhos, e o realce mostra onde se está.", "Right: real widgets join the focus order on their own, and the highlight shows where you are.")),
      (L("Desligar o teclado externo no app e pedir que ele use a tela de toque nos formulários", "Disable the external keyboard in the app and ask him to use the touchscreen on forms"), False, L("Teclado externo é tecnologia assistiva de muita gente; desligar exclui.", "An external keyboard is assistive tech for many people; disabling it excludes them.")),
      (L("Aumentar o tamanho da letra dos campos, para ele achar o foco olhando com mais atenção", "Make the fields' text bigger, so he can find the focus by looking more carefully"), False, L("Letra maior não põe o campo na ordem do Tab nem mostra o foco.", "Bigger text doesn't put the field in the Tab order or show focus."))],
     L("Teclado externo (e acesso por botão, o Switch Access) anda pela **ordem de foco**. Widgets do Material já entram nela e mostram o **realce de foco**; um GestureDetector não. Para ajustar a ordem, `FocusTraversalGroup` e `FocusTraversalOrder`; para atalhos, `Shortcuts` e `Actions`.", "An external keyboard (and switch access) moves through the **focus order**. Material widgets already join it and show the **focus highlight**; a GestureDetector doesn't. To adjust the order, `FocusTraversalGroup` and `FocusTraversalOrder`; for shortcuts, `Shortcuts` and `Actions`."),
     [L("Por que o Tab pula alguns campos?", "Why does Tab skip some fields?"), L("Quem desenha o realce do foco?", "What draws the focus highlight?")])],
  escolha(L("Uma família síria chegou à vila e o app ganha árabe, que se lê da direita para a esquerda. O que o código precisa usar?", "A Syrian family arrived in the village and the app gains Arabic, read right to left. What should the code use?"),
     [(L("`EdgeInsets.only(left: 16)` e `Alignment.centerLeft`, conferidos a olho em cada tela do app antes de cada versão", "`EdgeInsets.only(left: 16)` and `Alignment.centerLeft`, checked by eye on every screen of the app before each release"), False, L("\"Esquerda\" fixa fica errada em árabe: o início da linha passa a ser a direita.", "A fixed \"left\" is wrong in Arabic: the start of the line becomes the right.")),
      (L("Uma segunda versão de cada tela, escrita só para árabe, escolhida pelo idioma no build", "A second version of every screen, written just for Arabic, chosen by language in build"), False, L("Duplica tudo e envelhece mal; o Flutter já espelha sozinho.", "It duplicates everything and ages badly; Flutter already mirrors on its own.")),
      (L("`EdgeInsetsDirectional.only(start: 16)` e `AlignmentDirectional.centerStart`, que se espelham sozinhos", "`EdgeInsetsDirectional.only(start: 16)` and `AlignmentDirectional.centerStart`, which mirror on their own"), True, L("Isso: start e end seguem a direção do idioma.", "Right: start and end follow the language's direction."))],
     L("Mesma ideia de adaptação: em vez de \"esquerda\" e \"direita\", **início** e **fim**. Com as versões *Directional*, a tela se espelha sozinha quando o idioma é da direita para a esquerda.", "Same idea of adapting: instead of \"left\" and \"right\", **start** and **end**. With the *Directional* versions, the screen mirrors itself when the language runs right to left."),
     [L("Em árabe, onde começa a linha?", "In Arabic, where does a line start?"), L("Procure palavras que não dizem lado fixo.", "Look for words that don't name a fixed side.")]),
  L("Respeite o que a pessoa configurou: **letra do sistema** (sem altura fixa em volta de texto), **modo escuro**, **reduzir movimento** e **idioma** com plurais e direção. Teste no CI com **meetsGuideline** e à mão com o leitor de tela.", "Respect what the person has set: **system text size** (no fixed height around text), **dark mode**, **reduced motion** and **language** with plurals and direction. Test in CI with **meetsGuideline** and by hand with the screen reader."),
  [linha(L("Na loja, uma avaliação de uma estrela: \"Aumentei a letra do celular e o app da padaria continua miúdo\". Qual linha ignora o pedido dela?", "In the store, a one-star review: \"I made my phone's text bigger and the bakery app is still tiny\". Which line ignores her request?"),
     COD_SEM_ESCALA, 6,
     L("O `builder` troca o `MediaQuery` do app inteiro por um com `TextScaler.noScaling`: a escolha de letra do sistema deixa de chegar a qualquer `Text`. Apague esse `builder` e conserte os layouts que quebram (sem altura fixa, `Expanded`, `Wrap`). Se precisar de um limite em um lugar específico, use `textScaler.clamp(maxScaleFactor: ...)` só ali, e nunca abaixo de 200%.",
       "The `builder` replaces the whole app's `MediaQuery` with one using `TextScaler.noScaling`: the system text choice no longer reaches any `Text`. Delete that `builder` and fix the layouts that break (no fixed height, `Expanded`, `Wrap`). If you need a cap in one specific place, use `textScaler.clamp(maxScaleFactor: ...)` only there, and never below 200%."),
     [L("A escala da letra chega aos textos pelo MediaQuery.", "Text scale reaches the texts through MediaQuery."), L("Procure quem reescreve esse valor para o app todo.", "Look for whatever overwrites that value for the whole app.")],
     porques={9: L("O tema só muda cores e estilos; ele não anula a escala da letra.", "The theme only changes colours and styles; it doesn't cancel the text scale."),
              2: L("O título do app não interfere no tamanho da letra.", "The app title doesn't affect text size.")}),
   escolha(L("Para o cartão parar de quebrar com letra grande, o Pipo pôs `textScaler: TextScaler.noScaling` no MaterialApp. No celular dele, ficou perfeito. O que você diz?", "To stop the card breaking with large text, Pipo put `textScaler: TextScaler.noScaling` on MaterialApp. On his phone, it's perfect. What do you say?"),
     [(L("Que ele escondeu o problema: a letra grande some justo para quem mais precisa dela", "That he hid the problem: large text disappears exactly for those who need it most"), True, L("Isso: some o layout quebrado, some junto quem não lê letra pequena.", "Right: the broken layout goes away, and so do people who can't read small text.")),
      (L("Que ficou bom, mas o app fica mais lento, porque o texto passa a ser medido duas vezes", "That it's fine, but the app gets slower, because text is now measured twice"), False, L("Não há custo de desempenho relevante; o custo é de gente.", "There's no relevant performance cost; the cost is in people.")),
      (L("Que resolve só no Android, porque no iPhone o sistema aumenta a letra de qualquer jeito", "That it only works on Android, because on iPhone the system enlarges text anyway"), False, L("Vale nas duas plataformas, e por isso exclui nas duas.", "It applies on both platforms, and so it excludes on both."))],
     L("Conserte o **layout**, não a **letra**.", "Fix the **layout**, not the **text**."), [L("Quem aumenta a letra do celular?", "Who enlarges their phone's text?"), L("O que o app faz com esse pedido?", "What does the app do with that request?")])],
  resumo=L("Com a letra em 200% e o modo escuro, o app da padaria corta textos, sobrepõe botões e ofusca à noite.", "With text at 200% and dark mode, the bakery app cuts text, overlaps buttons and dazzles at night.")))

# ======================= Mundo 12 · Release =======================

COD_TESTE = """testWidgets('adicionar aumenta o carrinho', (tester) async {
  await tester.pumpWidget(const MaterialApp(home: Carrinho()));
  expect(find.text('Carrinho: 0'), findsOneWidget);
  await tester.tap(find.byIcon(Icons.add));
  expect(find.text('Carrinho: 1'), findsOneWidget);
});"""

COD_TESTE_REDE = """testWidgets('mostra erro sem rede', (tester) async {
  final api = ApiHttp(Uri.parse('https://api.kora.vila'));
  await tester.pumpWidget(MaterialApp(home: TelaOnibus(api: api)));
  await tester.pump();
  expect(find.text('Sem conexão. Tentar de novo?'), findsOneWidget);
});"""

COD_FAKE = """abstract interface class ApiHorarios {
  Future<List<Horario>> horarios(String linha);
}

class ApiFalsa implements ApiHorarios {
  ApiFalsa({this.falhar = false});
  final bool falhar;

  @override
  Future<List<Horario>> horarios(String linha) async {
    if (falhar) throw ApiException('sem rede');
    return [
      Horario('110', DateTime(2026, 12, 1, 7, 10)),
      Horario('110', DateTime(2026, 12, 1, 7, 40)),
    ];
  }
}

// no teste:
await tester.pumpWidget(MaterialApp(
  home: TelaOnibus(api: ApiFalsa(falhar: true)),
));"""

COD_WIDGET_BASE = """// as quatro versões do carrinho: Carrinho é a certa; B, C e D têm defeito
Widget _carrinho(int n, void Function()? somar, void Function()? esvaziar) => Column(
      children: [
        Text('Carrinho: $n'),
        IconButton(icon: const Icon(Icons.add), tooltip: 'Adicionar', onPressed: somar),
        FilledButton(onPressed: esvaziar, child: const Text('Esvaziar')),
      ],
    );

class Carrinho extends StatefulWidget {
  const Carrinho({super.key});
  @override
  State<Carrinho> createState() => _CarrinhoState();
}
class _CarrinhoState extends State<Carrinho> {
  int n = 0;
  @override
  Widget build(BuildContext context) => _carrinho(n, () => setState(() => n++), n == 0 ? null : () => setState(() => n = 0));
}

class CarrinhoB extends StatefulWidget {
  const CarrinhoB({super.key});
  @override
  State<CarrinhoB> createState() => _CarrinhoBState();
}
class _CarrinhoBState extends State<CarrinhoB> {
  int n = 0;
  @override
  Widget build(BuildContext context) => _carrinho(n, () { n++; }, n == 0 ? null : () => setState(() => n = 0));
}

class CarrinhoC extends StatefulWidget {
  const CarrinhoC({super.key});
  @override
  State<CarrinhoC> createState() => _CarrinhoCState();
}
class _CarrinhoCState extends State<CarrinhoC> {
  int n = 0;
  @override
  Widget build(BuildContext context) => _carrinho(n, () => setState(() => n += 2), n == 0 ? null : () => setState(() => n = 0));
}

class CarrinhoD extends StatefulWidget {
  const CarrinhoD({super.key});
  @override
  State<CarrinhoD> createState() => _CarrinhoDState();
}
class _CarrinhoDState extends State<CarrinhoD> {
  int n = 0;
  @override
  Widget build(BuildContext context) => _carrinho(n, () => setState(() => n++), n == 0 ? null : () => setState(() => n--));
}
"""

COD_WIDGET_INI = """import 'package:flutter_test/flutter_test.dart';

/// Seus testes de widget. `criar` devolve a tela a testar; o jogo passa as quatro versões.
void meusTestes(Widget Function() criar) {
  testWidgets('o carrinho começa vazio', (tester) async {
    await tester.pumpWidget(criar());
    expect(find.text('Carrinho: 0'), findsOneWidget);
  });
}"""

COD_WIDGET_SOL = """import 'package:flutter_test/flutter_test.dart';

/// Seus testes de widget. `criar` devolve a tela a testar; o jogo passa as quatro versões.
void meusTestes(Widget Function() criar) {
  testWidgets('o carrinho começa vazio', (tester) async {
    await tester.pumpWidget(criar());
    expect(find.text('Carrinho: 0'), findsOneWidget);
  });
  testWidgets('adicionar soma um de cada vez', (tester) async {
    await tester.pumpWidget(criar());
    await tester.tap(find.byTooltip('Adicionar'));
    await tester.pump();
    expect(find.text('Carrinho: 1'), findsOneWidget);
    await tester.tap(find.byTooltip('Adicionar'));
    await tester.pump();
    expect(find.text('Carrinho: 2'), findsOneWidget);
  });
  testWidgets('esvaziar zera o carrinho', (tester) async {
    await tester.pumpWidget(criar());
    await tester.tap(find.byTooltip('Adicionar'));
    await tester.pump();
    await tester.tap(find.byTooltip('Adicionar'));
    await tester.pump();
    await tester.tap(find.text('Esvaziar'));
    await tester.pump();
    expect(find.text('Carrinho: 0'), findsOneWidget);
  });
}"""

PRE_MEUS_TESTES = """class Horario {
  final String linha;
  final DateTime saida;
  Horario(this.linha, this.saida);
}

/// A versão do app: a próxima saída a partir de agora (saindo agora ainda vale),
/// ou null se não houver mais nenhuma. A lista pode vir fora de ordem.
Horario? proximo(List<Horario> horarios, DateTime agora) {
  Horario? melhor;
  for (final h in horarios) {
    if (h.saida.isBefore(agora)) continue;
    if (melhor == null || h.saida.isBefore(melhor.saida)) melhor = h;
  }
  return melhor;
}

DateTime t(int hora, int minuto) => DateTime(2026, 12, 1, hora, minuto);
bool sai(Horario? h, DateTime quando) => h != null && h.saida.isAtSameMomentAs(quando);

// outra versão certa, escrita de outro jeito
Horario? versaoOrdenada(List<Horario> hs, DateTime agora) {
  final f = hs.where((h) => !h.saida.isBefore(agora)).toList()..sort((a, b) => a.saida.compareTo(b.saida));
  return f.isEmpty ? null : f.first;
}

// versões com defeito, que os seus testes precisam reprovar
Horario? defeitoOrdem(List<Horario> hs, DateTime agora) {
  for (final h in hs) {
    if (!h.saida.isBefore(agora)) return h;
  }
  return null;
}

Horario? defeitoAgora(List<Horario> hs, DateTime agora) {
  Horario? m;
  for (final h in hs) {
    if (!h.saida.isAfter(agora)) continue;
    if (m == null || h.saida.isBefore(m.saida)) m = h;
  }
  return m;
}

Horario? defeitoFimDoDia(List<Horario> hs, DateTime agora) => proximo(hs, agora) ?? (hs.isEmpty ? null : hs.last);

Horario? defeitoVazia(List<Horario> hs, DateTime agora) => hs.isEmpty ? throw StateError('vazia') : proximo(hs, agora);"""

COD_MEUS_TESTES_INI = """/// Seus testes: devolva true só se `p` acertar todos os casos que você conferir.
bool meusTestes(Horario? Function(List<Horario>, DateTime) p) {
  final manha = [Horario('110', t(7, 10)), Horario('110', t(7, 40))];
  return sai(p(manha, t(7, 0)), t(7, 10));
}"""

COD_MEUS_TESTES_SOL = COD_MEUS_TESTES_INI.replace("""bool meusTestes(Horario? Function(List<Horario>, DateTime) p) {
  final manha = [Horario('110', t(7, 10)), Horario('110', t(7, 40))];
  return sai(p(manha, t(7, 0)), t(7, 10));
}""", """bool meusTestes(Horario? Function(List<Horario>, DateTime) p) {
  final foraDeOrdem = [Horario('110', t(7, 40)), Horario('110', t(7, 10)), Horario('110', t(8, 15))];
  try {
    if (!sai(p(foraDeOrdem, t(7, 0)), t(7, 10))) return false;  // lista fora de ordem
    if (!sai(p(foraDeOrdem, t(7, 10)), t(7, 10))) return false; // saindo agora ainda vale
    if (p(foraDeOrdem, t(9, 0)) != null) return false;          // acabou o dia
    if (p(<Horario>[], t(7, 0)) != null) return false;          // dia sem ônibus
  } catch (e) {
    return false;                                               // estourar também é defeito
  }
  return true;
}""")
assert COD_MEUS_TESTES_SOL != COD_MEUS_TESTES_INI

M.append(missao("m12a", 12, L("Testar antes da Dona Lurdes", "Test before Dona Lurdes does"), "pipo",
  L("Sexta à tarde, o Pipo mudou o cálculo do desconto da padaria e publicou. Sábado de manhã, o carrinho mostrava \"R$ 0,00\" para quem tinha cupom, e a Dona Lurdes vendeu vinte pães de graça. \"Mas eu testei!\", diz o Pipo. Testou: abriu o app no celular dele, sem cupom, e viu que \"estava funcionando\".",
    "Friday afternoon, Pipo changed the bakery's discount calculation and published. Saturday morning, the cart showed \"R$ 0.00\" for anyone with a coupon, and Dona Lurdes sold twenty loaves for free. \"But I tested it!\", says Pipo. He did: he opened the app on his own phone, without a coupon, and saw it \"was working\"."),
  L("Teste manual prova que **um caminho** funcionou **uma vez**. Teste automático roda **todos os caminhos combinados**, a cada mudança. No Flutter há três camadas: **unidade** (lógica pura em Dart, milissegundos, muitos), **widget** (monta um widget num ambiente falso com `testWidgets`, `pumpWidget`, `find`, `tap` e `pump`; segundos) e **integração** (o app inteiro num aparelho ou emulador com `integration_test`; minutos, poucos). Testes **golden** comparam a imagem de um componente com uma referência. A tela fala com a API por uma **interface**, e no teste entra um **dublê** (fake) que responde rápido, sempre igual, e falha quando você manda.",
    "A manual test proves that **one path** worked **once**. An automated test runs **every combination of paths**, on every change. Flutter has three layers: **unit** (pure Dart logic, milliseconds, many of them), **widget** (builds a widget in a fake environment with `testWidgets`, `pumpWidget`, `find`, `tap` and `pump`; seconds) and **integration** (the whole app on a device or emulator with `integration_test`; minutes, few of them). **Golden** tests compare a component's image with a reference. The screen talks to the API through an **interface**, and in the test a **double** (fake) steps in that answers fast, always the same, and fails when you tell it to."),
  [termo(L("Teste de widget", "Widget test"), L("Monta um widget sem aparelho, simula toques e confere o que aparece.", "Builds a widget without a device, simulates taps and checks what appears.")),
   termo(L("Dublê (fake)", "Test double (fake)"), L("Implementação de mentira de uma dependência, controlada pelo teste.", "A pretend implementation of a dependency, controlled by the test.")),
   termo(L("pump()", "pump()"), L("Avança um quadro no teste: só depois dele a tela reflete o setState.", "Advances one frame in the test: only after it does the screen reflect setState."))],
  [classificar(L("Qual camada de teste pega cada defeito mais cedo e mais barato?", "Which test layer catches each defect earliest and most cheaply?"),
     [("unid", L("Unidade", "Unit")), ("widget", L("Widget", "Widget")), ("integ", L("Integração", "Integration"))],
     [(L("O total do pedido sai R$ 0,00 quando há cupom de 10%", "The order total comes out R$ 0.00 when there's a 10% coupon"), "unid"),
      (L("A validação aceita um celular com 10 dígitos", "Validation accepts a mobile number with 10 digits"), "unid"),
      (L("O botão Adicionar não atualiza o contador na tela", "The Add button doesn't update the counter on screen"), "widget"),
      (L("A mensagem de erro não aparece quando a API falsa falha", "The error message doesn't appear when the fake API fails"), "widget"),
      (L("O app trava ao voltar da câmera num aparelho de verdade", "The app freezes when returning from the camera on a real device"), "integ"),
      (L("O fluxo de compra inteiro quebra entre o login e o pagamento", "The whole purchase flow breaks between login and payment"), "integ")],
     L("Conta e regra são **unidade**: funções puras, milissegundos. O que a tela mostra depois de um toque é **widget**. O que depende de **plataforma real** (câmera, plugins) ou de **várias telas juntas** é **integração**. Quanto mais baixo na pirâmide, mais rápido e mais barato.", "Sums and rules are **unit**: pure functions, milliseconds. What the screen shows after a tap is **widget**. What depends on the **real platform** (camera, plugins) or **several screens together** is **integration**. The lower in the pyramid, the faster and cheaper."),
     [L("Precisa de tela para testar uma conta?", "Do you need a screen to test a sum?"), L("Câmera de verdade só existe no aparelho.", "A real camera only exists on a device.")]),
   linha(L("O teste falha, mas o app funciona. Qual linha veio cedo demais, sem um `await tester.pump();` antes dela?", "The test fails, but the app works. Which line came too early, without an `await tester.pump();` before it?"),
     COD_TESTE, 5,
     L("O `tap` chama o `setState`, mas a tela só é redesenhada **no próximo quadro**. No teste, quadros só andam com `pump()`. Sem ele, a linha 5 procura \"Carrinho: 1\" numa tela que ainda mostra 0.", "The `tap` calls `setState`, but the screen is only redrawn **on the next frame**. In a test, frames only advance with `pump()`. Without it, line 5 looks for \"Cart: 1\" on a screen still showing 0."),
     [L("O que o setState pede, e quando isso acontece?", "What does setState ask for, and when does it happen?"), L("Quem confere o resultado depois do toque?", "Which line checks the result after the tap?")],
     porques={4: L("O toque está certo; o que falta é avançar um quadro depois dele.", "The tap is right; what's missing is advancing a frame after it."),
              3: L("Antes do toque não houve setState: a tela já está pronta.", "Before the tap there was no setState: the screen is already ready.")}),
   escolha(L("Por que a tela do ônibus é testada com `ApiFalsa` em vez da API de verdade?", "Why is the bus screen tested with `ApiFalsa` instead of the real API?"),
     [(L("Porque o teste fica rápido, sai igual em toda execução e provoca a falha de rede quando quiser", "Because the test stays fast, comes out the same every run and triggers the network failure at will"), True, L("Isso: controle total sobre a dependência que mais varia.", "Right: full control over the dependency that varies most.")),
      (L("Porque a ApiFalsa deixa o teste cobrir também o servidor e o banco de dados da padaria de uma vez só", "Because ApiFalsa lets the test also cover the bakery's server and database in one go"), False, L("É o contrário: o dublê isola a tela e deixa o servidor de fora.", "It's the opposite: the double isolates the screen and leaves the server out.")),
      (L("Porque assim o teste dispensa o pumpWidget e roda sem precisar montar a tela inteira", "Because that way the test skips pumpWidget and runs without having to build the whole screen first"), False, L("A tela continua sendo montada; só a fonte dos dados é falsa.", "The screen is still built; only the data source is fake."))],
     L("A tela recebe a API pelo **construtor**, como uma **interface**. No app, entra a real; no teste, o **dublê**. Assim dá para testar o estado de **erro** sem derrubar a internet de ninguém.", "The screen receives the API through its **constructor**, as an **interface**. In the app, the real one goes in; in the test, the **double**. That way you can test the **error** state without taking anyone's internet down."),
     [L("A rede real é sempre igual?", "Is the real network always the same?"), L("Como você faria a API real falhar de propósito?", "How would you make the real API fail on purpose?")],
     contexto=codigo(COD_FAKE)),
   escolha(L("Enquanto a ApiFalsa demora, a tela mostra um CircularProgressIndicator. O teste chama `pumpAndSettle()` e estoura o tempo. Por quê?", "While ApiFalsa is slow, the screen shows a CircularProgressIndicator. The test calls `pumpAndSettle()` and times out. Why?"),
     [(L("pumpAndSettle só funciona logo depois de um `tester.tap`, e aqui ninguém tocou na tela desde o início", "pumpAndSettle only works right after a `tester.tap`, and nobody has touched the screen since the start"), False, L("Ele funciona a qualquer momento; o problema é o que ele espera.", "It works at any time; the problem is what it waits for.")),
      (L("O indicador anima sem parar, então nunca chega o quadro sem animação que pumpAndSettle espera", "The indicator animates forever, so the animation-free frame pumpAndSettle waits for never comes"), True, L("Isso: use pump() com uma duração, ou faça o dublê responder.", "Right: use pump() with a duration, or make the double answer.")),
      (L("A ApiFalsa precisa de um `await` explícito no teste, senão o Future dela nunca termina", "ApiFalsa needs an explicit `await` in the test, otherwise its Future never completes"), False, L("O Future termina sozinho; quem não termina é a animação.", "The Future completes on its own; what never ends is the animation."))],
     L("`pumpAndSettle()` avança quadros **até não haver animação pendente**. Um indicador infinito nunca deixa isso acontecer. Use `pump(const Duration(seconds: 1))` para andar um tempo fixo.", "`pumpAndSettle()` advances frames **until no animation is pending**. An endless indicator never lets that happen. Use `pump(const Duration(seconds: 1))` to move a fixed amount of time."),
     [L("\"Settle\" quer dizer assentar, parar de mexer.", "\"Settle\" means to come to rest."), L("O indicador para de girar sozinho?", "Does the indicator stop spinning by itself?")]),
   escolha(L("Quando um teste golden vale a pena?", "When is a golden test worth it?"),
     [(L("Para conferir se a soma do pedido está certa, comparando a imagem do total com a referência", "To check the order sum is right, comparing the image of the total with the reference"), False, L("Conta se confere com teste de unidade, que diz exatamente o que errou.", "Sums are checked with a unit test, which says exactly what went wrong.")),
      (L("Para substituir os testes de widget, já que a imagem compara a tela inteira de uma vez e pega qualquer erro", "To replace widget tests, since the image compares the whole screen at once and catches any bug"), False, L("Golden diz que algo mudou, não o quê nem se está errado; é frágil como teste principal.", "A golden says something changed, not what or whether it's wrong; it's brittle as a main test.")),
      (L("Para travar a aparência de um componente estável, como o cartão do pão no tema claro e no escuro", "To lock the look of a stable component, like the bread card in light and dark themes"), True, L("Isso: pega mudança visual sem querer em algo que não devia mudar.", "Right: it catches accidental visual change in something that shouldn't change."))],
     L("Golden = **foto de referência** de um componente **estável**. Ótimo para pegar regressão visual (um tema que mudou sem querer); ruim para lógica e para telas que mudam toda semana.", "Golden = a **reference photo** of a **stable** component. Great at catching visual regressions (a theme that changed by accident); poor for logic and for screens that change every week."),
     [L("O que uma imagem não explica?", "What can an image not explain?"), L("Pense num componente que quase nunca muda.", "Think of a component that rarely changes.")]),
   dart(L("Agora o papel se inverte: você escreve os **testes**. `meusTestes` recebe uma versão de `proximo` e devolve `true` só se ela acertar todos os casos que você conferir. O jogo vai passar duas versões certas, escritas de jeitos diferentes (as duas têm que dar `true`, então compare resultados, não a função), e quatro versões do Pipo, cada uma com um defeito diferente (cada uma tem que dar `false`). Pense nos casos de borda: lista fora de ordem, ônibus saindo exatamente agora, dia que acabou, dia sem ônibus. E lembre que uma versão com defeito pode **estourar** em vez de errar.",
          "Now the roles flip: you write the **tests**. `meusTestes` receives a version of `proximo` and returns `true` only if it gets every case you check right. The game will pass two correct versions, written in different ways (both must give `true`, so compare results, not the function), and four of Pipo's versions, each with a different defect (each must give `false`). Think about edge cases: an unsorted list, a bus leaving exactly now, a day that's over, a day with no buses. And remember a defective version may **blow up** instead of getting it wrong."),
     COD_MEUS_TESTES_INI,
     [teste(L("Aceita a versão certa", "Accepts the correct version"), "meusTestes(proximo)", "true"),
      teste(L("Aceita outra versão certa, escrita de outro jeito", "Accepts another correct version, written differently"), "meusTestes(versaoOrdenada)", "true"),
      teste(L("Pega quem supõe a lista em ordem", "Catches the one assuming a sorted list"), "meusTestes(defeitoOrdem)", "false"),
      teste(L("Pega quem perde o ônibus saindo agora", "Catches the one missing the bus leaving now"), "meusTestes(defeitoAgora)", "false"),
      teste(L("Pega quem devolve um ônibus que já foi", "Catches the one returning a bus that has gone"), "meusTestes(defeitoFimDoDia)", "false"),
      teste(L("Pega quem estoura no dia sem ônibus", "Catches the one blowing up on a day with no buses"), "meusTestes(defeitoVazia)", "false")],
     COD_MEUS_TESTES_SOL,
     L("Um teste só do caso feliz aprova quase qualquer versão. Bons testes nascem dos **defeitos prováveis**: a ordem que se supôs, o `>` que devia ser `>=`, o fim da lista, a lista vazia. E o `try` faz o teste **reprovar** quem estoura, em vez de estourar junto. É assim que o Pipo teria pego o desconto do sábado: um teste com cupom, um sem, um com total zero.",
       "A happy-path-only test approves almost any version. Good tests come from **likely defects**: the assumed order, the `>` that should be `>=`, the end of the list, the empty list. And the `try` makes the test **fail** the version that blows up, instead of blowing up with it. That's how Pipo would have caught Saturday's discount: one test with a coupon, one without, one with a zero total."),
     [L("Pense nos defeitos prováveis de quem escreve `proximo`: a ordem que supôs, a borda do agora, o fim do dia e a lista vazia. Cada um pede um caso.", "Think about the likely defects of whoever writes `proximo`: the order they assumed, the edge of now, the end of the day and the empty list. Each needs its own case."),
      L("Um teste que estoura junto com a versão defeituosa não reprova nada: faça uma exceção virar reprovação, e só aprove se todos os casos passarem.", "A test that blows up along with the faulty version fails nothing: make an exception count as a failure, and only approve if every case passes.")],
     preludio=PRE_MEUS_TESTES,
     proibe=[regra_codigo(r"\bis!?\s", "Sem `is`: teste o que a função devolve, não quem ela é.", "No `is`: test what the function returns, not what it is."),
             regra_codigo(r"case\s+\w+\(", "Sem `case Tipo(...)`: teste o comportamento.", "No `case Type(...)`: test behaviour."),
             regra_codigo(r"runtimeType|toString|identical", "Sem descobrir qual versão chegou: teste o comportamento.", "No working out which version arrived: test behaviour."),
             regra_codigo(r"\b(proximo|versaoOrdenada|defeito[A-Z]\w*)\b", "Use só o `p` que chega: comparar com a versão pronta não testa nada.", "Use only the `p` you receive: comparing with the ready version tests nothing.")]),
   dart(L("Agora com **testes de widget**. Escreva em `meusTestes` os `testWidgets` que o carrinho precisa passar. O jogo roda os seus testes na versão certa (`Carrinho`, tudo tem que passar) e em três versões com defeito, que os seus testes precisam **reprovar**: uma que soma sem `setState`, uma que soma de dois em dois e uma em que **Esvaziar** não zera. Lembre: depois de `tap`, a tela só muda com `await tester.pump();`.",
          "Now with **widget tests**. Write in `meusTestes` the `testWidgets` the cart must pass. The game runs your tests on the correct version (`Carrinho`, everything must pass) and on three faulty versions your tests must **fail**: one that adds without `setState`, one that adds two at a time and one where **Esvaziar** doesn't reset. Remember: after `tap`, the screen only changes with `await tester.pump();`."),
     COD_WIDGET_INI,
     [teste(L("A versão certa passa nos seus testes", "The correct version passes your tests"), "await rodarTestesDeWidget(() => meusTestes(() => const Carrinho()))", "ok"),
      teste(L("Reprova a que soma sem setState", "Fails the one that adds without setState"), "(await rodarTestesDeWidget(() => meusTestes(() => const CarrinhoB()))).startsWith('falhou')", "true"),
      teste(L("Reprova a que soma de dois em dois", "Fails the one that adds two at a time"), "(await rodarTestesDeWidget(() => meusTestes(() => const CarrinhoC()))).startsWith('falhou')", "true"),
      teste(L("Reprova a que não zera ao esvaziar", "Fails the one that doesn't reset on Esvaziar"), "(await rodarTestesDeWidget(() => meusTestes(() => const CarrinhoD()))).startsWith('falhou')", "true")],
     COD_WIDGET_SOL,
     L("Um teste de widget monta a tela sem aparelho, **toca** e **confere**. A versão sem `setState` só é pega porque o teste chama `pump()` e olha a tela de novo: o número continua 0. A de dois em dois só cai com um segundo toque ou com a conferência exata do 1. E a do Esvaziar pede um caminho inteiro: adicionar mais de um, esvaziar, conferir zero (com um só item, `n--` também daria zero e passaria). Bons testes nascem do defeito que você imagina.",
       "A widget test builds the screen without a device, **taps** and **checks**. The version without `setState` is only caught because the test calls `pump()` and looks at the screen again: the number is still 0. The two-at-a-time one only falls with an exact check of 1 or a second tap. And the Esvaziar one needs a full path: add more than one, empty, check zero (with a single item, `n--` would also give zero and pass). Good tests come from the defect you imagine."),
     [L("Para cada defeito, imagine o que a pessoa veria de diferente na tela depois de um toque.", "For each defect, picture what the person would see differently on screen after a tap."),
      L("Esvaziar com um só item no carrinho não distingue zerar de tirar um: monte o caso que separa os dois.", "Emptying with a single item doesn't tell resetting from removing one: build the case that separates the two.")],
     widgets=True,
     exige=[regra_codigo(r"tester\.pump\(", "Usa `await tester.pump()` depois dos toques.", "Uses `await tester.pump()` after the taps.")],
     preludio=COD_WIDGET_BASE,
     proibe=[regra_codigo(r"\bis!?\s", "Sem `is`: teste o que a função devolve, não quem ela é.", "No `is`: test what the function returns, not what it is."),
             regra_codigo(r"case\s+\w+\(", "Sem `case Tipo(...)`: teste o comportamento.", "No `case Type(...)`: test behaviour."),
             regra_codigo(r"runtimeType|toString|identical", "Sem descobrir qual versão chegou: teste o comportamento.", "No working out which version arrived: test behaviour."),
             regra_codigo(r"\bCarrinho[A-D]?\s*\(|\bCarrinho[A-D]\b|_Carrinho|_carrinho", "Use só o `criar` que chega, sem citar as versões.", "Use only the `criar` you receive, without naming the versions.")])],
  escolha(L("Perto da meia-noite, a agenda do posto mostra as vagas de amanhã como se fossem de hoje. Que teste você escreve primeiro?", "Near midnight, the health post's schedule shows tomorrow's slots as if they were today's. Which test do you write first?"),
     [(L("Um teste de unidade da função de datas, com um relógio injetado marcando 23h59 em ponto", "A unit test of the date function, with an injected clock set to exactly 23:59"), True, L("Isso: reproduz o defeito em milissegundos, sem esperar a meia-noite.", "Right: it reproduces the bug in milliseconds, without waiting for midnight.")),
      (L("Um teste de integração no aparelho real, agendado para rodar todo dia à meia-noite", "An integration test on a real device, scheduled to run every day at midnight"), False, L("Lento, depende do relógio de verdade e só falha uma vez por dia.", "Slow, depends on the real clock and only fails once a day.")),
      (L("Um teste golden da tela da agenda, para comparar a imagem das vagas antes e depois", "A golden test of the schedule screen, to compare the image of the slots before and after"), False, L("A imagem não diz qual data está errada nem por quê.", "The image doesn't say which date is wrong or why."))],
     L("Mesma pirâmide, outro defeito: o erro é de **lógica de datas**, então o teste é de **unidade**, com o **relógio como dependência** (um dublê de `DateTime.now`).", "Same pyramid, different defect: the error is in **date logic**, so the test is a **unit** test, with the **clock as a dependency** (a double for `DateTime.now`)."),
     [L("Onde mora o erro: na tela ou na conta da data?", "Where's the error: in the screen or in the date calculation?"), L("Como testar 23h59 sem esperar?", "How do you test 23:59 without waiting?")]),
  L("**Muitos** testes de unidade, **vários** de widget e **poucos** de integração. A tela recebe as dependências por **interface**, e o teste usa **dublês**. No teste de widget, depois de um toque vem **pump()**.", "**Many** unit tests, **several** widget tests and **few** integration tests. Screens receive dependencies through an **interface**, and tests use **doubles**. In a widget test, a tap is followed by **pump()**."),
  [linha(L("Este teste passa na máquina do Pipo e falha no CI, que não tem acesso à internet. Qual linha deixa o teste depender do mundo de fora?", "This test passes on Pipo's machine and fails in CI, which has no internet access. Which line makes the test depend on the outside world?"),
     COD_TESTE_REDE, 2,
     L("O teste monta a tela com a **API de verdade**: o resultado depende da rede, do servidor e do horário. Para provar a tela de erro, injete o dublê: `TelaOnibus(api: ApiFalsa(falhar: true))`. Assim o teste é rápido, repetível e testa exatamente o caso pedido.",
       "The test builds the screen with the **real API**: the result depends on the network, the server and the time of day. To prove the error screen, inject the double: `TelaOnibus(api: ApiFalsa(falhar: true))`. That way the test is fast, repeatable and tests exactly the case asked for."),
     [L("Um teste de widget não deveria sair do aparelho.", "A widget test shouldn't leave the device."), L("Qual linha cria a dependência que fala com a rede?", "Which line creates the dependency that talks to the network?")],
     porques={4: L("O pump é necessário para a tela mostrar o resultado; o problema é de onde vem o resultado.", "The pump is needed for the screen to show the result; the problem is where the result comes from."),
              5: L("Conferir a mensagem de erro é o objetivo do teste.", "Checking the error message is the test's goal.")})],
  resumo=L("O Pipo testou o desconto no celular dele, sem cupom, e no sábado o carrinho deu pão de graça para quem tinha cupom.", "Pipo tested the discount on his own phone, without a coupon, and on Saturday the cart gave free bread to anyone with a coupon.")))

COD_SCRIPT = """flutter test
flutter build appbundle --release --obfuscate --split-debug-info=build/simbolos
rm -rf build/simbolos
firebase crashlytics:symbols:upload --app=$FIREBASE_APP_ID build/simbolos
fastlane supply --aab build/app/outputs/bundle/release/app-release.aab --track internal"""

COD_VERSAO_INI = """/// Devolve 'build', 'nome' ou null.
String? problema(String publicada, String nova) {
  if (nova.compareTo(publicada) <= 0) return 'build';
  return null;
}"""

COD_VERSAO_SOL = """int compararNomes(String a, String b) {
  final x = a.split('.').map(int.parse).toList();
  final y = b.split('.').map(int.parse).toList();
  for (var i = 0; i < x.length && i < y.length; i++) {
    if (x[i] != y[i]) return x[i] < y[i] ? -1 : 1;
  }
  return x.length.compareTo(y.length);
}

/// Devolve 'build', 'nome' ou null.
String? problema(String publicada, String nova) {
  final p = publicada.split('+'), n = nova.split('+');
  if (int.parse(n[1]) <= int.parse(p[1])) return 'build';
  if (compararNomes(n[0], p[0]) < 0) return 'nome';
  return null;
}"""

COD_GRADLE = """android {
    namespace = "vila.kora.padaria"
    defaultConfig {
        compileSdk = 36
        minSdk = 24
        targetSdk = 35
        versionCode = flutter.versionCode
        versionName = flutter.versionName
    }
}"""

COD_CI = """name: verificar
on:
  pull_request:
  push:
    branches: [main]
jobs:
  testes:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: subosito/flutter-action@v2
        with:
          flutter-version: 3.50.4
      - run: flutter pub get
      - run: dart format --output=none --set-exit-if-changed .
      - run: flutter analyze
      - run: flutter test --coverage
        continue-on-error: true"""

M.append(missao("m12b", 12, L("Da oficina para a loja", "From the workshop to the store"), "koala",
  L("O app de serviços de Kora está pronto: padaria, farmácia e ônibus 110. A Koala junta a equipe: \"Daqui a pouco, quinhentas pessoas vão instalar isso. Uma versão quebrada não se desfaz: ela fica no celular delas até a próxima chegar. Então vamos publicar como quem sabe disso.\" O Pipo já tinha o dedo no botão \"Enviar para produção\".",
    "Kora's services app is ready: bakery, pharmacy and bus 110. Koala gathers the team: \"Soon, five hundred people will install this. A broken version can't be undone: it stays on their phones until the next one arrives. So let's publish like people who know that.\" Pipo already had his finger on the \"Send to production\" button."),
  L("Publicar é um processo com freios. A **versão** no pubspec tem nome e número de build (`version: 1.0.1+2`): o nome é para gente, o **build precisa subir a cada envio**. O pacote é um **App Bundle** assinado com a **chave de upload**; o Google guarda a chave de assinatura final (**Play App Signing**). Antes de todo mundo, **faixas**: teste interno, fechado, aberto, e **produção escalonada** (5%, 20%, 100%), que dá para **interromper**. Conta pessoal nova no Google Play só chega à produção depois de um **teste fechado com pelo menos 12 testadores por 14 dias seguidos**, e desde 31/08/2026 toda atualização precisa mirar o **Android 16 (targetSdk 36)**. No iOS: **certificado de distribuição** e **perfil de provisionamento**, arquivo no Xcode, **TestFlight** e a **revisão da Apple**; as dependências nativas migram do CocoaPods, que deixa de receber publicações em dezembro de 2026, para o **Swift Package Manager**. E o app adota o ciclo de vida **UIScene**: a partir do Xcode 27 (SDK do iOS 27), app UIKit sem ele nem abre. O Flutter 3.41 migra sozinho um AppDelegate que ninguém mexeu (o build avisa `Finished migration to UIScene lifecycle`); um AppDelegate personalizado pede migração à mão, levando para o SceneDelegate o que dependia de `applicationDidBecomeActive` ou de `application:openURL:`. Um **CI** roda formatação, análise e testes em todo pull request e barra o que falhar. Ambientes separados com **flavors** e `--dart-define-from-file`. **Ofuscação** (`--obfuscate --split-debug-info`) exige **guardar os símbolos**, ou as falhas chegam ilegíveis. Depois, **monitorar** falhas e travamentos (ANR). E saber quando **nativo** (Kotlin com Compose, Swift com SwiftUI) é melhor que Flutter.",
    "Publishing is a process with brakes. The **version** in pubspec has a name and a build number (`version: 1.0.1+2`): the name is for people, the **build must go up with every upload**. The package is an **App Bundle** signed with the **upload key**; Google keeps the final signing key (**Play App Signing**). Before everyone, **tracks**: internal, closed and open testing, then **staged production** (5%, 20%, 100%), which can be **halted**. A new personal Google Play account only reaches production after a **closed test with at least 12 testers for 14 days in a row**, and since 31/08/2026 every update must target **Android 16 (targetSdk 36)**. On iOS: a **distribution certificate** and a **provisioning profile**, an Xcode archive, **TestFlight** and **Apple's review**; native dependencies move from CocoaPods, which stops taking new releases in December 2026, to **Swift Package Manager**. And the app adopts the **UIScene** life cycle: from Xcode 27 (iOS 27 SDK), a UIKit app without it won't even launch. Flutter 3.41 migrates an untouched AppDelegate on its own (the build prints `Finished migration to UIScene lifecycle`); a customised AppDelegate needs a manual migration, moving to the SceneDelegate whatever relied on `applicationDidBecomeActive` or `application:openURL:`. **CI** runs formatting, analysis and tests on every pull request and blocks whatever fails. Separate environments with **flavors** and `--dart-define-from-file`. **Obfuscation** (`--obfuscate --split-debug-info`) means **keeping the symbols**, or crash reports arrive unreadable. Afterwards, **monitor** crashes and freezes (ANRs). And know when **native** (Kotlin with Compose, Swift with SwiftUI) beats Flutter."),
  [termo(L("Número de build", "Build number"), L("Parte depois do + na versão; a loja recusa um número repetido ou menor.", "The part after the + in the version; the store rejects a repeated or lower number.")),
   termo(L("Chave de upload", "Upload key"), L("Chave sua que assina o pacote enviado; a loja confere e reassina com a chave final.", "Your key that signs the uploaded package; the store checks it and re-signs with the final key.")),
   termo(L("Lançamento escalonado", "Staged rollout"), L("Entregar a versão a uma porcentagem crescente de pessoas, podendo interromper.", "Delivering the version to a growing percentage of people, with the option to halt."))],
  [lab(L("Faça a versão nova da padaria ser aceita pela loja, testada antes e lançada com risco baixo.", "Get the bakery's new version accepted by the store, tested beforehand and released with low risk."),
     "publicar", ["versao", "assinatura", "testes", "faixa"], {"versao": "repete", "assinatura": "debug", "testes": "nenhum", "faixa": "producao"},
     ["aceita_loja", "testado", "risco_baixo"], {"versao": "sobe", "assinatura": "upload", "testes": "ci", "faixa": "escalonada"},
     L("A loja só aceita **build novo** (1.0.1+2) assinado com a **chave de upload**. Os **testes no CI** rodam antes de cada envio, e o lançamento **escalonado** limita o estrago se algo escapar.", "The store only accepts a **new build** (1.0.1+2) signed with the **upload key**. **CI tests** run before every upload, and a **staged** rollout limits the damage if something slips through."),
     [L("A loja diz por que recusou: leia a primeira linha.", "The store says why it rejected: read the first line."), L("Aceito não quer dizer seguro: olhe as outras duas checagens.", "Accepted doesn't mean safe: look at the other two checks.")]),
   escolha(L("Você corrigiu um erro de digitação e vai enviar de novo à Play Store. Qual é a próxima versão?", "You fixed a typo and will upload to the Play Store again. What's the next version?"),
     [(L("`2.3.1+41`: o nome sobe e o build pode ficar igual", "`2.3.1+41`: the name goes up and the build can stay the same"), False, L("A loja recusa: o build 41 já foi usado.", "The store rejects it: build 41 has already been used.")),
      (L("`2.3.0+41`: o mesmo pacote, só que reassinado", "`2.3.0+41`: the same package, just re-signed"), False, L("Reassinar não muda o número; a loja recusa da mesma forma.", "Re-signing doesn't change the number; the store rejects it all the same.")),
      (L("`2.3.1+42`: correção no nome e número de build maior", "`2.3.1+42`: a patch in the name and a higher build number"), True, L("Isso: o nome conta para gente, o build para a loja.", "Right: the name speaks to people, the build to the store."))],
     L("O número depois do **+** vira o **versionCode** (Android) e o **CFBundleVersion** (iOS): **sempre maior** que o anterior. O nome segue a convenção de versão semântica: correção sobe o último número.", "The number after the **+** becomes the **versionCode** (Android) and the **CFBundleVersion** (iOS): **always higher** than the last. The name follows semantic versioning: a fix bumps the last number."),
     [L("A loja olha qual das duas partes?", "Which of the two parts does the store look at?"), L("Pode repetir um número já enviado?", "Can you repeat a number already uploaded?")],
     contexto=codigo("version: 2.3.0+41", arquivo="pubspec.yaml")),
   dart(L("O Pipo vive errando a versão no envio. Escreva `problema(publicada, nova)` para o CI conferir antes de mandar à loja. Versões vêm como no pubspec, `nome+build` (ex.: `1.10.0+41`). Devolva `'build'` se o número de build **não subiu**, `'nome'` se o nome **voltou para trás** (compare número a número: 1.10.0 vem depois de 1.9.9) e `null` se está tudo certo. Se os dois estiverem errados, `'build'` primeiro.",
          "Pipo keeps getting the version wrong on upload. Write `problema(publicada, nova)` so CI checks it before sending to the store. Versions come as in pubspec, `name+build` (e.g. `1.10.0+41`). Return `'build'` if the build number **didn't go up**, `'nome'` if the name **went backwards** (compare number by number: 1.10.0 comes after 1.9.9) and `null` if all is well. If both are wrong, `'build'` first."),
     COD_VERSAO_INI,
     [teste(L("Correção comum", "An ordinary fix"), "problema('1.4.2+37', '1.4.3+38')", "null"),
      teste(L("1.10 vem depois de 1.9", "1.10 comes after 1.9"), "problema('1.9.0+40', '1.10.0+41')", "null"),
      teste(L("Build repetido", "Repeated build"), "problema('1.4.2+37', '1.4.3+37')", "build"),
      teste(L("Build 9 é menor que 37, embora o texto \"9\" venha depois", "Build 9 is lower than 37, though the text \"9\" sorts later"), "problema('1.4.2+37', '1.4.3+9')", "build"),
      teste(L("Nome voltou para trás", "Name went backwards"), "problema('2.0.0+50', '1.9.9+51')", "nome"),
      teste(L("Mesmo nome, build novo: pode", "Same name, new build: allowed"), "problema('1.4.2+37', '1.4.2+38')", "null")],
     COD_VERSAO_SOL,
     L("Comparar versões como **texto** erra duas vezes: \"1.10.0\" < \"1.9.0\" e \"9\" > \"37\". O certo é separar no `+` e no `.`, converter para **número** e comparar posição a posição. A loja olha o **build** (versionCode no Android, CFBundleVersion no iOS), que precisa subir sempre; o nome é para gente, e um nome que volta para trás confunde quem atualiza e os relatórios de falha.",
       "Comparing versions as **text** fails twice: \"1.10.0\" < \"1.9.0\" and \"9\" > \"37\". The right way is to split on `+` and `.`, convert to **numbers** and compare position by position. The store looks at the **build** (versionCode on Android, CFBundleVersion on iOS), which must always go up; the name is for people, and a name going backwards confuses whoever updates and the crash reports."),
     [L("Separe as duas partes da versão e trate cada uma como número, nunca como texto: como texto, 9 vem depois de 37.", "Split the version into its two parts and treat each as a number, never as text: as text, 9 comes after 37."),
      L("No nome, compare posição por posição; a primeira diferença decide quem é maior, e só se todas forem iguais o tamanho desempata.", "In the name, compare position by position; the first difference decides which is bigger, and only if all are equal does length break the tie.")]),
   linha(L("Na sexta, um teste quebrado passou pelo CI e o pacote foi gerado assim mesmo. Qual linha deixou isso acontecer?", "On Friday, a broken test got through CI and the package was built anyway. Which line let that happen?"),
     COD_CI, 18,
     L("`continue-on-error: true` transforma a falha dos testes em aviso: o passo fica amarelo e o trabalho segue até o build. Tire a linha; se um teste é instável, conserte o teste em vez de calar a suíte inteira. E marque esse trabalho como **obrigatório** na proteção da branch main, para nenhum PR entrar vermelho. Repare também na linha 13: a versão do Flutter fica **fixa** (ou lida de um arquivo com `flutter-version-file`), para o build de hoje e o de daqui a um mês saírem iguais. O App Bundle de release não roda em todo PR: ele sai num fluxo separado, disparado por uma tag de versão, com a chave de upload vinda dos segredos.",
       "`continue-on-error: true` turns test failures into a warning: the step goes yellow and the job carries on to the build. Remove the line; if a test is flaky, fix the test instead of silencing the whole suite. And mark this job as **required** in the main branch protection, so no PR merges red. Notice line 13 too: the Flutter version is **pinned** (or read from a file with `flutter-version-file`), so today's build and next month's come out the same. The release App Bundle doesn't run on every PR: it comes from a separate workflow, triggered by a version tag, with the upload key coming from secrets."),
     [L("Procure algo que mude o que acontece quando um passo falha.", "Look for something that changes what happens when a step fails."), L("Está logo abaixo do passo dos testes.", "It's right below the test step.")],
     porques={17: L("Rodar os testes com cobertura está certo; o problema é o que acontece quando eles falham.", "Running the tests with coverage is fine; the problem is what happens when they fail."),
              15: L("Conferir a formatação é bom e barra o PR quando falha, como deve.", "Checking formatting is good and blocks the PR when it fails, as it should."),
              13: L("Fixar a versão do Flutter é o certo: deixa o build reprodutível.", "Pinning the Flutter version is right: it makes the build reproducible.")},
     contexto=None),
   ordenar(L("Ponha em ordem o caminho da versão até todo mundo.", "Put the version's path to everyone in order."),
     [L("`flutter test` e `integration_test` passam no CI", "`flutter test` and `integration_test` pass in CI"),
      L("Gerar o App Bundle de release, assinado com a chave de upload", "Build the release App Bundle, signed with the upload key"),
      L("Enviar à faixa de teste interno e usar no próprio aparelho", "Upload to the internal testing track and use it on your own phone"),
      L("Promover para o teste fechado: 12 moradores voluntários, 14 dias seguidos", "Promote to closed testing: 12 volunteer residents, 14 days in a row"),
      L("Produção escalonada: 5%, depois 20%, depois 100%, olhando as falhas", "Staged production: 5%, then 20%, then 100%, watching for crashes")],
     L("Cada degrau mostra o app para **mais gente** só depois de o degrau anterior provar que está tudo bem. Do CI à equipe, da equipe aos voluntários, dos voluntários a uma fatia da vila e, por fim, a todos.", "Each step shows the app to **more people** only after the previous one proved all is well. From CI to the team, from the team to volunteers, from volunteers to a slice of the village and, finally, to everyone."),
     [L("Nada sai da oficina sem os testes passarem.", "Nothing leaves the workshop without tests passing."), L("100% é sempre o último passo.", "100% is always the last step.")]),
   escolha(L("O CI que gera a versão de iPhone para com \"No profiles for 'vila.kora.servicos' were found\". O que está faltando na máquina do CI?", "The CI job building the iPhone version stops with \"No profiles for 'vila.kora.servicos' were found\". What's missing on the CI machine?"),
     [(L("O perfil de provisionamento desse app, ligado ao certificado Apple Distribution", "The provisioning profile for that app, tied to the Apple Distribution certificate"), True, L("Isso: o perfil diz que este app, com este certificado, pode ir para a App Store.", "Right: the profile says this app, with this certificate, may go to the App Store.")),
      (L("A chave de upload do Android, que o Xcode também usa para assinar o pacote do iPhone", "The Android upload key, which Xcode also uses to sign the iPhone package"), False, L("Cada loja tem a sua assinatura; o Xcode não sabe nada do keystore Android.", "Each store has its own signing; Xcode knows nothing about the Android keystore.")),
      (L("A senha da conta Apple de alguém da equipe, digitada no Xcode da máquina do CI", "Someone on the team's Apple account password, typed into Xcode on the CI machine"), False, L("Senha pessoal no CI é risco e quebra com a verificação em dois fatores; usa-se chave da API do App Store Connect.", "A personal password on CI is a risk and breaks with two-factor authentication; you use an App Store Connect API key."))],
     L("Assinar para a App Store pede **certificado** (quem assina) e **perfil de provisionamento** (este app, com esta capacidade, nesta loja). No CI, os dois chegam por segredos ou por ferramentas como o fastlane match, com uma **chave da API do App Store Connect**, nunca com a senha de alguém.", "Signing for the App Store needs a **certificate** (who signs) and a **provisioning profile** (this app, with these capabilities, for this store). On CI, both arrive via secrets or tools like fastlane match, with an **App Store Connect API key**, never someone's password."),
     [L("O erro fala de perfil, não de chave.", "The error mentions a profile, not a key."), L("O que liga um app a um certificado na Apple?", "What ties an app to a certificate at Apple?")]),
   multipla(L("Dezembro de 2026, primeira versão do app de serviços nas duas lojas. Quais destas exigências valem e precisam estar no plano?", "December 2026, the services app's first version in both stores. Which of these requirements apply and must be in the plan?"),
     [(L("Edge-to-edge com targetSdk 36: não dá mais para desligar, e todo conteúdo respeita as barras", "Edge-to-edge with targetSdk 36: it can't be switched off any more, and all content respects the bars"), True),
      (L("Tablet deitado: com targetSdk 36, telas a partir de 600 dp ignoram a trava de orientação", "Landscape tablets: with targetSdk 36, screens from 600 dp ignore the orientation lock"), True),
      (L("Bibliotecas nativas (.so) alinhadas a páginas de 16 KB, cobradas pelo Google Play", "Native libraries (.so) aligned to 16 KB pages, which Google Play requires"), True),
      (L("Build com Xcode 26 e o SDK do iOS 26, exigido pela App Store desde abril de 2026", "A build with Xcode 26 and the iOS 26 SDK, required by the App Store since April 2026"), True),
      (L("Responder ao questionário novo de classificação etária no App Store Connect", "Answer the new age rating questionnaire in App Store Connect"), True),
      (L("Conferir a migração para o ciclo de vida UIScene, que o Xcode 27 vai exigir", "Check the migration to the UIScene life cycle, which Xcode 27 will require"), True),
      (L("Publicar um APK universal, porque o App Bundle virou opcional para apps novos na loja", "Publish a universal APK, because the App Bundle became optional for new apps in the store"), False),
      (L("Subir o minSdk para 36, para o app só instalar em aparelhos que já têm Android 16", "Raise minSdk to 36, so the app only installs on devices that already run Android 16"), False),
      (L("Pedir o rastreamento (ATT) ao abrir, mesmo sem anúncios, porque a revisão da Apple cobra", "Ask for tracking (ATT) at launch, even with no ads, because Apple's review demands it"), False)],
     L("Cada ano as lojas sobem a régua. Com **targetSdk 36**, o Android 16 tira a opção de fugir do **edge-to-edge** e, em telas com o lado menor a partir de **600 dp**, ignora a trava de orientação e de redimensionamento (no Android seguinte, sem opção de desligar): o layout adaptativo do mundo 2 deixa de ser opcional. Todo app Flutter tem código nativo (o motor é uma `.so`), então o alinhamento a **16 KB** vale: as versões recentes do Flutter já geram certo, e o risco são plugins antigos com bibliotecas próprias. Na Apple, desde 28/04/2026 só entra build de **Xcode 26** com SDK do iOS 26, o novo sistema de **classificação etária** pede respostas atualizadas, e o **UIScene** precisa estar adotado antes do Xcode 27, quando app sem ele deixa de abrir. O ATT só entra se o app rastreia a pessoa entre apps de outras empresas; sem rastreamento, a Apple diz que não há o que pedir. Já o **App Bundle** segue obrigatório no Google Play, e o **minSdk** é decisão sua: 36 deixaria de fora quase toda a vila.",
       "Every year the stores raise the bar. With **targetSdk 36**, Android 16 removes the way out of **edge-to-edge** and, on screens whose smaller side is at least **600 dp**, ignores orientation and resizability locks (in the next Android, with no opt-out): world 2's adaptive layout stops being optional. Every Flutter app has native code (the engine is a `.so`), so **16 KB** alignment applies: recent Flutter versions already build it right, and the risk is old plugins with their own libraries. At Apple, since 28/04/2026 only builds from **Xcode 26** with the iOS 26 SDK get in, the new **age rating** system needs updated answers, and **UIScene** must be adopted before Xcode 27, when an app without it stops launching. ATT only comes in if the app tracks the person across other companies' apps; without tracking, Apple says there's nothing to ask. The **App Bundle** is still mandatory on Google Play, and **minSdk** is your call: 36 would leave out almost the whole village."),
     [L("Separe exigência da loja de decisão do projeto: o alvo é exigido, o mínimo é escolha sua.", "Separate store requirements from project decisions: the target is required, the minimum is your choice."), L("Para cada item, pergunte que loja ou sistema cobra aquilo, e desde quando.", "For each item, ask which store or system demands it, and since when.")])],
  escolha(L("Agora é a primeira versão para iPhone. Qual caminho você segue?", "Now it's the first iPhone version. Which path do you follow?"),
     [(L("Gerar um arquivo com `flutter build` e mandar o instalador direto aos moradores pelo WhatsApp", "Build a file with `flutter build` and send the installer straight to the residents over WhatsApp"), False, L("O iPhone não instala apps fora da loja assim; e ninguém revisou nada.", "iPhones don't install apps from outside the store like that; and nobody reviewed anything.")),
      (L("Arquivar e enviar ao App Store Connect, testar pelo TestFlight e só então pedir a revisão", "Archive and upload to App Store Connect, test through TestFlight and only then request review"), True, L("Isso: os mesmos degraus, com as ferramentas da Apple.", "Right: the same steps, with Apple's tools.")),
      (L("Mandar direto para a revisão da Apple, que testa o app inteiro no lugar da equipe", "Send it straight to Apple's review, which tests the whole app in the team's place"), False, L("A revisão confere regras da loja, não os fluxos da padaria.", "Review checks store rules, not the bakery's flows."))],
     L("Mesma lógica de degraus, outra loja: **TestFlight** faz o papel das faixas de teste, e a **revisão da Apple** vem depois de a equipe ter testado, não no lugar disso.", "Same step-by-step logic, different store: **TestFlight** plays the role of the testing tracks, and **Apple's review** comes after the team has tested, not instead of it."),
     [L("Onde ficam os testadores no mundo da Apple?", "Where do testers live in Apple's world?"), L("A revisão da Apple testa seus fluxos?", "Does Apple's review test your flows?")]),
  L("**Build maior** a cada envio, **chave de upload** no Android, **certificado e perfil** no iOS, **CI** que barra o que falha, **faixas** (12 testadores por 14 dias em conta nova) e **produção escalonada**. **targetSdk** em dia (com edge-to-edge e telas grandes testados), **16 KB**, **Xcode 26**, ciclo de vida **UIScene** e dependências no **Swift Package Manager**.", "A **higher build** on every upload, the **upload key** on Android, **certificate and profile** on iOS, **CI** that blocks failures, **tracks** (12 testers for 14 days on a new account) and **staged production**. An up-to-date **targetSdk** (with edge-to-edge and large screens tested), **16 KB**, **Xcode 26**, the **UIScene** life cycle and dependencies on **Swift Package Manager**."),
  [escolha(L("Com 5% da vila na 2.0 da padaria, os travamentos (ANR) sobem de 0,2% para 0,9%. O que o lançamento escalonado garantiu?", "With 5% of the village on the bakery's 2.0, freezes (ANRs) rise from 0.2% to 0.9%. What did the staged rollout guarantee?"),
     [(L("Que o defeito chegou a poucos, e dá para interromper antes dos outros 95%", "That the defect reached few people, and you can halt before the other 95%"), True, L("Isso: errar para poucos e parar a tempo.", "Right: fail for few and stop in time.")),
      (L("Que os 5% voltam sozinhos para a versão anterior quando os números pioram", "That the 5% roll back to the previous version on their own when the numbers get worse"), False, L("Quem já atualizou fica na 2.0; voltar exige uma versão nova com build maior.", "Whoever updated stays on 2.0; going back needs a new version with a higher build.")),
      (L("Que a revisão da loja olhe de novo a versão antes de passar dos 5%", "That the store's review looks at the version again before it goes past 5%"), False, L("A revisão acontece uma vez, antes de qualquer porcentagem.", "Review happens once, before any percentage."))],
     L("Escalonar = **errar para poucos** e **interromper** a tempo.", "Staging = **failing for few** and **halting** in time."), [L("Quantas pessoas viram o defeito?", "How many people saw the defect?"), L("Quem já atualizou volta sozinho?", "Do people who updated go back on their own?")]),
   linha(L("Em setembro de 2026, a Play Console recusa a atualização da padaria por causa do nível de API. Qual linha do Gradle você muda?", "In September 2026, the Play Console rejects the bakery update over its API level. Which Gradle line do you change?"),
     COD_GRADLE, 6,
     L("Desde 31/08/2026, atualizações no Google Play precisam mirar o **Android 16 (API 36)**. Suba o `targetSdk` para 36 e **teste** as mudanças dessa versão: edge-to-edge sem opção de desligar, voltar preditivo e telas grandes sem trava de orientação. O `minSdk` é o aparelho mais antigo que instala, e nada obriga a mexer nele.",
       "Since 31/08/2026, Google Play updates must target **Android 16 (API 36)**. Raise `targetSdk` to 36 and **test** that version's changes: edge-to-edge with no opt-out, predictive back and large screens without orientation locks. `minSdk` is the oldest device that installs, and nothing forces you to touch it."),
     [L("A regra da loja é sobre o alvo, não sobre o mínimo.", "The store's rule is about the target, not the minimum."), L("Qual linha diz para qual Android o app foi testado?", "Which line says which Android the app was tested for?")],
     porques={5: L("O minSdk é o aparelho mais antigo que instala; a loja não exige mudar.", "minSdk is the oldest device that installs; the store doesn't require changing it."),
              4: L("O compileSdk já está em 36; é o alvo que ficou para trás.", "compileSdk is already 36; it's the target that's behind."),
              7: L("O número de build sobe a cada envio, mas não é o motivo da recusa.", "The build number goes up each upload, but it's not why it was rejected.")}),
   escolha(L("O build do iPhone avisa que um plugin de mapas, parado há dois anos, só tem Podspec, sem Package.swift. O que você faz?", "The iPhone build warns that a maps plugin, abandoned for two years, only has a Podspec, no Package.swift. What do you do?"),
     [(L("Copiar o Podspec para dentro do projeto e seguir usando o CocoaPods", "Copy the Podspec into the project and keep using CocoaPods"), False, L("Funciona hoje, mas o trunk do CocoaPods ficou só de leitura em 2/12/2026: nenhuma correção nova chega por ali, e a dívida cresce.", "It works today, but the CocoaPods trunk went read-only on 2/12/2026: no new fix arrives that way, and the debt grows.")),
      (L("Trocar por um plugin mantido que já suporte o Swift Package Manager", "Swap it for a maintained plugin that supports Swift Package Manager"), True, L("Isso: dependência viva e no gerenciador que o ecossistema adotou.", "Right: a living dependency, on the manager the ecosystem adopted.")),
      (L("Tirar o iPhone do app até o autor do plugin voltar a publicar versões", "Drop iPhone from the app until the plugin's author publishes new versions"), False, L("Parar uma plataforma inteira por uma dependência é custo demais.", "Stopping a whole platform over one dependency costs far too much."))],
     L("Nada quebra em dezembro: os pods que já existem continuam instalando, e o Flutter volta ao CocoaPods sozinho para plugins sem Package.swift. O problema é de **manutenção**: com o trunk só de leitura desde 2/12/2026, um plugin parado e preso ao CocoaPods não recebe mais correções. O caminho é um plugin vivo no **Swift Package Manager**.", "Nothing breaks in December: existing pods keep installing, and Flutter falls back to CocoaPods by itself for plugins without a Package.swift. The problem is **maintenance**: with the trunk read-only since 2/12/2026, an abandoned plugin tied to CocoaPods gets no more fixes. The way forward is a living plugin on **Swift Package Manager**."),
     [L("O que muda no CocoaPods em dezembro de 2026: o que já existe para de funcionar, ou o que é novo deixa de chegar?", "What changes in CocoaPods in December 2026: does what exists stop working, or does what's new stop arriving?"), L("Plugin parado vai se consertar sozinho?", "Will an abandoned plugin fix itself?")])],
  resumo=L("O app de serviços de Kora está pronto, e o Pipo quer mandar direto para produção, para todo mundo.", "Kora's services app is ready, and Pipo wants to send it straight to production, for everyone.")))

PRE_ATUALIZA = """enum Atualizacao { nenhuma, sugerir, obrigar }

abstract interface class ConfigRemota {
  /// Ex.: {'versao_minima': '1.4.0', 'versao_recomendada': '1.5.2'}. Pode demorar ou falhar.
  Future<Map<String, Object?>> buscar();
}

int compararNomes(String a, String b) {
  final x = a.split('.').map(int.parse).toList();
  final y = b.split('.').map(int.parse).toList();
  for (var i = 0; i < x.length && i < y.length; i++) {
    if (x[i] != y[i]) return x[i] < y[i] ? -1 : 1;
  }
  return x.length.compareTo(y.length);
}

// dublê usado pelos testes
class ConfigFalsa implements ConfigRemota {
  final Map<String, Object?> valores;
  final Duration demora;
  final bool falha;
  ConfigFalsa(this.valores, {this.demora = Duration.zero, this.falha = false});
  Future<Map<String, Object?>> buscar() async {
    await Future.delayed(demora);
    if (falha) throw Exception('sem sinal');
    return valores;
  }
}

final kora = <String, Object?>{'versao_minima': '1.4.0', 'versao_recomendada': '1.5.2'};"""

COD_ATUALIZA_INI = """Future<Atualizacao> verificar(ConfigRemota cfg, String instalada,
    {Duration limite = const Duration(seconds: 3)}) async {
  final m = await cfg.buscar();
  if (compararNomes(instalada, m['versao_minima'] as String) < 0) return Atualizacao.obrigar;
  return Atualizacao.sugerir;
}"""

COD_ATUALIZA_SOL = COD_ATUALIZA_INI.replace("""  final m = await cfg.buscar();
  if (compararNomes(instalada, m['versao_minima'] as String) < 0) return Atualizacao.obrigar;
  return Atualizacao.sugerir;
}""", """  Map<String, Object?> m;
  try {
    m = await cfg.buscar().timeout(limite);
  } catch (e) {
    return Atualizacao.nenhuma; // sem resposta, ninguém fica trancado fora do app
  }
  final minima = m['versao_minima'];
  final recomendada = m['versao_recomendada'];
  if (minima is String && compararNomes(instalada, minima) < 0) return Atualizacao.obrigar;
  if (recomendada is String && compararNomes(instalada, recomendada) < 0) return Atualizacao.sugerir;
  return Atualizacao.nenhuma;
}""")
assert COD_ATUALIZA_SOL != COD_ATUALIZA_INI

COD_VERIFICAR_VELHO = """Future<Atualizacao> verificar(ConfigRemota cfg, String instalada) async {
  final m = await cfg.buscar().timeout(const Duration(seconds: 3));
  final minima = m['versao_minima'] as String;
  if (compararNomes(instalada, minima) < 0) return Atualizacao.obrigar;
  return Atualizacao.nenhuma;
}"""

COD_TELA_ATUALIZA_INI = """import 'package:material_ui/material_ui.dart';

class TelaAtualizar extends StatelessWidget {
  const TelaAtualizar({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Icon(Icons.refresh, size: 64),
            const SizedBox(height: 16),
            const Text('Atualize o app'),
            Row(
              children: [
                IconButton(icon: const Icon(Icons.close), onPressed: () {}),
                FilledButton(
                  onPressed: () {},
                  child: const Text('Atualizar agora na loja de aplicativos'),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}"""

COD_TELA_ATUALIZA_SOL = """import 'package:material_ui/material_ui.dart';

class TelaAtualizar extends StatelessWidget {
  const TelaAtualizar({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(24),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const ExcludeSemantics(child: Icon(Icons.refresh, size: 64)),
              const SizedBox(height: 16),
              const Text(
                'Atualize o app para continuar',
                style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 8),
              const Text(
                'Esta versão deixou de funcionar com o servidor da vila. '
                'A atualização é gratuita e leva menos de um minuto.',
              ),
              const SizedBox(height: 24),
              FilledButton(
                onPressed: () {},
                child: const Text('Atualizar agora'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}"""

# ---------- m12c · da loja ao primeiro usuário ----------

COD_GRADLE_ASSINA = """// android/app/build.gradle.kts
val chave = Properties().apply {
    val arquivo = rootProject.file("key.properties")
    if (arquivo.exists()) load(FileInputStream(arquivo))
}

android {
    namespace = "vila.kora.servicos"
    buildTypes {
        release {
            isMinifyEnabled = true
            signingConfig = signingConfigs.getByName("debug")
        }
    }
    signingConfigs {
        create("release") {
            keyAlias = chave["keyAlias"] as String?
            keyPassword = chave["keyPassword"] as String?
            storeFile = chave["storeFile"]?.let { file(it) }
            storePassword = chave["storePassword"] as String?
        }
    }
}"""

COD_FICHA_INI = """class Imagem {
  final int largura, altura;
  const Imagem(this.largura, this.altura);
}

class Ficha {
  final String nome, curta, completa, politica;
  final Imagem icone, destaque;
  final List<Imagem> capturas;
  const Ficha({required this.nome, required this.curta, required this.completa, required this.politica,
      required this.icone, required this.destaque, required this.capturas});
  Ficha copyWith({String? nome, String? curta, String? completa, String? politica, Imagem? icone, Imagem? destaque, List<Imagem>? capturas}) =>
      Ficha(nome: nome ?? this.nome, curta: curta ?? this.curta, completa: completa ?? this.completa, politica: politica ?? this.politica,
          icone: icone ?? this.icone, destaque: destaque ?? this.destaque, capturas: capturas ?? this.capturas);
}

/// Códigos, nesta ordem: nome, curta, completa, icone, destaque, capturas, captura:<i>, politica.
List<String> problemas(Ficha f) {
  final p = <String>[];
  if (f.nome.length > 30) p.add('nome');
  return p;
}

const boa = Ficha(
  nome: 'Serviços da Vila de Kora',
  curta: 'Padaria, farmácia e posto de saúde da vila num só app.',
  completa: 'Peça pão, envie receitas e acompanhe as vacinas da família.',
  politica: 'https://vila-kora.example/privacidade',
  icone: Imagem(512, 512),
  destaque: Imagem(1024, 500),
  capturas: [Imagem(1080, 1920), Imagem(1080, 1920), Imagem(1080, 1920)],
);"""

COD_FICHA_SOL = COD_FICHA_INI.replace("""List<String> problemas(Ficha f) {
  final p = <String>[];
  if (f.nome.length > 30) p.add('nome');
  return p;
}""", """List<String> problemas(Ficha f) {
  final p = <String>[];
  if (f.nome.trim().isEmpty || f.nome.length > 30) p.add('nome');
  if (f.curta.length > 80) p.add('curta');
  if (f.completa.length > 4000) p.add('completa');
  if (f.icone.largura != 512 || f.icone.altura != 512) p.add('icone');
  if (f.destaque.largura != 1024 || f.destaque.altura != 500) p.add('destaque');
  if (f.capturas.length < 2 || f.capturas.length > 8) p.add('capturas');
  for (var i = 0; i < f.capturas.length; i++) {
    final c = f.capturas[i];
    final menor = c.largura < c.altura ? c.largura : c.altura;
    final maior = c.largura < c.altura ? c.altura : c.largura;
    if (menor < 320 || maior > 3840 || maior > 2 * menor) p.add('captura:$i');
  }
  if (!f.politica.startsWith('https://')) p.add('politica');
  return p;
}""")
assert COD_FICHA_SOL != COD_FICHA_INI

COD_RASTREIO_INI = """class Rastreio {
  final enviados = <String>[];
  bool? _aceitou; // null = a pessoa ainda não respondeu
  int _geracao = 1;

  String get id => 'anon-$_geracao';

  void decidir(bool aceita) {
    _aceitou = aceita;
  }

  /// Envia '<id>:<nome>:<chaves em ordem alfabética, separadas por vírgula>'.
  void evento(String nome, Map<String, Object> dados) {
    enviados.add('$id:$nome:${dados.keys.join(',')}');
  }
}

String rodar(void Function(Rastreio r) passos) {
  final r = Rastreio();
  passos(r);
  return r.enviados.isEmpty ? '(nada)' : r.enviados.join(' | ');
}"""

COD_RASTREIO_SOL = COD_RASTREIO_INI.replace("""  void decidir(bool aceita) {
    _aceitou = aceita;
  }

  /// Envia '<id>:<nome>:<chaves em ordem alfabética, separadas por vírgula>'.
  void evento(String nome, Map<String, Object> dados) {
    enviados.add('$id:$nome:${dados.keys.join(',')}');
  }""", """  static const _pessoais = {'cpf', 'telefone', 'email', 'nome'};

  void decidir(bool aceita) {
    // quem retira o consentimento ganha outro identificador: o histórico não se liga ao que vem depois
    if (_aceitou == true && !aceita) _geracao++;
    _aceitou = aceita;
  }

  /// Envia '<id>:<nome>:<chaves em ordem alfabética, separadas por vírgula>'.
  void evento(String nome, Map<String, Object> dados) {
    if (_aceitou != true) return; // sem resposta ou com recusa, nada sai do aparelho
    final chaves = dados.keys.where((k) => !_pessoais.contains(k)).toList()..sort();
    enviados.add('$id:$nome:${chaves.join(',')}');
  }""")
assert COD_RASTREIO_SOL != COD_RASTREIO_INI

COD_MAIN_ANALYTICS = """Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  await FirebaseAnalytics.instance.setAnalyticsCollectionEnabled(true);
  FlutterError.onError = FirebaseCrashlytics.instance.recordFlutterFatalError;
  PlatformDispatcher.instance.onError = (erro, pilha) {
    FirebaseCrashlytics.instance.recordError(erro, pilha, fatal: true);
    return true;
  };
  final consentimento = await Consentimento.carregar();
  runApp(AppServicos(consentimento: consentimento));
}"""

M.append(missao("m12c", 12, L("Da loja ao primeiro usuário", "From the store to the first user"), "pipo",
  L("O app de serviços está pronto e a vila quer baixar. O Pipo abriu a conta do Google Play no nome dele, gerou o AAB no próprio notebook e guardou a chave de assinatura na área de trabalho, \"para não perder\". A Apple recusou a primeira versão em dois dias: \"não conseguimos entrar no app\". A padaria quer cobrar o pão pelo app, e alguém sugeriu vender também a assinatura do clube de receitas em vídeo. E o painel do Firebase já mostra eventos com o CPF das pessoas.",
    "The services app is ready and the village wants to download it. Pipo opened the Google Play account in his own name, built the AAB on his laptop and kept the signing key on the desktop, \"so as not to lose it\". Apple rejected the first version in two days: \"we couldn't sign in to the app\". The bakery wants to charge for bread in the app, and someone suggested also selling the subscription to the video recipe club. And the Firebase dashboard already shows events with people's CPF numbers."),
  L("Publicar é uma cadeia de confiança. No Android, você assina o AAB com a sua **chave de upload** e o **Play App Signing** reassina com a chave do app, que fica com o Google: se a chave de upload vazar ou sumir, dá para trocá-la; a do app, nunca. A chave e as senhas ficam fora do git (`key.properties` no `.gitignore`), e no CI entram como **segredos** (o keystore em base64), num fluxo que só roda numa **tag** de versão. A conta da loja deve ser da **organização**, não de uma pessoa: o Google Play e a Apple pedem o número **D-U-N-S** para isso, e a Apple cobra US$ 99 por ano, o Google US$ 25 uma vez. A **ficha** tem regras medidas: no Play, nome até 30 caracteres, descrição curta até 80, completa até 4.000, ícone 512 × 512, imagem de destaque 1024 × 500, de 2 a 8 capturas por tipo de aparelho, lados entre 320 e 3.840 px e o maior até o dobro do menor. Quando a revisão recusa, você **responde** no próprio sistema da loja: a diretriz 2.1 da Apple pede uma **conta de demonstração** nas informações para a revisão. **Pagamentos**: conteúdo e recursos digitais usados no app (assinaturas, vídeos, moedas) passam pelo sistema da loja (App Store 3.1.1, Play Billing); bens físicos e serviços prestados fora do app (o pão, a entrega, a consulta) usam outro meio, como Pix ou cartão. Há exceções por país que mudam com processos judiciais, então confira a regra em vigor antes de lançar. Para testar com gente de verdade: o **TestFlight** aceita até 100 testadores internos sem revisão e até 10.000 externos, com revisão beta e um **link público**; no Play, as faixas de teste interno, fechado e aberto. Por fim, o **Firebase na prática**: `flutterfire configure` gera as opções por plataforma, o **Crashlytics** só mostra pilhas legíveis se você enviar os **símbolos** (dSYM no iOS, `--split-debug-info` no Flutter), e o **analytics só liga com consentimento**, sem dado pessoal nos eventos. Depois do lançamento, duas ferramentas da loja ajudam: a **atualização dentro do app** do Google Play (flexível, baixando enquanto a pessoa usa, ou imediata, em tela cheia, para o que é crítico) e a **avaliação dentro do app**, que tem cota e por isso só se pede depois de um momento que deu certo, nunca depois de um erro.",
    "Publishing is a chain of trust. On Android, you sign the AAB with your **upload key** and **Play App Signing** re-signs it with the app key, which Google keeps: if the upload key leaks or goes missing, it can be replaced; the app key, never. The key and passwords stay out of git (`key.properties` in `.gitignore`), and in CI they come in as **secrets** (the keystore in base64), in a workflow that only runs on a version **tag**. The store account should belong to the **organisation**, not a person: Google Play and Apple ask for a **D-U-N-S** number for that, and Apple charges US$ 99 a year, Google US$ 25 once. The **store listing** has measured rules: on Play, name up to 30 characters, short description up to 80, full up to 4,000, icon 512 × 512, feature graphic 1024 × 500, 2 to 8 screenshots per device type, sides between 320 and 3,840 px and the longest at most twice the shortest. When review rejects you, you **reply** in the store's own system: Apple's guideline 2.1 asks for a **demo account** in the review information. **Payments**: digital content and features used in the app (subscriptions, videos, coins) go through the store's system (App Store 3.1.1, Play Billing); physical goods and services delivered outside the app (the bread, the delivery, the appointment) use another method, such as Pix or card. There are country exceptions that change with court cases, so check the rule in force before launching. To test with real people: **TestFlight** takes up to 100 internal testers without review and up to 10,000 external ones, with beta review and a **public link**; on Play, the internal, closed and open testing tracks. Finally, **Firebase in practice**: `flutterfire configure` generates the per-platform options, **Crashlytics** only shows readable stacks if you upload the **symbols** (dSYM on iOS, `--split-debug-info` in Flutter), and **analytics only turns on with consent**, with no personal data in events. After launch, two store tools help: Google Play's **in-app update** (flexible, downloading while the person uses the app, or immediate, full screen, for what's critical) and the **in-app review**, which has a quota and so is only requested after a moment that went well, never after an error."),
  [termo(L("Play App Signing", "Play App Signing"), L("O Google guarda a chave do app e reassina o que você envia com a sua chave de upload.", "Google keeps the app key and re-signs what you upload with your upload key.")),
   termo(L("D-U-N-S", "D-U-N-S"), L("Número que identifica uma empresa; as lojas pedem para abrir conta de organização.", "A number that identifies a company; the stores ask for it to open an organisation account.")),
   termo(L("Símbolos de depuração", "Debug symbols"), L("Arquivos que traduzem endereços de uma falha em nomes de função e linhas.", "Files that turn a crash's addresses into function names and lines."))],
  [ordenar(L("Ponha em ordem o caminho da versão 1.0, do notebook até a faixa de teste interno do Play.", "Put in order the path of version 1.0, from the laptop to Play's internal testing track."),
     [L("Gerar a chave de upload com o keytool e guardá-la num cofre de senhas da organização", "Generate the upload key with keytool and keep it in the organisation's password vault"),
      L("Criar o `key.properties` local e colocá-lo no `.gitignore`", "Create the local `key.properties` and add it to `.gitignore`"),
      L("Cadastrar o keystore em base64 e as senhas como segredos do repositório", "Register the base64 keystore and the passwords as repository secrets"),
      L("Criar a tag `v1.0.0`, que dispara o fluxo de lançamento no CI", "Create the `v1.0.0` tag, which triggers the release workflow in CI"),
      L("O CI monta o AAB assinado com a chave de upload e envia ao Play", "CI builds the AAB signed with the upload key and uploads it to Play"),
      L("O Play App Signing reassina com a chave do app e libera para a faixa interna", "Play App Signing re-signs with the app key and releases it to the internal track")],
     L("Cada passo protege o seguinte: a chave nasce num lugar seguro e compartilhado (não na área de trabalho de alguém), nunca entra no git, chega ao CI só como segredo, e o build assinado só acontece numa tag. No fim, o Google assina com a chave do app; a sua chave de upload, se vazar, pode ser trocada pelo console.", "Each step protects the next: the key is born in a safe, shared place (not someone's desktop), never enters git, reaches CI only as a secret, and the signed build only happens on a tag. At the end, Google signs with the app key; your upload key, if it leaks, can be replaced in the console."),
     [L("O que precisa existir antes de o CI conseguir assinar?", "What must exist before CI can sign?"), L("A última assinatura não é sua.", "The last signature isn't yours.")]),
   linha(L("O AAB subiu ao Play e foi recusado: \"assinado em modo de depuração\". O `key.properties` existe no CI. Qual linha causa a recusa?", "The AAB was uploaded to Play and rejected: \"signed in debug mode\". `key.properties` exists in CI. Which line causes the rejection?"),
     COD_GRADLE_ASSINA, 12,
     L("O bloco `release` aponta para a configuração **debug** (linha 12). A configuração `release` está montada logo abaixo e lê o `key.properties` certinho, mas ninguém a usa. O certo é `signingConfigs.getByName(\"release\")`, com o bloco `signingConfigs` declarado antes de `buildTypes`.", "The `release` block points to the **debug** config (line 12). The `release` config is built just below and reads `key.properties` correctly, but nobody uses it. It should be `signingConfigs.getByName(\"release\")`, with the `signingConfigs` block declared before `buildTypes`."),
     [L("Qual configuração de assinatura o build de lançamento usa?", "Which signing config does the release build use?"), L("Existe uma configuração montada que nunca é usada.", "There's a config that's built but never used.")],
     porques={4: L("Ler o arquivo só se ele existir está certo: no notebook de quem não tem a chave, o build de depuração continua funcionando.", "Reading the file only if it exists is right: on the laptop of someone without the key, the debug build keeps working."),
              11: L("Encolher o código no lançamento é uma boa prática e não tem a ver com assinatura.", "Shrinking code in release is good practice and has nothing to do with signing."),
              19: L("Ler o caminho do keystore do arquivo está certo.", "Reading the keystore path from the file is right.")}),
   dart(L("Escreva `problemas`, que confere a ficha do Play antes do envio e devolve os códigos, nesta ordem: `nome` (vazio ou mais de 30 caracteres), `curta` (mais de 80), `completa` (mais de 4.000), `icone` (diferente de 512 × 512), `destaque` (diferente de 1024 × 500), `capturas` (menos de 2 ou mais de 8), `captura:<i>` para cada captura com lado menor que 320, maior que 3.840 ou com o lado maior passando do dobro do menor, e `politica` (endereço que não começa com `https://`).",
          "Write `problemas`, which checks the Play listing before submitting and returns the codes, in this order: `nome` (empty or more than 30 characters), `curta` (more than 80), `completa` (more than 4,000), `icone` (not 512 × 512), `destaque` (not 1024 × 500), `capturas` (fewer than 2 or more than 8), `captura:<i>` for each screenshot with a side under 320, over 3,840 or with the longest side more than twice the shortest, and `politica` (an address not starting with `https://`)."),
     COD_FICHA_INI,
     [teste(L("A ficha boa passa", "The good listing passes"), "problemas(boa).join(',')", ""),
      teste(L("Nome longo demais", "Name too long"), "problemas(boa.copyWith(nome: 'Serviços da Vila de Kora: pão e saúde')).join(',')", "nome"),
      teste(L("Nome vazio", "Empty name"), "problemas(boa.copyWith(nome: '  ')).join(',')", "nome"),
      teste(L("Descrições", "Descriptions"), "problemas(boa.copyWith(curta: 'a' * 81, completa: 'b' * 4001)).join(',')", "curta,completa"),
      teste(L("Ícone e destaque", "Icon and feature graphic"), "problemas(boa.copyWith(icone: const Imagem(1024, 1024), destaque: const Imagem(1024, 512))).join(',')", "icone,destaque"),
      teste(L("Uma captura só", "Only one screenshot"), "problemas(boa.copyWith(capturas: const [Imagem(1080, 1920)])).join(',')", "capturas"),
      teste(L("Capturas fora da medida", "Screenshots out of bounds"), "problemas(boa.copyWith(capturas: const [Imagem(1080, 1920), Imagem(300, 500), Imagem(1080, 2400), Imagem(4000, 3000)])).join(',')", "captura:1,captura:2,captura:3"),
      teste(L("Política sem https", "Policy without https"), "problemas(boa.copyWith(politica: 'vila-kora.example/privacidade')).join(',')", "politica")],
     COD_FICHA_SOL,
     L("A loja recusa a ficha **inteira** por uma imagem fora da medida, e descobrir isso no console, uma regra por vez, custa dias. Conferir antes, com as regras escritas em código, transforma a ficha num artefato que passa pelo CI como qualquer outro. Repare na captura de 1080 × 2400: está dentro dos limites de tamanho, mas o lado maior passa do dobro do menor. E a política de privacidade precisa ser uma página pública em https, a mesma que a LGPD pede.",
       "The store rejects the **whole** listing over one image out of bounds, and finding that out in the console, one rule at a time, takes days. Checking beforehand, with the rules written in code, turns the listing into an artefact that goes through CI like any other. Note the 1080 × 2400 screenshot: it's within the size limits, but the longest side is more than twice the shortest. And the privacy policy must be a public https page, the same one LGPD asks for."),
     [L("Cada regra vira um `if` independente, na ordem pedida; as capturas pedem uma checagem do grupo e outra de cada uma.", "Each rule becomes an independent `if`, in the order given; screenshots need a check for the group and another for each one."),
      L("Numa captura deitada o lado maior é a largura: compare o menor e o maior lado, não largura e altura.", "In a landscape screenshot the longest side is the width: compare the shortest and longest sides, not width and height.")]),
   escolha(L("A Apple recusou a versão 1.0 pela diretriz 2.1: \"não conseguimos entrar no app\". O app pede o CPF e um código enviado por SMS para o telefone cadastrado no posto. O que você faz?", "Apple rejected version 1.0 under guideline 2.1: \"we couldn't sign in to the app\". The app asks for a CPF and a code sent by SMS to the phone registered at the health post. What do you do?"),
     [(L("Criar uma conta de demonstração com código fixo, informá-la à revisão e responder pela loja", "Create a demo account with a fixed code, give it to review and reply through the store"), True, L("Isso: a revisão precisa entrar sem um CPF brasileiro, e a resposta vai pelo canal da própria loja.", "Right: review must get in without a Brazilian CPF, and the reply goes through the store's own channel.")),
      (L("Enviar a mesma versão de novo, com uma nota dizendo que o app só serve para quem mora na vila de Kora", "Resubmit the same version, with a note saying the app only serves people who live in the village of Kora"), False, L("A revisão continua sem conseguir entrar, e a recusa se repete.", "Review still can't get in, and the rejection repeats.")),
      (L("Tirar o login da versão de revisão e ligá-lo de novo pela configuração remota depois da aprovação", "Remove sign-in from the review build and turn it back on through remote config after approval"), False, L("Esconder o comportamento real da revisão viola as diretrizes e pode tirar a conta da loja.", "Hiding real behaviour from review breaks the guidelines and can get the account removed from the store."))],
     L("Recusa é conversa, não sentença. A diretriz **2.1** pede que a revisão consiga usar tudo, então app com login precisa de uma **conta de demonstração** (com um código previsível, se houver SMS) nas informações para a revisão. Responda na central de resolução do App Store Connect explicando o que mudou; se discordar, existe o recurso ao comitê de revisão.", "A rejection is a conversation, not a sentence. Guideline **2.1** asks that review can use everything, so an app with sign-in needs a **demo account** (with a predictable code, if there's SMS) in the review information. Reply in App Store Connect's resolution centre explaining what changed; if you disagree, there's an appeal to the review board."),
     [L("O revisor tem CPF e telefone cadastrado no posto?", "Does the reviewer have a CPF and a phone registered at the post?"), L("O que a revisão precisa receber para usar o app como a vila usa?", "What does review need to use the app the way the village does?")]),
   classificar(L("Como cobrar cada coisa no app de serviços, publicado nas duas lojas, pela regra geral (App Store 3.1.1 e Play Billing)?", "How do you charge for each thing in the services app, published on both stores, under the general rule (App Store 3.1.1 and Play Billing)?"),
     [("loja", L("Sistema de compras da loja", "The store's billing system")), ("fora", L("Outro meio (Pix, cartão)", "Another method (Pix, card)"))],
     [(L("Os pães da padaria, retirados no balcão", "The bakery's bread, picked up at the counter"), "fora"),
      (L("A assinatura mensal do clube de receitas em vídeo", "The monthly subscription to the video recipe club"), "loja"),
      (L("A taxa de entrega da farmácia até a casa da pessoa", "The pharmacy's delivery fee to the person's home"), "fora"),
      (L("Um pacote de figurinhas para o perfil, usado só dentro do app", "A sticker pack for the profile, used only inside the app"), "loja"),
      (L("A consulta paga com a nutricionista, feita no posto", "The paid appointment with the nutritionist, held at the post"), "fora"),
      (L("Desbloquear o modo sem anúncios do app", "Unlocking the app's ad-free mode"), "loja")],
     L("A pergunta é **onde aquilo é consumido**. O que se usa **dentro do app** (vídeos, assinatura de conteúdo, figurinhas, remover anúncios) é digital e passa pelo sistema da loja, que fica com uma comissão. O que existe **fora do app** (pão, entrega, consulta) é bem físico ou serviço, e a loja proíbe usar o sistema dela para isso: aí entram Pix e cartão. Existem exceções por país (links externos permitidos em alguns mercados, programas de leitura e de comissão menor), e elas mudam com decisões judiciais, então confirme a regra vigente antes do lançamento.", "The question is **where it's consumed**. What's used **inside the app** (videos, content subscriptions, stickers, removing ads) is digital and goes through the store's system, which takes a commission. What exists **outside the app** (bread, delivery, appointment) is a physical good or service, and the store forbids using its system for that: that's where Pix and cards come in. There are country exceptions (external links allowed in some markets, reader and reduced-commission programmes), and they change with court rulings, so confirm the rule in force before launch."),
     [L("A coisa comprada é usada dentro do app ou no mundo?", "Is the purchase used inside the app or in the world?"), L("Ninguém come um pão pelo celular.", "Nobody eats bread through a phone.")]),
   dart(L("Escreva a classe `Rastreio`, que fica entre o app e o analytics. Regras: antes de a pessoa decidir, **nada** é enviado (nem guardado para depois); recusou, nada é enviado; aceitou, cada evento sai como `<id>:<nome>:<chaves em ordem alfabética>`, **sem** as chaves pessoais `cpf`, `telefone`, `email` e `nome`; quem aceitou e depois **retira** o consentimento para de enviar e, se aceitar de novo, volta com outro identificador (`anon-2`, `anon-3`...).",
          "Write the `Rastreio` class, which sits between the app and analytics. Rules: before the person decides, **nothing** is sent (nor kept for later); declined, nothing is sent; accepted, each event goes out as `<id>:<name>:<keys in alphabetical order>`, **without** the personal keys `cpf`, `telefone`, `email` and `nome`; someone who accepted and then **withdraws** consent stops sending and, if they accept again, comes back with another identifier (`anon-2`, `anon-3`...)."),
     COD_RASTREIO_INI,
     [teste(L("Antes de decidir: nada", "Before deciding: nothing"), "rodar((r) => r.evento('abriu', {}))", "(nada)"),
      teste(L("E nada fica guardado para depois", "And nothing is kept for later"), "rodar((r) { r.evento('abriu', {}); r.decidir(true); r.evento('pedido', {'loja': 'padaria'}); })", "anon-1:pedido:loja"),
      teste(L("Recusou: nada", "Declined: nothing"), "rodar((r) { r.decidir(false); r.evento('pedido', {'loja': 'padaria'}); })", "(nada)"),
      teste(L("Tira os dados pessoais e ordena as chaves", "Removes personal data and sorts the keys"), "rodar((r) { r.decidir(true); r.evento('receita', {'telefone': '9', 'loja': 'farmacia', 'cpf': '1', 'fotos': 2}); })", "anon-1:receita:fotos,loja"),
      teste(L("Retirou o consentimento: para", "Withdrew consent: stops"), "rodar((r) { r.decidir(true); r.evento('a', {}); r.decidir(false); r.evento('b', {}); })", "anon-1:a:"),
      teste(L("Aceitou de novo: outro identificador", "Accepted again: another identifier"), "rodar((r) { r.decidir(true); r.evento('a', {}); r.decidir(false); r.decidir(true); r.evento('b', {'email': 'x'}); })", "anon-1:a: | anon-2:b:")],
     COD_RASTREIO_SOL,
     L("Consentimento é um **estado** com três valores, não um bool: \"ainda não respondeu\" é recusa até que a pessoa diga sim, e evento de antes não fica numa fila esperando. Dado pessoal não entra no analytics nem com aceite, porque o painel não é lugar de CPF. E retirar o consentimento precisa ser tão fácil quanto dar, com efeito real: parar de enviar e quebrar o vínculo com o histórico. No Firebase, isso se traduz em deixar a coleta **desligada por padrão** no manifesto e no Info.plist e só ligar quando a pessoa aceitar.",
       "Consent is a **state** with three values, not a bool: \"hasn't answered yet\" is a refusal until the person says yes, and events from before don't wait in a queue. Personal data doesn't go into analytics even with consent, because the dashboard is no place for a CPF. And withdrawing consent must be as easy as giving it, with a real effect: stop sending and break the link with the history. In Firebase, that means leaving collection **off by default** in the manifest and Info.plist and only turning it on when the person accepts."),
     [L("O primeiro teste quebra porque o evento sai antes de qualquer decisão: o que o estado `null` deveria significar?", "The first test breaks because the event goes out before any decision: what should the `null` state mean?"),
      L("O identificador só muda numa transição específica: de quem tinha aceitado para quem recusou.", "The identifier only changes on one specific transition: from accepted to declined.")]),
   escolha(L("A versão 1.6 traz um ajuste opcional na vitrine da padaria. A 1.7, daqui a um mês, troca o login porque a API velha vai desligar. Como usar a atualização dentro do app do Google Play (pacote in_app_update) em cada uma?", "Version 1.6 brings an optional tweak to the bakery showcase. Version 1.7, a month from now, changes sign-in because the old API is switching off. How do you use Google Play's in-app update (in_app_update package) for each?"),
     [(L("Imediata nas duas, para a vila inteira ficar na versão mais nova do app", "Immediate for both, so the whole village stays on the app's newest version"), False, L("Barrar a pessoa em tela cheia por um ajuste de vitrine irrita e não protege nada; a imediata fica para o que quebra sem ela.", "Blocking people full screen over a showcase tweak annoys them and protects nothing; immediate is for what breaks without it.")),
      (L("Flexível na 1.6, baixando enquanto ela usa; imediata na 1.7, em tela cheia até instalar", "Flexible for 1.6, downloading as they use it; immediate for 1.7, full screen until installed"), True, L("Isso: o opcional não interrompe ninguém, e o que é crítico não deixa seguir com a versão que vai parar.", "Right: the optional one interrupts nobody, and the critical one won't let anyone carry on with the version that will stop working.")),
      (L("Flexível nas duas, porque a imediata existe só no iPhone e não no Google Play", "Flexible for both, because immediate only exists on iPhone and not on Google Play"), False, L("É o contrário: os dois fluxos são do Google Play, e o iPhone não tem nenhum deles; lá vale o link para a loja.", "It's the other way round: both flows are Google Play's, and iPhone has neither; there, a link to the store does the job."))],
     L("A **atualização dentro do app** é do Google Play e tem dois fluxos. O **flexível** baixa em segundo plano enquanto a pessoa usa o app, e você chama `completeFlexibleUpdate()` na hora boa para instalar e reiniciar. O **imediato** ocupa a tela inteira até a pessoa atualizar, e o próprio Google Play instala e reinicia: é para o que é **crítico**. No iPhone não existe nada igual, então a versão mínima da configuração remota (mundo 12, próxima missão) com um link para a App Store cobre os dois sistemas.",
       "**In-app updates** belong to Google Play and have two flows. **Flexible** downloads in the background while the person uses the app, and you call `completeFlexibleUpdate()` at a good moment to install and restart. **Immediate** takes the whole screen until the person updates, and Google Play itself installs and restarts: it's for what's **critical**. iPhone has nothing similar, so the remote config minimum version (world 12, next mission) with a link to the App Store covers both systems."),
     [L("Qual das duas versões quebra se a pessoa não atualizar?", "Which of the two versions breaks if the person doesn't update?"), L("Quem é dono desses dois fluxos: o Google Play ou a Apple?", "Who owns these two flows: Google Play or Apple?")]),
   dart(L("A padaria quer mais avaliações na loja, e o Pipo pôs `requestReview()` na abertura do app. Escreva `deveAvaliar`, que diz se é uma boa hora. Só depois de um **pedido retirado** (`pedido_retirado`); só para quem já tem **pelo menos 3** pedidos concluídos; **nunca** numa sessão que teve erro; e no máximo **uma vez a cada 120 dias** (exatamente 120 já pode).",
          "The bakery wants more store ratings, and Pipo put `requestReview()` on app launch. Write `deveAvaliar`, which says whether it's a good moment. Only after an **order picked up** (`pedido_retirado`); only for people with **at least 3** completed orders; **never** in a session that had an error; and at most **once every 120 days** (exactly 120 is already fine)."),
     COD_AVALIAR_INI,
     [teste(L("Retirou o 5º pedido, nunca pediu antes", "Picked up their 5th order, never asked before"), "deveAvaliar(sessao())", "true"),
      teste(L("Só abriu o app", "Just opened the app"), "deveAvaliar(sessao(momento: 'abriu'))", "false"),
      teste(L("Segundo pedido apenas", "Only the second order"), "deveAvaliar(sessao(pedidosOk: 2))", "false"),
      teste(L("O pagamento falhou antes, na mesma sessão", "Payment failed earlier, in the same session"), "deveAvaliar(sessao(teveErro: true))", "false"),
      teste(L("Pediu há 30 dias", "Asked 30 days ago"), "deveAvaliar(sessao(diasDesdePedido: 30))", "false"),
      teste(L("Pediu há exatamente 120 dias", "Asked exactly 120 days ago"), "deveAvaliar(sessao(diasDesdePedido: 120))", "true"),
      teste(L("Terceiro pedido, pediu há 200 dias", "Third order, asked 200 days ago"), "deveAvaliar(sessao(pedidosOk: 3, diasDesdePedido: 200))", "true")],
     COD_AVALIAR_SOL,
     L("A caixa de avaliação tem **cota** que o app não controla: o Google Play limita quantas vezes a pessoa a vê (o valor muda sem aviso) e a Apple mostra no máximo 3 vezes em 365 dias. Então cada chamada é valiosa, e `requestReview()` pode simplesmente não mostrar nada. Por isso: peça logo depois de algo **dar certo**, para quem já conhece o app, nunca depois de um erro, e sem perguntar antes \"gostou do app?\". E nada de botão \"Avalie\" que chama essa API: com a cota gasta, o toque não faz nada; para botão, use `openStoreListing()`, que abre a página da loja.",
       "The rating dialog has a **quota** the app doesn't control: Google Play limits how often the person sees it (the value changes without notice) and Apple shows it at most 3 times in 365 days. So every call is precious, and `requestReview()` may simply show nothing. That's why you ask right after something **went well**, to people who already know the app, never after an error, and without asking \"do you like the app?\" first. And no \"Rate us\" button calling this API: with the quota spent, the tap does nothing; for a button, use `openStoreListing()`, which opens the store page."),
     [L("Cada condição que barra vira uma saída antecipada com false; o que sobrar no fim é a boa hora.", "Each condition that blocks becomes an early return of false; whatever is left at the end is the good moment."),
      L("Quem ainda não pediu nenhuma vez não tem data para comparar; no limite de dias, o próprio dia 120 já conta.", "Someone who never asked has no date to compare; at the day limit, day 120 itself already counts.")],
     preludio=PRE_AVALIAR),
   escolha(L("A Dona Lurdes quer testar a versão de iPhone antes de todo mundo, junto com mais 30 pessoas da associação de moradores. Ninguém dali faz parte da equipe no App Store Connect. Qual é o caminho?", "Dona Lurdes wants to try the iPhone version before everyone else, along with 30 more people from the residents' association. None of them are on the team in App Store Connect. What's the route?"),
     [(L("Adicionar cada pessoa como testadora interna no App Store Connect, sem passar pela revisão beta", "Add each person as an internal tester in App Store Connect, without going through beta review"), False, L("Testador interno precisa ser membro da equipe na conta, com papel e acesso ao App Store Connect.", "An internal tester must be a team member on the account, with a role and access to App Store Connect.")),
      (L("Criar um grupo externo no TestFlight, passar pela revisão beta e mandar o link público", "Create an external TestFlight group, go through beta review and send the public link"), True, L("Isso: grupo externo aceita até 10.000 pessoas, e o link público dispensa pedir o e-mail de cada uma.", "Right: an external group takes up to 10,000 people, and the public link avoids asking for each one's email.")),
      (L("Mandar o arquivo .ipa por WhatsApp para cada pessoa instalar direto no próprio iPhone", "Send the .ipa file over WhatsApp for each person to install directly on their iPhone"), False, L("Um .ipa de distribuição só instala em aparelhos registrados no perfil; não é caminho para 31 pessoas.", "A distribution .ipa only installs on devices registered in the profile; it's no route for 31 people."))],
     L("O **TestFlight** tem dois públicos: **internos** (até 100, membros da equipe, sem revisão) e **externos** (até 10.000, qualquer pessoa, com uma revisão beta na primeira versão de cada número). Para a associação de moradores, o grupo externo com **link público** é o caminho, e o retorno delas chega com capturas direto no App Store Connect. No Android, o mesmo papel é das faixas de teste fechado e aberto do Play.", "**TestFlight** has two audiences: **internal** (up to 100, team members, no review) and **external** (up to 10,000, anyone, with a beta review on the first build of each version). For the residents' association, the external group with a **public link** is the way, and their feedback arrives with screenshots straight in App Store Connect. On Android, the same role belongs to Play's closed and open testing tracks."),
     [L("Quem conta como testador interno?", "Who counts as an internal tester?"), L("Qual opção funciona para gente de fora da equipe sem pedir o e-mail de cada um?", "Which option works for people outside the team without asking for each one's email?")])],
  escolha(L("Uma escola de música da vila quer usar o mesmo modelo de app: vender **aulas presenciais** na sala da escola e **videoaulas gravadas** para assistir no app. Como cobrar cada uma, pela regra geral das duas lojas?", "A music school in the village wants to use the same app model: sell **in-person lessons** in the school's room and **recorded video lessons** to watch in the app. How do you charge for each, under both stores' general rule?"),
     [(L("As duas pelo sistema da loja, porque a compra acontece dentro do app", "Both through the store's system, because the purchase happens inside the app"), False, L("A aula presencial é um serviço prestado fora do app; a loja não aceita cobrá-la pelo sistema dela.", "The in-person lesson is a service delivered outside the app; the store won't let you charge for it through its system.")),
      (L("As duas por Pix, para a escola não pagar comissão a nenhuma das lojas", "Both by Pix, so the school pays no commission to either store"), False, L("A videoaula é conteúdo digital consumido no app; cobrar fora pode tirar o app da loja, salvo exceção do país.", "The video lesson is digital content consumed in the app; charging outside can get the app pulled, barring a country exception.")),
      (L("Aula presencial por Pix ou cartão; videoaulas pelo sistema de compras da loja", "In-person lessons by Pix or card; video lessons through the store's billing system"), True, L("Isso: serviço no mundo vai por fora, conteúdo no app vai pela loja.", "Right: a service in the world goes outside, content in the app goes through the store."))],
     L("O mesmo critério da padaria, num caso novo: **onde a coisa é consumida**. A sala de aula é o mundo; a videoaula é o app. Antes de lançar, confira as exceções do país (links externos, programas de comissão menor), porque elas mudam.", "The same criterion as the bakery, in a new case: **where the thing is consumed**. The classroom is the world; the video lesson is the app. Before launch, check the country's exceptions (external links, reduced-commission programmes), because they change."),
     [L("Separe as duas compras: onde cada uma é usada?", "Split the two purchases: where is each one used?"), L("É o mesmo critério do pão e do clube de receitas.", "It's the same criterion as the bread and the recipe club.")]),
  L("A loja é uma **cadeia de confiança**: chave de upload em cofre, **Play App Signing**, segredos no CI e build só na tag; conta da **organização** com D-U-N-S; ficha conferida antes de enviar; recusa respondida com **conta de demonstração**; digital pela loja, físico por fora; **TestFlight** externo com link; Crashlytics com **símbolos** e analytics **só com consentimento**.", "The store is a **chain of trust**: upload key in a vault, **Play App Signing**, secrets in CI and builds only on tags; an **organisation** account with D-U-N-S; the listing checked before submitting; a rejection answered with a **demo account**; digital through the store, physical outside; external **TestFlight** with a link; Crashlytics with **symbols** and analytics **only with consent**."),
  [escolha(L("O Pipo vai fazer intercâmbio por um ano e a conta do Google Play do app está no nome e no cartão dele. A vila quer continuar publicando. O que resolve de verdade?", "Pipo is going on exchange for a year, and the app's Google Play account is in his name and on his card. The village wants to keep publishing. What really solves it?"),
     [(L("Ele passa a senha e o código de dois fatores para a Dona Lurdes, que publica em nome dele", "He hands the password and two-factor code to Dona Lurdes, who publishes in his name"), False, L("Compartilhar a conta pessoal fere os termos da loja e deixa a vila refém do telefone dele.", "Sharing the personal account breaks the store's terms and leaves the village hostage to his phone.")),
      (L("A associação abre uma conta de organização com D-U-N-S e o app passa para ela", "The association opens an organisation account with a D-U-N-S and the app moves there"), True, L("Isso: o app passa a ser da organização, com várias pessoas e papéis, e a chave fica com o Play App Signing.", "Right: the app now belongs to the organisation, with several people and roles, and the key stays with Play App Signing.")),
      (L("Publicar o app de novo numa conta nova com outro nome de pacote e pedir para todos reinstalarem", "Republish the app on a new account with another package name and ask everyone to reinstall"), False, L("Perde avaliações, instalações e o histórico; e muita gente nunca reinstala.", "It loses ratings, installs and history; and many people never reinstall."))],
     L("Conta de loja é **ativo da organização**. Com uma conta de organização (que pede o D-U-N-S) e o app transferido, a vila adiciona pessoas com papéis, e a chave do app continua segura com o Play App Signing. Na Apple, vale o mesmo: conta de organização e transferência do app.", "A store account is an **organisation asset**. With an organisation account (which needs the D-U-N-S) and the app transferred, the village adds people with roles, and the app key stays safe with Play App Signing. On Apple, the same applies: an organisation account and an app transfer."),
     [L("De quem o app deveria ser?", "Who should the app belong to?"), L("O que as lojas pedem para provar que uma organização existe?", "What do the stores ask for to prove an organisation exists?")]),
   linha(L("O painel do Firebase recebe eventos de quem nunca respondeu à pergunta de privacidade. Qual linha do `main` causa isso?", "The Firebase dashboard receives events from people who never answered the privacy question. Which line of `main` causes it?"),
     COD_MAIN_ANALYTICS, 4,
     L("A linha 4 liga a coleta **para todo mundo**, antes até de carregar o consentimento (linha 10). O certo é deixar a coleta desligada por padrão (no manifesto e no Info.plist) e chamar `setAnalyticsCollectionEnabled` só com o valor que a pessoa escolheu.", "Line 4 turns collection on **for everyone**, before consent is even loaded (line 10). The right way is to leave collection off by default (in the manifest and Info.plist) and call `setAnalyticsCollectionEnabled` only with the value the person chose."),
     [L("Em que momento a coleta é ligada, e para quem?", "When is collection turned on, and for whom?"), L("Compare a ordem: o consentimento é carregado antes ou depois?", "Compare the order: is consent loaded before or after?")],
     porques={5: L("Registrar falhas no Crashlytics é outra coisa, e serve para consertar o app; mesmo assim, informe na política.", "Recording crashes in Crashlytics is another matter, and helps fix the app; still, mention it in the policy."),
              10: L("Carregar o consentimento está certo; o problema é a coleta já ter sido ligada antes.", "Loading consent is right; the problem is that collection was already turned on before.")})],
  resumo=L("A conta da loja está no nome do Pipo, a chave na área de trabalho, a Apple não conseguiu entrar, e o analytics recebe CPF.", "The store account is in Pipo's name, the key is on the desktop, Apple couldn't sign in, and analytics receives CPFs.")))

M.append(missao("m12d", 12, L("O lançamento que precisou de freio", "The release that needed brakes"), "lurdes",
  L("A versão 1.5.0 do app de serviços está em 20% da vila. A Dona Lurdes, que entrou no teste fechado, avisa primeiro: \"Toquei em Lembrar consulta, apareceu uma caixa, voltei para a tela anterior e o app fechou.\" No painel, as falhas triplicaram, mas os relatórios chegam ilegíveis. O app ficou 15 MB maior, ninguém sabe por quê. E o servidor da vila vai desligar a API antiga na semana que vem: quem estiver na 1.3 vai ver só telas de erro. A Koala chama todo mundo: \"Hoje a gente junta tudo o que aprendeu.\"",
    "Version 1.5.0 of the services app is at 20% of the village. Dona Lurdes, who joined the closed test, reports first: \"I tapped Remind me of my appointment, a box popped up, I went back to the previous screen and the app closed.\" On the dashboard, crashes have tripled, but the reports arrive unreadable. The app grew 15 MB, nobody knows why. And the village server will switch off the old API next week: anyone on 1.3 will see nothing but error screens. Koala calls everyone in: \"Today we bring together everything we've learnt.\""),
  L("Um lançamento real cruza os mundos. **Interromper** o lançamento escalonado segura o estrago (quem já atualizou fica com a versão), e a correção sai como **versão nova**. Para ler a falha, a pilha precisa dos **símbolos** daquela versão. O defeito costuma morar numa costura: um `await` que espera a caixa de **permissão** enquanto a pessoa sai da tela (**ciclo de vida**: conferir `mounted`), algo que um **teste** com dublê que demora pegaria. Para não deixar ninguém preso numa versão que vai quebrar, a **atualização forçada** lê a versão mínima de uma **configuração remota** (como o Firebase Remote Config), com **timeout** e um padrão seguro quando não há rede. A mesma configuração serve de **chave de desligar** um recurso sem esperar a loja. E o tamanho do app se investiga com `--analyze-size`.",
    "A real release crosses the worlds. **Halting** the staged rollout contains the damage (whoever already updated keeps that version), and the fix ships as a **new version**. To read the crash, the stack needs that version's **symbols**. The defect usually lives at a seam: an `await` waiting for the **permission** dialog while the person leaves the screen (**lifecycle**: check `mounted`), something a **test** with a slow double would catch. So nobody is stuck on a version that's about to break, a **forced update** reads the minimum version from a **remote config** (such as Firebase Remote Config), with a **timeout** and a safe default when there's no network. The same config works as a **kill switch** for a feature without waiting for the store. And app size is investigated with `--analyze-size`."),
  [termo(L("Atualização forçada", "Forced update"), L("Tela que barra o uso abaixo de uma versão mínima, definida fora do app.", "A screen that blocks use below a minimum version, set outside the app.")),
   termo(L("Configuração remota", "Remote config"), L("Valores que o app busca no servidor ao abrir, para mudar comportamento sem publicar versão.", "Values the app fetches from the server on launch, to change behaviour without publishing a version.")),
   termo(L("Chave de desligar", "Kill switch"), L("Valor remoto que desliga um recurso com defeito até a correção chegar.", "A remote value that turns off a faulty feature until the fix arrives."))],
  [escolha(L("Com 20% da vila na versão nova, o painel mostra isto. O que você faz?", "With 20% of the village on the new version, the dashboard shows this. What do you do?"),
     [(L("Interromper o lançamento escalonado, corrigir e enviar uma versão com build maior", "Halt the staged rollout, fix it and upload a version with a higher build"), True, L("Isso: para o estrago nos 20% e a correção segue o caminho normal.", "Right: it stops the damage at 20% and the fix follows the normal path.")),
      (L("Voltar à versão anterior, enviando de novo à loja o mesmo pacote antigo que funcionava", "Roll back to the previous version, re-uploading the same old package that used to work to the store"), False, L("A loja não aceita build repetido; \"voltar\" é publicar uma versão nova com o código antigo.", "The store won't accept a repeated build; \"rolling back\" means publishing a new version with the old code.")),
      (L("Seguir para 100%, já que 98,6% dos usuários diários da versão nova não viram falha nenhuma", "Carry on to 100%, since 98.6% of the new version's daily users saw no crash at all"), False, L("1,4% dos usuários por dia é o triplo da versão anterior e passa do limite de mau comportamento do Google Play (1,09%).", "1.4% of users per day is triple the previous version and above Google Play's bad behaviour threshold (1.09%)."))],
     L("O escalonamento existe para isso: **interromper** quando os números pioram (o Google Play deixa interromper e, depois, retomar). Quem já atualizou continua na versão nova. Não há \"desfazer\" na loja: a correção é **outra versão**, com **build maior**.", "Staged rollout exists for exactly this: **halt** when the numbers get worse (Google Play lets you halt and, later, resume). People who already updated stay on the new version. There's no \"undo\" in the store: the fix is **another version**, with a **higher build**."),
     [L("Compare com a versão anterior, não com zero.", "Compare with the previous version, not with zero."), L("Dá para reenviar um build antigo?", "Can you re-upload an old build?")],
     contexto=tabela([L("Versão", "Version"), L("Falhas percebidas (% dos usuários por dia)", "User-perceived crashes (% of daily users)"), L("ANR percebido (% dos usuários por dia)", "User-perceived ANR (% of daily users)")],
       [["1.4.0 (37)", "0,45%", "0,21%"], [L("1.5.0 (38), 20% da vila", "1.5.0 (38), 20% of the village"), "1,40%", "0,24%"]],
       L("Painel do Google Play, últimos 2 dias", "Google Play dashboard, last 2 days"))),
   linha(L("Uma semana depois do lançamento, os relatórios de falha chegam só com endereços de memória, ilegíveis. Qual linha causou isso?", "A week after release, crash reports arrive with only memory addresses, unreadable. Which line caused this?"),
     COD_SCRIPT, 3,
     L("`--split-debug-info` separa os **símbolos** que traduzem a pilha ofuscada de volta para nomes de função. A linha 3 **apaga** esses arquivos antes de a linha 4 enviá-los ao Crashlytics, que então não tem como traduzir nada. Envie primeiro e guarde a pasta de cada versão (ela também serve ao `flutter symbolize`).", "`--split-debug-info` separates the **symbols** that translate the obfuscated stack back into function names. Line 3 **deletes** those files before line 4 uploads them to Crashlytics, which then has nothing to translate with. Upload first and keep each version's folder (it also serves `flutter symbolize`)."),
     [L("Ofuscar embaralha os nomes. O que desembaralha?", "Obfuscating scrambles names. What unscrambles them?"), L("Procure uma linha que joga algo fora.", "Look for a line that throws something away.")],
     porques={2: L("Ofuscar está certo; o problema é o que acontece com os símbolos depois.", "Obfuscating is fine; the problem is what happens to the symbols afterwards."),
              4: L("Enviar os símbolos ao Crashlytics está certo, mas chega tarde: a pasta já não existe.", "Uploading the symbols to Crashlytics is right, but it comes too late: the folder is already gone."),
              5: L("Enviar para o teste interno primeiro é o caminho certo.", "Uploading to internal testing first is the right path.")}),
   escolha(L("Com os símbolos no lugar, a pilha diz: `setState() called after dispose()` em `_LembreteState`, logo depois de `Permission.notification.request()`. Só acontece no Android 13 ou mais novo. Qual explicação junta tudo?", "With the symbols in place, the stack says: `setState() called after dispose()` in `_LembreteState`, right after `Permission.notification.request()`. It only happens on Android 13 or newer. Which explanation ties it all together?"),
     [(L("O Android 13 encerra o app que pede notificação fora da tela inicial, e mover o pedido para a abertura resolve", "Android 13 kills an app that asks for notifications outside the home screen, and moving the request to launch fixes it"), False, L("Nenhum Android encerra o app por isso; e pedir na abertura é justamente o que não se faz.", "No Android kills the app for that; and asking on launch is exactly what you shouldn't do.")),
      (L("Só no Android 13+ há essa caixa; enquanto ela espera, a pessoa sai de tela e o setState roda num State descartado", "Only Android 13+ has this dialog; while it waits, the person leaves the screen and setState runs on a disposed State"), True, L("Isso: permissão nova (mundo 10) + ciclo de vida (mundo 5). Conferir `mounted` depois do await e testar com um dublê de permissão que demora.", "Right: a new permission (world 10) + lifecycle (world 5). Check `mounted` after the await and test with a slow permission double.")),
      (L("A ofuscação embaralhou o nome do State, e o erro some quando os símbolos são enviados de novo ao Crashlytics", "Obfuscation scrambled the State's name, and the error goes away once the symbols are uploaded to Crashlytics again"), False, L("Símbolos só traduzem a pilha; o defeito continua lá.", "Symbols only translate the stack; the defect is still there."))],
     L("O defeito mora na **costura**: a caixa de **POST_NOTIFICATIONS** só aparece no Android 13+, o `await` dura o tempo que a pessoa levar, e se ela voltar de tela o `State` já foi descartado. A correção: `if (!mounted) return;` depois do await. A prevenção: um **teste de widget** com um dublê de permissões que demora, e a pessoa saindo da tela no meio.", "The defect lives at the **seam**: the **POST_NOTIFICATIONS** dialog only appears on Android 13+, the `await` lasts as long as the person takes, and if they go back the `State` has already been disposed. The fix: `if (!mounted) return;` after the await. The prevention: a **widget test** with a slow permissions double, and the person leaving the screen midway."),
     [L("Por que só no Android 13 ou mais novo?", "Why only on Android 13 or newer?"), L("O que acontece com o State quando a pessoa volta de tela?", "What happens to the State when the person goes back?")]),
   dart(L("A API antiga desliga semana que vem. Escreva `verificar`, que decide a atualização ao abrir o app a partir da configuração remota: abaixo de `versao_minima` → **obrigar**; abaixo de `versao_recomendada` → **sugerir**; senão, **nenhuma**. Se a busca **falhar** ou passar do `limite`, **nenhuma** (sem rede, ninguém fica trancado fora do app; a regra vale na próxima abertura). Campo ausente ou que não é texto: ignore aquela regra.",
          "The old API switches off next week. Write `verificar`, which decides the update on app launch from the remote config: below `versao_minima` → **force**; below `versao_recomendada` → **suggest**; otherwise **none**. If the fetch **fails** or goes past `limite`, **none** (with no network, nobody is locked out of the app; the rule applies on the next launch). A missing field, or one that isn't text: ignore that rule."),
     COD_ATUALIZA_INI,
     [teste(L("Abaixo da mínima: obrigar", "Below the minimum: force"), "await verificar(ConfigFalsa(kora), '1.3.9')", "Atualizacao.obrigar"),
      teste(L("Na mínima, abaixo da recomendada: sugerir", "At the minimum, below recommended: suggest"), "await verificar(ConfigFalsa(kora), '1.4.0')", "Atualizacao.sugerir"),
      teste(L("1.10.0 está em dia", "1.10.0 is up to date"), "await verificar(ConfigFalsa(kora), '1.10.0')", "Atualizacao.nenhuma"),
      teste(L("Sem rede: nenhuma", "No network: none"), "await verificar(ConfigFalsa(kora, falha: true), '1.0.0')", "Atualizacao.nenhuma"),
      teste(L("Servidor lento: desiste no limite", "Slow server: gives up at the limit"), "await verificar(ConfigFalsa(kora, demora: const Duration(seconds: 2)), '1.0.0', limite: const Duration(milliseconds: 200))", "Atualizacao.nenhuma"),
      teste(L("Só a recomendada configurada", "Only the recommended one set"), "await verificar(ConfigFalsa(<String, Object?>{'versao_recomendada': '1.5.0'}), '1.4.9')", "Atualizacao.sugerir"),
      teste(L("Valor estranho é ignorado", "An odd value is ignored"), "await verificar(ConfigFalsa(<String, Object?>{'versao_minima': 14}), '1.0.0')", "Atualizacao.nenhuma")],
     COD_ATUALIZA_SOL,
     L("A atualização forçada é poderosa e perigosa: um erro na regra tranca a vila inteira fora do app. Por isso o padrão é **seguro**: sem resposta em poucos segundos, segue sem barrar (o mundo 9 em ação: `timeout` e `catch`). Valores remotos são **dados de fora**, então nada de `as String` cego: `is String` antes de usar. E compare versões como números, nunca como texto.",
       "A forced update is powerful and dangerous: a mistake in the rule locks the whole village out of the app. That's why the default is **safe**: no answer within a few seconds, carry on without blocking (world 9 in action: `timeout` and `catch`). Remote values are **outside data**, so no blind `as String`: `is String` before using it. And compare versions as numbers, never as text."),
     [L("Sem resposta a tempo, qual escolha não tranca ninguém fora do app? Prenda a busca num limite de tempo e trate a falha.", "With no answer in time, which choice locks nobody out of the app? Put a time limit on the fetch and handle the failure."),
      L("Valor remoto é dado de fora: confirme o tipo antes de usar e ignore a regra quando ele não servir, em vez de converter às cegas.", "A remote value is outside data: check its type before using it and ignore the rule when it doesn't fit, instead of converting blindly.")],
     preludio=PRE_ATUALIZA),
   tela(L("Monte a tela de atualização obrigatória. Ela precisa dizer **por que** (o servidor da vila mudou) e ter o botão **Atualizar agora**. Como é obrigatória, **sem botão de fechar**. E com letra em 200% o texto cresce: a tela tem que **rolar**, sem estourar em 320 ou 412 de largura.",
          "Build the forced-update screen. It must say **why** (the village server changed) and have the **Update now** button. Since it's mandatory, **no close button**. And with text at 200% the text grows: the screen must **scroll**, without overflowing at 320 or 412 wide."),
     COD_TELA_ATUALIZA_INI, "TelaAtualizar",
     [{"tipo": "textos", "textos": ["Atualizar agora", "servidor"]},
      {"tipo": "nao_existe", "filtro": {"w": "IconButton"}, "rotulo": L("Sem botão de fechar: a atualização é obrigatória.", "No close button: the update is mandatory.")},
      {"tipo": "existe", "filtro": {"w": "SingleChildScrollView"}, "rotulo": L("O conteúdo rola quando a letra cresce.", "The content scrolls when the text grows.")},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2},
      {"tipo": "rotulos"}],
     COD_TELA_ATUALIZA_SOL,
     L("Uma tela que barra a pessoa precisa **explicar** em palavras simples, oferecer **um caminho só** e funcionar com **letra grande**. O botão de fechar contradiz a regra (se dá para fechar, é sugestão, e aí sim entra um \"Agora não\"). `SingleChildScrollView` deixa o texto crescer sem estourar, e o ícone é decoração.",
       "A screen that blocks someone must **explain** in plain words, offer **a single path** and work with **large text**. A close button contradicts the rule (if you can close it, it's a suggestion, and then a \"Not now\" fits). `SingleChildScrollView` lets the text grow without overflowing, and the icon is decoration."),
     [L("Se a atualização é obrigatória, sobra um caminho só. O que, na tela, contradiz isso?", "If the update is mandatory, only one path is left. What on the screen contradicts that?"),
      L("Com letra a 200%, o conteúdo não cabe parado no centro: ele precisa poder rolar, e a tela precisa dizer o motivo em palavras.", "At 200% text, the content doesn't fit sitting in the centre: it needs to be able to scroll, and the screen must say why in words.")]),
   escolha(L("A 1.5.0 ficou 15 MB maior que a 1.4.0. Como você descobre o que engordou?", "1.5.0 is 15 MB bigger than 1.4.0. How do you find out what grew?"),
     [(L("Ligar a ofuscação, que encolhe o código e costuma resolver esse tipo de aumento", "Turn on obfuscation, which shrinks the code and usually fixes this kind of growth"), False, L("A ofuscação tira pouco, e não diz de onde veio o aumento.", "Obfuscation removes little, and doesn't say where the growth came from.")),
      (L("Gerar com `--analyze-size` para uma arquitetura e abrir o relatório no DevTools", "Build with `--analyze-size` for one architecture and open the report in DevTools"), True, L("Isso: o relatório mostra quanto pesa cada pacote, fonte e imagem.", "Right: the report shows how much each package, font and image weighs.")),
      (L("Publicar um APK universal no lugar do App Bundle, que sai menor para cada aparelho", "Publish a universal APK instead of the App Bundle, which comes out smaller per device"), False, L("É o contrário: o App Bundle entrega a cada aparelho só o que ele usa.", "It's the opposite: the App Bundle delivers to each device only what it uses."))],
     L("`flutter build appbundle --analyze-size --target-platform android-arm64` gera um relatório que o **DevTools** (App Size) abre em árvore: pacote por pacote, asset por asset. Quase sempre é uma imagem gigante, uma fonte inteira ou um pacote pesado que entrou por um detalhe.", "`flutter build appbundle --analyze-size --target-platform android-arm64` produces a report that **DevTools** (App Size) opens as a tree: package by package, asset by asset. It's nearly always a huge image, a whole font or a heavy package added for a small detail."),
     [L("Antes de cortar, é preciso medir.", "Before cutting, you need to measure."), L("Qual ferramenta mostra o peso de cada parte?", "Which tool shows the weight of each part?")]),
   escolha(L("O posto de saúde quer, além do app, um widget na tela inicial do iPhone e do Android com a próxima vacina. O que você propõe?", "Besides the app, the health post wants a home-screen widget on iPhone and Android showing the next vaccine. What do you propose?"),
     [(L("Reescrever o app inteiro em Swift e Kotlin, porque o Flutter não tem como aparecer na tela inicial de nenhum dos dois sistemas", "Rewrite the whole app in Swift and Kotlin, because Flutter has no way to appear on the home screen of either system"), False, L("Jogaria fora o app pronto por causa de uma peça pequena.", "It would throw away the finished app for the sake of one small piece.")),
      (L("Desenhar o widget em Flutter e pedir ao sistema que mostre o app em miniatura na tela inicial", "Draw the widget in Flutter and ask the system to show the app in miniature on the home screen"), False, L("Os sistemas não rodam o Flutter dentro dos widgets da tela inicial.", "The systems don't run Flutter inside home-screen widgets.")),
      (L("Manter o app em Flutter e escrever os widgets em código nativo (SwiftUI e Jetpack Glance), lendo os dados do app", "Keep the app in Flutter and write the widgets in native code (SwiftUI and Jetpack Glance), reading the app's data"), True, L("Isso: cada parte com a ferramenta certa, conversando por dados compartilhados.", "Right: each part with the right tool, talking through shared data."))],
     L("Flutter rende quando **a mesma interface** serve às duas plataformas. Recursos que **o sistema desenha** (widgets da tela inicial, Live Activities, complicações de relógio) são **nativos**, e convivem com o app Flutter. Projetos que vivem desses recursos, ou que precisam de cada novidade do sistema no dia do lançamento, ou de um app mínimo, podem ser **nativos de vez**.", "Flutter pays off when **the same interface** serves both platforms. Features **the system draws** (home-screen widgets, Live Activities, watch complications) are **native**, and live alongside the Flutter app. Projects built around those features, or needing every new OS feature on launch day, or a minimal app, may be better **fully native**."),
     [L("Quem desenha o widget da tela inicial: o app ou o sistema?", "Who draws the home-screen widget: the app or the system?"), L("Precisa jogar fora o que já funciona?", "Do you need to throw away what already works?")])],
  escolha(L("Duas semanas depois, a empresa de ônibus muda o formato da API de horários, e a tela do 110 começa a mostrar dados errados. A correção leva dias na revisão. O que você faz agora?", "Two weeks later, the bus company changes the timetable API format, and the 110 screen starts showing wrong data. The fix takes days in review. What do you do now?"),
     [(L("Forçar a atualização da vila inteira pela configuração remota, mesmo sem uma versão corrigida publicada", "Force everyone to update through the remote config, even with no fixed version published yet"), False, L("Forçar para qual versão? Nenhuma corrige ainda; seria trancar a vila fora do app.", "Force to which version? None fixes it yet; it would lock the village out of the app.")),
      (L("Esperar a revisão sem mexer em nada, porque qualquer mudança remota exige uma versão nova na loja", "Wait for review without touching anything, because any remote change needs a new store version"), False, L("Configuração remota existe justamente para mudar comportamento sem versão nova.", "Remote config exists precisely to change behaviour without a new version.")),
      (L("Desligar a tela do ônibus pela configuração remota, com um aviso honesto, até a correção chegar à loja", "Switch off the bus screen through the remote config, with an honest notice, until the fix reaches the store"), True, L("Isso: a chave de desligar tira o dado errado do ar em minutos, e o resto do app segue.", "Right: the kill switch takes the wrong data off air in minutes, and the rest of the app carries on."))],
     L("Mesma configuração remota, outro uso: a **chave de desligar**. Dado errado sobre ônibus é pior que nenhum dado; desligar o recurso, com aviso honesto, compra o tempo da revisão.", "Same remote config, another use: the **kill switch**. Wrong bus data is worse than none; switching the feature off, with an honest notice, buys the time review takes."),
     [L("Existe versão corrigida para onde forçar?", "Is there a fixed version to force people to?"), L("O que dá para mudar sem passar pela loja?", "What can you change without going through the store?")]),
  L("No lançamento: **pause** quando os números pioram e corrija com **versão nova**; **envie os símbolos** antes de qualquer limpeza; procure o defeito nas **costuras** (permissão + ciclo de vida) e cubra com **teste**; **atualização forçada** e **chave de desligar** por configuração remota, com **padrão seguro** sem rede; e **meça** o tamanho antes de cortar.", "At release: **halt** when the numbers get worse and fix with a **new version**; **upload the symbols** before any clean-up; look for the defect at the **seams** (permission + lifecycle) and cover it with a **test**; **forced update** and **kill switch** through remote config, with a **safe default** offline; and **measure** size before cutting."),
  [linha(L("Alguém salvou `versao_minima: 14` (número, sem aspas) na configuração remota. Desde então, o app fecha ao abrir, mesmo com a rede boa. Qual linha do código antigo quebra?", "Someone saved `versao_minima: 14` (a number, unquoted) in the remote config. Since then, the app crashes on launch, even with good network. Which line of the old code breaks?"),
     COD_VERIFICAR_VELHO, 3,
     L("`as String` num valor que veio de fora é uma promessa que o servidor não fez: com um número, o cast lança na hora, e na abertura isso fecha o app. Configuração remota é **dado de fora**: confira com `is String` e ignore a regra quando o tipo não servir, como no `verificar` que você escreveu. E a linha 2, sem `try`, ainda fecharia o app no primeiro `timeout`.",
       "`as String` on a value from outside is a promise the server never made: with a number, the cast throws at once, and at launch that crashes the app. Remote config is **outside data**: check with `is String` and ignore the rule when the type doesn't fit, like the `verificar` you wrote. And line 2, without a `try`, would still crash the app on the first `timeout`."),
     [L("A rede está boa: o problema é o valor que chegou.", "The network is fine: the problem is the value that arrived."), L("Procure onde o código supõe o tipo do valor.", "Look for where the code assumes the value's type.")],
     porques={2: L("Sem try, um timeout fecharia o app, mas aqui a rede está boa e a resposta chega.", "Without a try, a timeout would crash the app, but here the network is fine and the answer arrives."),
              4: L("A comparação nem chega a rodar: a linha de cima já lançou.", "The comparison never runs: the line above has already thrown.")}),
   escolha(L("Na configuração remota, alguém digitou `versao_minima: 9.0.0` por engano. O que o seu `verificar` faz com quem está na 1.5.0?", "In the remote config, someone typed `versao_minima: 9.0.0` by mistake. What does your `verificar` do to people on 1.5.0?"),
     [(L("Obriga todos a atualizar para uma versão inexistente, trancando a vila fora do app", "Forces all users to update to a version that doesn't exist, locking the village out"), True, L("Isso: a regra está certa, o dado não. Por isso mudança na configuração remota merece revisão e liberação aos poucos.", "Right: the rule is right, the data isn't. That's why remote config changes deserve review and a gradual rollout.")),
      (L("Ignora o valor, porque o timeout e o padrão seguro protegem contra números grandes", "Ignores the value, because the timeout and the safe default protect against large numbers"), False, L("O padrão seguro cobre falta de resposta, não resposta errada.", "The safe default covers no answer, not a wrong answer.")),
      (L("Mostra a sugestão de atualizar, porque a versão mínima só vale para quem está na 1.3", "Shows the update suggestion, because the minimum version only applies to people on 1.3"), False, L("1.5.0 < 9.0.0: a regra da mínima obriga.", "1.5.0 < 9.0.0: the minimum rule forces it."))],
     L("Configuração remota é **código sem compilador**: revise, libere aos poucos e tenha como voltar.", "Remote config is **code without a compiler**: review it, roll it out gradually and keep a way back."),
     [L("1.5.0 é menor que 9.0.0?", "Is 1.5.0 lower than 9.0.0?"), L("O padrão seguro vale para quê?", "What does the safe default cover?")])],
  resumo=L("A versão 1.5.0 fecha ao pedir notificação, chega ilegível ao painel, engordou 15 MB, e a API antiga vai desligar.", "Version 1.5.0 crashes when asking for notifications, reaches the dashboard unreadable, grew 15 MB, and the old API is about to switch off."), desafio=True))
