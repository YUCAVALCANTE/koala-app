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

COD_PLIST = """<key>NSCameraUsageDescription</key>
<string>Camera</string>"""

COD_FLUXO_INI = """enum Estado { naoPerguntado, concedida, negada, negadaPermanente, restrita }

abstract interface class Permissoes {
  Future<Estado> status();       // só lê, não mostra nada
  Future<Estado> pedir();        // mostra a caixa do sistema
  Future<bool> explicar();       // a tela do app; true = a pessoa tocou em Continuar
  Future<void> abrirAjustes();   // abre a página do app nos Ajustes
}

/// Devolve 'camera', 'galeria' ou 'ajustes'.
Future<String> enviarReceita(Permissoes p) async {
  final s = await p.pedir();
  return s == Estado.concedida ? 'camera' : 'galeria';
}

// ---- dublê usado pelos testes (não precisa mexer) ----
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
  L("Câmera, localização e microfone são **permissões em tempo de execução**: o app precisa **declarar** cada uma (no AndroidManifest.xml e, no iOS, com uma frase de uso no Info.plist) e **pedir** na hora, pela caixa do sistema. O sistema guarda a resposta. No Android, depois de **duas recusas** a caixa não aparece mais: a permissão fica **negada permanentemente** e só os Ajustes do aparelho mudam isso. No iOS, a caixa aparece **uma única vez**. Por isso a ordem importa: pedir **no momento do uso**, **explicar antes** com uma tela do próprio app, pedir **só o necessário** e ter um **plano B** para quem nega.",
    "Camera, location and microphone are **runtime permissions**: the app must **declare** each one (in AndroidManifest.xml and, on iOS, with a usage sentence in Info.plist) and **request** it at the moment, through the system dialog. The system remembers the answer. On Android, after **two refusals** the dialog stops appearing: the permission becomes **permanently denied** and only the device Settings can change it. On iOS, the dialog appears **only once**. That is why order matters: ask **at the moment of use**, **explain first** with a screen of your own, ask **only for what you need** and have a **plan B** for people who refuse."),
  [termo(L("Permissão em tempo de execução", "Runtime permission"), L("Acesso sensível que a pessoa concede ou nega na hora, por uma caixa do sistema.", "Sensitive access the person grants or denies on the spot, through a system dialog.")),
   termo(L("Negada permanentemente", "Permanently denied"), L("O sistema não mostra mais a caixa; só os Ajustes do aparelho reabrem o acesso.", "The system no longer shows the dialog; only the device Settings can reopen access.")),
   termo(L("Justificativa", "Rationale"), L("Tela do próprio app que explica para que serve o acesso, antes da caixa do sistema.", "A screen of your own app that explains what the access is for, before the system dialog."))],
  [classificar(L("Cada peça da permissão da câmera mora num lugar diferente. Onde fica cada uma?", "Each piece of the camera permission lives in a different place. Where does each one go?"),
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
   escolha(L("No iPhone, quantas vezes a caixa do sistema que pede a câmera aparece para a mesma pessoa?", "On an iPhone, how many times does the system dialog asking for the camera appear to the same person?"),
     [(L("Uma vez; depois, `request()` só devolve a resposta guardada", "Once; after that, `request()` just returns the stored answer"), True, L("Isso: no iOS, uma recusa já é definitiva até a pessoa mudar nos Ajustes.", "Right: on iOS, one refusal is final until the person changes it in Settings.")),
      (L("Duas vezes, igual ao Android, e então fica bloqueada de vez", "Twice, just like Android, and then it's blocked for good"), False, L("A regra das duas recusas é do Android; o iOS pergunta uma vez só.", "The two-refusals rule is Android's; iOS asks only once.")),
      (L("Sempre que o app chamar `request()`, até a pessoa aceitar", "Every time the app calls `request()`, until the person accepts"), False, L("Nenhum sistema deixa um app insistir assim; seria um jeito de vencer pelo cansaço.", "No system lets an app nag like that; it would be a way to wear people down."))],
     L("No iOS a caixa aparece **uma vez só**. Por isso a tela de justificativa, antes do pedido, vale ainda mais: é a única chance de a pessoa decidir sabendo o motivo.", "On iOS the dialog appears **only once**. That makes the rationale screen, before the request, even more valuable: it's the person's only chance to decide knowing the reason."),
     [L("O iOS é mais rígido que o Android aqui.", "iOS is stricter than Android here."), L("Depois da primeira resposta, só os Ajustes mudam.", "After the first answer, only Settings can change it.")]),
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
     [L("Comece trocando `p.pedir()` por `p.status()` e trate cada estado com um `if`.", "Start by swapping `p.pedir()` for `p.status()` and handle each state with an `if`."),
      L("A ordem: concedida, restrita, negadaPermanente; para o resto, `if (!await p.explicar()) return 'galeria';` e só então `pedir()`.", "The order: granted, restricted, permanentlyDenied; for the rest, `if (!await p.explicar()) return 'galeria';` and only then `pedir()`.")]),
   escolha(L("A Apple recusou a versão da farmácia citando a diretriz 5.1.1. O que está errado no Info.plist?", "Apple rejected the pharmacy version citing guideline 5.1.1. What's wrong in the Info.plist?"),
     [(L("A frase não diz para que a câmera serve nem o que acontece com a foto depois", "The sentence doesn't say what the camera is for or what happens to the photo afterwards"), True, L("Isso: a Apple exige um propósito claro, como \"Usamos a câmera para fotografar sua receita e enviá-la só à farmácia\".", "Right: Apple requires a clear purpose, such as \"We use the camera to photograph your prescription and send it only to the pharmacy\".")),
      (L("A chave certa seria `NSCameraPermission`, com o mesmo nome usado no Android", "The right key would be `NSCameraPermission`, named just the same as on Android"), False, L("A chave existe com esse nome mesmo; o problema é o texto dela.", "The key does exist under that name; the problem is its text.")),
      (L("O Info.plist não aceita texto livre; a frase precisa ir no código Dart", "Info.plist doesn't accept free text; the sentence must go in the app's Dart code"), False, L("A frase de uso vive justamente no Info.plist, e é ela que aparece na caixa.", "The usage sentence lives precisely in Info.plist, and it's what appears in the dialog."))],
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
  [escolha(L("No app do ônibus, a Dona Lurdes negou a localização duas vezes, no Android. Hoje ela mesma toca em **Perto de mim**. O que o app faz?", "In the bus app, Dona Lurdes refused location twice, on Android. Today she taps **Near me** herself. What does the app do?"),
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

COD_APAGAR_INI = """abstract interface class Servicos {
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

/// true = conta apagada. false = o servidor falhou: nada local é apagado, para a pessoa tentar de novo.
Future<bool> apagarConta(Servicos s, String usuarioId) async {
  await s.apagarCofre();
  await s.apagarBanco();
  await s.apagarNoServidor(usuarioId);
  return true;
}

// ---- dublê usado pelos testes (não precisa mexer) ----
class Falso implements Servicos {
  final bool semRede;
  final log = <String>[];
  Falso({this.semRede = false});
  Future<void> apagarNoServidor(String id) async {
    log.add('servidor:$id');
    if (semRede) throw ErroRede('sem sinal');
  }
  Future<void> apagarCofre() async => log.add('cofre');
  Future<void> apagarBanco() async => log.add('banco');
  Future<void> apagarPrefs() async => log.add('prefs');
  Future<void> zerarAnalytics() async => log.add('analytics');
}

Future<List<String>> registro({bool semRede = false}) async {
  final f = Falso(semRede: semRede);
  try {
    await apagarConta(f, 'u42');
  } catch (e) {
    f.log.add('estourou');
  }
  return f.log;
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
     [L("Para cada dado, pergunte: sem ele, o pão chega?", "For each piece of data, ask: without it, does the bread still arrive?"), L("São três as que valem.", "Three of them apply.")]),
   escolha(L("No Android 13 ou mais novo, este código precisa da permissão `READ_MEDIA_IMAGES` no manifesto?", "On Android 13 or newer, does this code need the `READ_MEDIA_IMAGES` permission in the manifest?"),
     [(L("Não: abre o seletor de fotos do sistema, que entrega só a foto escolhida", "No: it opens the system photo picker, which hands over only the chosen photo"), True, L("Isso: o image_picker usa o Photo Picker do Android e o PHPicker do iOS, e nenhum dos dois pede acesso à galeria inteira.", "Right: image_picker uses Android's Photo Picker and iOS's PHPicker, and neither asks for access to the whole gallery.")),
      (L("Sim: desde o Android 13, qualquer foto da galeria exige `READ_MEDIA_IMAGES`", "Yes: since Android 13, any photo from the gallery requires `READ_MEDIA_IMAGES`"), False, L("Essa permissão é para apps que leem a galeria por conta própria, não para quem usa o seletor.", "That permission is for apps that read the gallery themselves, not for those using the picker.")),
      (L("Sim, e ainda `READ_EXTERNAL_STORAGE` para os aparelhos mais antigos da vila", "Yes, plus `READ_EXTERNAL_STORAGE` for the village's older devices"), False, L("Nos aparelhos antigos, o seletor chega pelo Google Play; pedir armazenamento seria acesso demais.", "On older devices the picker arrives through Google Play; asking for storage would be far too much access."))],
     L("O **seletor do sistema** é a saída mais respeitosa: a pessoa escolhe, o app recebe **só aquela foto**. Por isso ele é o plano B perfeito quando a câmera é negada, e muitas vezes dispensa até o plano A.", "The **system picker** is the most respectful option: the person chooses, the app receives **only that photo**. That makes it the perfect plan B when the camera is refused, and often it makes plan A unnecessary."),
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
   escolha(L("O app usa um SDK de mapas e um de análise de uso. O que vai no formulário Data safety do Google Play?", "The app uses a maps SDK and a usage-analytics SDK. What goes in Google Play's Data safety form?"),
     [(L("Também tudo o que esses SDKs coletam e enviam, mesmo que seu código nunca toque nesses dados", "Also everything those SDKs collect and send, even if your code never touches that data"), True, L("Isso: para a loja e para a lei, o app é responsável por tudo que roda dentro dele.", "Right: for the store and the law, the app is responsible for everything running inside it.")),
      (L("Só os dados que o seu próprio código envia para o servidor da padaria, que é o que você controla", "Only the data your own code sends to the bakery's server, which is the part you control"), False, L("Os SDKs rodam no seu app, com o seu nome na loja: a coleta deles é declarada por você.", "The SDKs run in your app, under your name in the store: their collection is declared by you.")),
      (L("Nada sobre os SDKs, porque cada empresa declara os dados dela no próprio site", "Nothing about the SDKs, because each company declares its data on its own website"), False, L("A pessoa que instala vê só a sua ficha na loja; ela precisa estar completa.", "The person installing only sees your store listing; it must be complete."))],
     L("SDK de terceiro **é o seu app coletando**. Antes de instalar um pacote, leia o que ele coleta; na App Store, SDKs comuns trazem um **manifesto de privacidade** (PrivacyInfo.xcprivacy) que entra na conta do app.", "A third-party SDK **is your app collecting**. Before installing a package, read what it collects; on the App Store, common SDKs ship a **privacy manifest** (PrivacyInfo.xcprivacy) that counts towards the app."),
     [L("Em nome de quem o app aparece na loja?", "Under whose name does the app appear in the store?"), L("Quem a Dona Lurdes vai culpar?", "Who will Dona Lurdes blame?")]),
   dart(L("A pessoa tocou em **Apagar minha conta**. Escreva `apagarConta`: primeiro o **servidor** (enquanto o token ainda está no cofre, para o pedido ser autenticado); se ele falhar com `ErroRede`, **não apague nada** no aparelho e devolva `false`; se der certo, apague **banco, preferências e cofre** e **zere o analytics** (um id novo e anônimo, nunca o antigo de novo), e devolva `true`.",
          "The person tapped **Delete my account**. Write `apagarConta`: the **server** first (while the token is still in the vault, so the request is authenticated); if it fails with `ErroRede`, **delete nothing** on the device and return `false`; if it works, wipe the **database, preferences and vault**, **reset analytics** (a new anonymous id, never the old one again), and return `true`."),
     COD_APAGAR_INI,
     [teste(L("O servidor vem primeiro", "The server comes first"), "(await registro()).first", "servidor:u42"),
      teste(L("Tudo o que é local é apagado, e o analytics zerado", "Everything local is wiped, and analytics reset"), "((await registro()).skip(1).toList()..sort())", "[analytics, banco, cofre, prefs]"),
      teste(L("Devolve true quando deu certo", "Returns true when it worked"), "await apagarConta(Falso(), 'u42')", "true"),
      teste(L("Sem rede: devolve false, sem estourar", "No network: returns false, without blowing up"), "await apagarConta(Falso(semRede: true), 'u42')", "false"),
      teste(L("Sem rede: nada local é apagado", "No network: nothing local is wiped"), "await registro(semRede: true)", "[servidor:u42]")],
     COD_APAGAR_SOL,
     L("Apagar o cofre antes do servidor deixaria o pedido **sem token**: a conta continuaria viva no servidor e a pessoa, deslogada, sem como tentar de novo. Por isso o servidor vem **primeiro**, e uma falha de rede **para tudo**. Depois, o aparelho fica limpo, e o analytics recebe um **id novo**: identificar a pessoa de novo com o id antigo desfaria o pedido dela. No servidor, a exclusão alcança também o que foi para terceiros; o que a lei manda guardar (como nota fiscal) fica retido só pelo prazo legal, e a pessoa é avisada disso.",
       "Wiping the vault before the server would leave the request **without a token**: the account would stay alive on the server and the person, signed out, with no way to retry. That's why the server comes **first**, and a network failure **stops everything**. Then the device is wiped, and analytics gets a **new id**: identifying the person again with the old id would undo their request. On the server, deletion also reaches what went to third parties; what the law requires you to keep (such as invoices) is retained only for the legal period, and the person is told so."),
     [L("Ponha `apagarNoServidor` num `try` logo no começo, com `on ErroRede { return false; }`.", "Put `apagarNoServidor` in a `try` right at the start, with `on ErroRede { return false; }`."),
      L("Depois do servidor: `apagarBanco()`, `apagarPrefs()`, `apagarCofre()`, `zerarAnalytics()` e `return true;`.", "After the server: `apagarBanco()`, `apagarPrefs()`, `apagarCofre()`, `zerarAnalytics()` and `return true;`.")]),
   escolha(L("A farmácia de Kora passou a usar o app para receitas. Um parceiro de anúncios oferece dinheiro pela lista de remédios comprados e pelo identificador de publicidade do aparelho. O que você responde?", "The Kora pharmacy now uses the app for prescriptions. An advertising partner offers money for the list of medicines bought and the device's advertising identifier. What do you answer?"),
     [(L("Aceitar, desde que a política de privacidade cite o parceiro e a pessoa marque uma caixa de concordo no cadastro", "Accept, as long as the privacy policy names the partner and the person ticks an I agree box at sign-up"), False, L("Remédio comprado é dado de saúde, e a LGPD veda repassá-lo para ganho econômico; uma caixa no cadastro não muda isso.", "Medicines bought are health data, and the LGPD forbids passing them on for economic gain; a box at sign-up doesn't change that.")),
      (L("Recusar a lista de remédios, que é dado de saúde, e usar o identificador só com consentimento e o ATT", "Refuse the medicine list, which is health data, and use the identifier only with consent and ATT"), True, L("Isso: saúde não vira anúncio, e o identificador de publicidade depende do consentimento da pessoa (e do ATT, no iOS).", "Right: health doesn't become ads, and the advertising identifier depends on the person's consent (and on ATT, on iOS).")),
      (L("Aceitar só com os dados anonimizados, trocando o nome da pessoa pelo identificador de publicidade do aparelho", "Accept only with anonymised data, swapping the person's name for the device's advertising identifier"), False, L("O identificador de publicidade existe justamente para ligar dados à mesma pessoa: isso é pseudônimo, não anônimo.", "The advertising identifier exists precisely to link data to the same person: that's pseudonymous, not anonymous."))],
     L("Dado de **saúde** é sensível (art. 11), e o **§ 4** veda o uso compartilhado de dados de saúde para obter **vantagem econômica**. O identificador de publicidade é dado pessoal: anúncio personalizado pede **consentimento**, e no iOS o app precisa da caixa do **App Tracking Transparency** antes de ler o IDFA ou rastrear entre apps.", "**Health** data is sensitive (art. 11), and **§ 4** forbids sharing health data to obtain **economic advantage**. The advertising identifier is personal data: personalised ads need **consent**, and on iOS the app needs the **App Tracking Transparency** prompt before reading the IDFA or tracking across apps."),
     [L("O que uma lista de remédios revela sobre alguém?", "What does a list of medicines reveal about someone?"), L("Trocar o nome por um identificador fixo torna o dado anônimo?", "Does swapping a name for a fixed identifier make the data anonymous?")]),
   multipla(L("A Dona Lurdes escreveu para a farmácia pelo app. Quais pedidos dela a farmácia precisa atender pela LGPD (art. 18)?", "Dona Lurdes wrote to the pharmacy through the app. Which of her requests must the pharmacy meet under the LGPD (art. 18)?"),
     [(L("Ver uma cópia de todos os dados que guardam sobre ela", "See a copy of all the data they keep about her"), True),
      (L("Corrigir o telefone, que mudou no mês passado", "Correct her phone number, which changed last month"), True),
      (L("Saber com quais empresas os dados dela foram compartilhados", "Know which companies her data was shared with"), True),
      (L("Retirar o consentimento para receber ofertas", "Withdraw consent to receive offers"), True),
      (L("Apagar as receitas de remédio controlado que a farmácia é obrigada a reter", "Delete the controlled-medicine prescriptions the pharmacy is required to retain"), False),
      (L("Receber o código-fonte do app para ver como os dados são tratados", "Receive the app's source code to see how the data is processed"), False)],
     L("O art. 18 garante **acesso**, **correção**, **informação sobre compartilhamento**, **portabilidade**, **revogação do consentimento** e **eliminação** do que foi tratado com consentimento. O que a lei **obriga a guardar** (receitas retidas pela vigilância sanitária) fica, e a pessoa é informada; e o direito é sobre os **dados**, não sobre o código do app.", "Art. 18 guarantees **access**, **correction**, **information about sharing**, **portability**, **withdrawal of consent** and **deletion** of what was processed by consent. What the law **requires you to keep** (prescriptions retained under health regulations) stays, and the person is told; and the right covers the **data**, not the app's code."),
     [L("Quatro valem.", "Four apply."), L("Uma obrigação legal de guardar pesa mais que o pedido de apagar.", "A legal duty to retain outweighs the request to delete.")])],
  escolha(L("O posto de saúde quer usar um SDK gratuito de \"engajamento\" que lê a lista de apps instalados no aparelho. O que você recomenda?", "The health post wants to use a free \"engagement\" SDK that reads the list of apps installed on the device. What do you recommend?"),
     [(L("Instalar e declarar tudo no Data safety, já que a declaração honesta resolve o problema", "Install it and declare everything in Data safety, since an honest declaration solves the problem"), False, L("Declarar não torna necessário: a lista de apps revela saúde, religião e finanças sem servir à vacinação.", "Declaring doesn't make it necessary: the app list reveals health, religion and finances without serving vaccination.")),
      (L("Instalar, mas pedir consentimento numa caixa na abertura, com o botão Aceitar em destaque e letra grande", "Install it, but ask for consent in a launch dialog, with the Accept button highlighted in large text"), False, L("Consentimento empurrado na abertura não é livre, e o dado continua sem finalidade.", "Consent pushed at launch isn't free, and the data still has no purpose.")),
      (L("Não usar: o SDK coleta algo sem relação com vacinas, e o Google Play restringe essa leitura", "Don't use it: the SDK collects something unrelated to vaccines, and Google Play restricts that read"), True, L("Isso: sem finalidade, não há base; e a loja limita a consulta de apps instalados a casos justificados.", "Right: no purpose, no basis; and the store limits querying installed apps to justified cases."))],
     L("Gratuito para quem? Um SDK que coleta **além da finalidade** do app é custo para a pessoa e risco para o posto. Minimização vale para o que você escreve **e para o que você instala**.", "Free for whom? An SDK that collects **beyond the app's purpose** costs the person and endangers the health post. Minimisation applies to what you write **and to what you install**."),
     [L("Que finalidade do app de vacinas depende da lista de apps?", "Which purpose of the vaccine app depends on the app list?"), L("Declarar algo o torna necessário?", "Does declaring something make it necessary?")]),
  L("Cada dado precisa de **finalidade**, **necessidade** e **base legal**. Prefira o **seletor do sistema** e a **localização aproximada**, responda pelos **SDKs** que instala, nunca transforme **dado de saúde** em anúncio, atenda os **direitos do titular** e deixe **apagar a conta** no app (e por um link na web, no Google Play).", "Every piece of data needs a **purpose**, **necessity** and a **legal basis**. Prefer the **system picker** and **approximate location**, answer for the **SDKs** you install, never turn **health data** into ads, honour **data subject rights** and let people **delete their account** in the app (and through a web link, on Google Play)."),
  [escolha(L("Por que o seletor de fotos do sistema é melhor que pedir acesso à galeria?", "Why is the system photo picker better than asking for gallery access?"),
     [(L("Entrega ao app só as fotos escolhidas, sem pedir permissão", "It hands the app only the chosen photos, without asking permission"), True, L("Isso: o mínimo, sem caixa de permissão.", "Right: the minimum, with no permission dialog.")),
      (L("Comprime as fotos sozinho e assim economiza a rede da vila", "It compresses photos on its own and so saves the village's data"), False, L("A compressão é outro ajuste; a vantagem aqui é de privacidade.", "Compression is a separate setting; the advantage here is privacy.")),
      (L("Só funciona com contas logadas, o que deixa o envio mais seguro", "It only works with signed-in accounts, which makes uploading safer"), False, L("O seletor não depende de conta nenhuma.", "The picker doesn't depend on any account."))],
     L("Seletor do sistema = **só o escolhido**, sem permissão.", "System picker = **only what was chosen**, no permission."), [L("Quem vê a galeria inteira?", "Who sees the whole gallery?"), L("Há caixa de permissão?", "Is there a permission dialog?")]),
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

M.append(missao("m10c", 10, L("O lembrete que chegou de madrugada", "The reminder that arrived in the small hours"), "pipo",
  L("O posto de saúde pediu um lembrete um dia antes de cada consulta. O Pipo fez em uma tarde. Resultado da primeira semana: a Dona Lurdes, com consulta às 6h30, foi acordada às 6h30 do dia anterior; o Seu Anselmo, que estava visitando a filha em Manaus, recebeu o aviso uma hora fora do combinado; e quem tem celular novo não recebeu nada. Para piorar, a padaria usa o mesmo canal para mandar ofertas três vezes por dia, e metade da vila desligou as notificações do app.",
    "The health post asked for a reminder one day before each appointment. Pipo built it in an afternoon. First week's results: Dona Lurdes, with a 6:30 appointment, was woken at 6:30 the day before; Seu Anselmo, visiting his daughter in Manaus, got the alert an hour off; and people with new phones got nothing at all. To make it worse, the bakery uses the same channel for offers three times a day, and half the village has turned off the app's notifications."),
  L("Há dois tipos de notificação. A **local** é agendada pelo próprio app no aparelho (com o flutter_local_notifications): serve quando o horário já é conhecido, como o lembrete de uma consulta marcada, e funciona sem rede. A **push** vem do servidor: o app obtém um **token** do **Firebase Cloud Messaging (FCM)**, envia ao servidor, e o servidor manda a mensagem pelo FCM, que entrega direto no Android e passa pelo **APNs** da Apple no iPhone (para isso, a chave do APNs fica cadastrada no Firebase). Serve para o que muda fora do aparelho: consulta remarcada, pedido pronto. Nos dois casos, **mostrar** depende da pessoa: no **Android 13+** é a permissão **POST_NOTIFICATIONS**, pedida em tempo de execução, e no iOS a autorização de alertas. Horário é coisa séria: o instante da consulta fica em **UTC**, e o lembrete é calculado no **fuso** de quem vai receber, com o pacote **timezone**, que conhece as regras de cada lugar (inclusive horário de verão, onde existe). No Android, cada notificação pertence a um **canal** que a pessoa liga e desliga separadamente. E respeito: nada de madrugada, nada de oferta disfarçada de aviso.",
    "There are two kinds of notification. A **local** one is scheduled by the app itself on the device (with flutter_local_notifications): it fits when the time is already known, like the reminder for a booked appointment, and works offline. A **push** one comes from the server: the app gets a **token** from **Firebase Cloud Messaging (FCM)**, sends it to the server, and the server sends the message through FCM, which delivers straight to Android and goes through Apple's **APNs** on iPhone (for that, the APNs key is registered in Firebase). It fits what changes outside the device: a rescheduled appointment, an order ready. Either way, **showing** it depends on the person: on **Android 13+** it's the **POST_NOTIFICATIONS** permission, requested at runtime, and on iOS the alert authorisation. Time is serious business: the appointment instant is stored in **UTC**, and the reminder is worked out in the recipient's **time zone**, with the **timezone** package, which knows each place's rules (including daylight saving, where it exists). On Android, every notification belongs to a **channel** the person can switch on and off separately. And respect: nothing in the small hours, no offers dressed up as alerts."),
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
     [L("Calcule `relogio = alvo.add(fuso)` e olhe `relogio.hour`. Para as 21h, monte `DateTime.utc(relogio.year, relogio.month, relogio.day, 21)` e volte para UTC com `.subtract(fuso)`.", "Work out `relogio = alvo.add(fuso)` and look at `relogio.hour`. For 21:00, build `DateTime.utc(relogio.year, relogio.month, relogio.day, 21)` and go back to UTC with `.subtract(fuso)`."),
      L("Se a hora for menor que 7, as 21h são do dia anterior: tire um dia. Só depois confira `alvo.isBefore(agora)` e tente `consulta.subtract(const Duration(hours: 2))`.", "If the hour is below 7, 21:00 belongs to the previous day: subtract a day. Only then check `alvo.isBefore(agora)` and try `consulta.subtract(const Duration(hours: 2))`.")]),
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
   escolha(L("Com os dois canais abaixo, a Dona Lurdes desligou só as ofertas. Antes, com um canal só, o que ela fez?", "With the two channels below, Dona Lurdes turned off only the offers. Before, with a single channel, what did she do?"),
     [(L("Desligou tudo, inclusive os lembretes de consulta, porque não dava para separar", "Turned off everything, including appointment reminders, because they couldn't be separated"), True, L("Isso: com um canal só, calar as ofertas cala o lembrete junto.", "Right: with a single channel, silencing offers silences the reminder too.")),
      (L("Silenciou as ofertas pelo modo Não Perturbe, que deixa passar só o que é importante", "Silenced the offers with Do Not Disturb, which lets through only what matters"), False, L("O Não Perturbe não sabe o que é oferta e o que é consulta: ele olha o canal e a importância.", "Do Not Disturb doesn't know offers from appointments: it looks at the channel and its importance.")),
      (L("Pediu à padaria para mandar menos ofertas, e o app reduziu o volume do canal sozinho", "Asked the bakery to send fewer offers, and the app turned the channel volume down on its own"), False, L("O app não muda sozinho o canal que a pessoa ajustou; só ela muda.", "The app can't change a channel the person adjusted on its own; only she can."))],
     L("No Android, **canal** é a unidade de controle da pessoa. Separe por **tipo e importância** (consultas em alta, ofertas em baixa), dê nomes claros e mande pouco. Quem abusa perde o canal inteiro, e com ele o aviso que importava.", "On Android, the **channel** is the person's unit of control. Separate by **type and importance** (appointments high, offers low), give clear names and send little. Abuse it and you lose the whole channel, and with it the alert that mattered."),
     [L("Num canal só, dá para desligar só uma parte?", "With a single channel, can you turn off just one part?"), L("O que ela perdeu junto com as ofertas?", "What did she lose along with the offers?")],
     contexto=codigo(COD_CANAIS, titulo=L("Canais do app de serviços", "The services app's channels")))],
  escolha(L("A farmácia quer um lembrete diário do remédio às 8h. O Pipo agendou a primeira vez e somou 24 horas para cada dia seguinte, num aparelho de uma cidade com horário de verão. O que acontece?", "The pharmacy wants a daily medicine reminder at 8:00. Pipo scheduled the first one and added 24 hours for each following day, on a phone in a city with daylight saving. What happens?"),
     [(L("Nada muda: um dia sempre tem 24 horas, então o lembrete continua chegando às 8h em todas as estações do ano", "Nothing changes: a day always has 24 hours, so the reminder keeps arriving at 8:00 in every season of the year"), False, L("No dia em que o relógio muda, aquele dia tem 23 ou 25 horas.", "On the day the clocks change, that day has 23 or 25 hours.")),
      (L("Depois da troca de horário, chega às 7h ou às 9h; o certo é repetir pela hora do relógio", "After the clocks change, it arrives at 7:00 or 9:00; the right way is to repeat by clock time"), True, L("Isso: repetir \"todo dia às 8h\" na zona da pessoa (matchDateTimeComponents) acompanha a troca.", "Right: repeating \"every day at 8:00\" in the person's zone (matchDateTimeComponents) follows the change.")),
      (L("O sistema corrige sozinho, porque toda notificação agendada segue o relógio do aparelho", "The system fixes it on its own, because every scheduled notification follows the device clock"), False, L("Agendar \"daqui a 24 horas\" fixa um instante, e o sistema dispara naquele instante.", "Scheduling \"24 hours from now\" fixes an instant, and the system fires at that instant."))],
     L("Mesma ideia, outro caso: **instante** não é **hora do relógio**. Lembrete que repete pela hora do relógio usa a **zona** (pacote timezone) e repete pelo **horário** (`matchDateTimeComponents: DateTimeComponents.time`), não por somas de 24 horas.", "Same idea, another case: an **instant** is not a **clock time**. A reminder that repeats by clock time uses the **zone** (timezone package) and repeats by **time of day** (`matchDateTimeComponents: DateTimeComponents.time`), not by adding 24 hours."),
     [L("Quantas horas tem o dia da troca de horário?", "How many hours does the clock-change day have?"), L("A pessoa quer o lembrete num instante fixo ou às 8h?", "Does the person want the reminder at a fixed instant or at 8:00?")]),
  L("Hora **conhecida no aparelho** é notificação **local**; novidade **do servidor** é **push** (FCM, e APNs no iPhone). No Android 13+, peça **POST_NOTIFICATIONS** no contexto. Guarde o instante em **UTC** e calcule no **fuso** da pessoa, sem madrugada. **Canais** separados e pouca mensagem.", "A time **known on the device** is a **local** notification; news **from the server** is **push** (FCM, and APNs on iPhone). On Android 13+, request **POST_NOTIFICATIONS** in context. Store the instant in **UTC** and work it out in the person's **zone**, never in the small hours. Separate **channels** and few messages."),
  [escolha(L("O servidor do posto manda a push, mas só o iPhone do Seu Anselmo não recebe; os Android recebem. O app pediu autorização e ele aceitou. Qual a suspeita mais forte?", "The post's server sends the push, but only Seu Anselmo's iPhone doesn't get it; Androids do. The app asked for authorisation and he accepted. What's the strongest suspect?"),
     [(L("Projeto iOS sem a capacidade de push, ou a chave do APNs fora do Firebase", "An iOS project without the push capability, or the APNs key missing from Firebase"), True, L("Isso: no iPhone, o FCM depende do APNs, e sem a chave ele não tem como entregar.", "Right: on iPhone, FCM depends on APNs, and without the key it can't deliver.")),
      (L("O canal de notificação do Android configurado com importância baixa demais", "The Android notification channel set to an importance that's too low"), False, L("Canal é coisa do Android; o problema está só no iPhone.", "Channels are an Android thing; the problem is only on iPhone.")),
      (L("A permissão POST_NOTIFICATIONS esquecida no AndroidManifest do projeto", "The POST_NOTIFICATIONS permission left out of the project's AndroidManifest"), False, L("Os Android recebem, então o manifesto está certo.", "The Androids receive, so the manifest is fine."))],
     L("Falha **só no iPhone**, com autorização dada: olhe o elo da Apple, **APNs** (capacidade de push no Xcode e chave cadastrada no Firebase).", "Failure **only on iPhone**, with authorisation granted: look at Apple's link, **APNs** (push capability in Xcode and the key registered in Firebase)."),
     [L("O que só o iPhone tem no caminho?", "What does only the iPhone have on the path?"), L("Quem entrega a mensagem no iOS?", "Who delivers the message on iOS?")])],
  resumo=L("Os lembretes de consulta chegam de madrugada, fora do fuso, ou nem chegam, e as ofertas no mesmo canal fizeram a vila desligar tudo.", "Appointment reminders arrive in the small hours, in the wrong time zone, or not at all, and offers on the same channel made the village turn everything off.")))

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
   dart(L("O coral claro do app (0xD9583F) some no branco? Em vez de chutar, escreva a conta da **WCAG 2**. Para cada canal (0 a 255), `s = v / 255`; linearize: `s <= 0.04045 ? s / 12.92 : pow((s + 0.055) / 1.055, 2.4)`. A **luminância** é `0.2126 R + 0.7152 G + 0.0722 B` (canais já linearizados). O **contraste** é `(clara + 0.05) / (escura + 0.05)`, não importa a ordem das cores. `passa` exige **4,5** para texto comum e **3** para texto grande e componentes.",
          "Does the app's light coral (0xD9583F) vanish on white? Instead of guessing, write the **WCAG 2** formula. For each channel (0 to 255), `s = v / 255`; linearise: `s <= 0.04045 ? s / 12.92 : pow((s + 0.055) / 1.055, 2.4)`. **Luminance** is `0.2126 R + 0.7152 G + 0.0722 B` (with linearised channels). **Contrast** is `(lighter + 0.05) / (darker + 0.05)`, whatever the order of the colours. `passa` requires **4.5** for normal text and **3** for large text and components."),
     COD_CONTRASTE_INI,
     [teste(L("Preto no branco: 21:1", "Black on white: 21:1"), "contraste(0x000000, 0xFFFFFF).toStringAsFixed(1)", "21.0"),
      teste(L("A ordem das cores não importa", "The order of the colours doesn't matter"), "contraste(0xFFFFFF, 0x000000).toStringAsFixed(1)", "21.0"),
      teste(L("Coral escuro do app no branco", "The app's dark coral on white"), "contraste(0xB8402A, 0xFFFFFF).toStringAsFixed(2)", "5.52"),
      teste(L("Coral claro no branco", "Light coral on white"), "contraste(0xD9583F, 0xFFFFFF).toStringAsFixed(2)", "3.88"),
      teste(L("Coral claro não serve para texto comum", "Light coral won't do for normal text"), "passa(0xD9583F, 0xFFFFFF)", "false"),
      teste(L("Mas serve para ícone ou texto grande", "But it will for an icon or large text"), "passa(0xD9583F, 0xFFFFFF, grande: true)", "true"),
      teste(L("O cinza #767676 passa raspando", "Grey #767676 just passes"), "passa(0x767676, 0xFFFFFF)", "true"),
      teste(L("O cinza #777777 já não passa", "Grey #777777 no longer passes"), "passa(0x777777, 0xFFFFFF)", "false")],
     COD_CONTRASTE_SOL,
     L("A soma simples erra porque o olho não percebe os canais por igual: o **verde** pesa 71%, o **azul** só 7%, e o brilho não é linear (daí a curva com expoente 2,4). Com a conta certa, o coral claro dá **3,88:1**: bom para um ícone ou um título grande, reprovado para texto comum. #767676 é o cinza mais claro que passa no branco (4,54:1); #777777 já cai para 4,48:1. Ferramentas de design fazem essa conta, e os testes do Flutter também (`textContrastGuideline`).",
       "The simple average is wrong because the eye doesn't perceive the channels equally: **green** weighs 71%, **blue** only 7%, and brightness isn't linear (hence the curve with the 2.4 exponent). With the right formula, the light coral gives **3.88:1**: fine for an icon or a large heading, failing for normal text. #767676 is the lightest grey that passes on white (4.54:1); #777777 already drops to 4.48:1. Design tools do this sum, and so do Flutter's tests (`textContrastGuideline`)."),
     [L("Escreva uma função local `double canal(int v)` dentro de `luminancia` e aplique a cada canal com o seu peso.", "Write a local function `double canal(int v)` inside `luminancia` and apply it to each channel with its weight."),
      L("Em `contraste`, use `max` e `min` de `dart:math` para pôr a mais clara em cima; em `passa`, `>= (grande ? 3.0 : 4.5)`.", "In `contraste`, use `max` and `min` from `dart:math` to put the lighter one on top; in `passa`, `>= (grande ? 3.0 : 4.5)`.")]),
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
      L("`Expanded(child: Text('Pão integral de fermentação natural', maxLines: 2, overflow: TextOverflow.ellipsis))`; a foto pode ir em `ExcludeSemantics(child: ...)`.", "`Expanded(child: Text('Pão integral de fermentação natural', maxLines: 2, overflow: TextOverflow.ellipsis))`; the picture can go in `ExcludeSemantics(child: ...)`.")])],
  escolha(L("No app do ônibus 110, o tempo de chegada aparece verde (chegando), amarelo ou vermelho (atrasado), sem texto. O que você muda?", "In the bus 110 app, the arrival time shows green (arriving), yellow or red (late), with no text. What do you change?"),
     [(L("Escrever \"chega em 3 min\" ou \"atrasado 10 min\", e deixar a cor só como um reforço para bater o olho", "Write \"arrives in 3 min\" or \"10 min late\", and keep colour only as reinforcement at a glance"), True, L("Isso: a informação vira palavra, que todo mundo e o leitor de tela entendem.", "Right: the information becomes words, which everyone and the screen reader understand.")),
      (L("Trocar verde e vermelho por azul e laranja, que os daltônicos distinguem melhor", "Swap green and red for blue and orange, which colour-blind people tell apart better"), False, L("Melhora para alguns daltônicos, mas cego e leitor de tela continuam sem nada.", "Better for some colour-blind people, but blind users and screen readers still get nothing.")),
      (L("Adicionar uma legenda das cores no rodapé da tela, explicando o que cada uma quer dizer", "Add a colour legend at the bottom of the screen, explaining what each one means"), False, L("Obriga a decorar e voltar à legenda; a cor continua carregando a informação.", "It forces people to memorise and check the legend; colour still carries the information."))],
     L("Mesma regra, outro serviço: **nunca só cor**. O texto é a informação; a cor ajuda a bater o olho.", "Same rule, different service: **never colour alone**. The text is the information; colour helps at a glance."),
     [L("Quem não vê a cor fica sabendo como?", "How do people who can't see the colour find out?"), L("Palavras servem a todos.", "Words serve everyone.")]),
  L("Dê **nome e papel** a tudo que se toca, **48 × 48 dp** de alvo, **4,5:1** para texto (3:1 para texto grande e ícones) e **nunca só cor**. Teste ouvindo o app com TalkBack e VoiceOver.", "Give everything you can touch a **name and role**, a **48 × 48 dp** target, **4.5:1** for text (3:1 for large text and icons) and **never colour alone**. Test by listening to the app with TalkBack and VoiceOver."),
  [escolha(L("Um IconButton sem tooltip, só com o ícone de lápis. O que o TalkBack diz?", "An IconButton with no tooltip, just a pencil icon. What does TalkBack say?"),
     [(L("Algo como \"botão\", sem dizer o que ele faz", "Something like \"button\", without saying what it does"), True, L("Isso: o papel existe, o nome não.", "Right: the role exists, the name doesn't.")),
      (L("\"Lápis\", lendo o nome do ícone Icons.edit em voz alta", "\"Pencil\", reading the name of the Icons.edit icon aloud"), False, L("O nome da constante do ícone não vira rótulo.", "The icon constant's name doesn't become a label.")),
      (L("Nada: o leitor de tela pula botões que não têm rótulo", "Nothing: the screen reader skips buttons without a label"), False, L("Ele para no botão, mas não sabe nomeá-lo.", "It stops on the button, but can't name it."))],
     L("Ícone sem rótulo = **\"botão\"**. tooltip resolve.", "Icon without a label = **\"button\"**. A tooltip fixes it."), [L("O papel vem do IconButton.", "The role comes from IconButton."), L("E o nome, de onde viria?", "And the name, where would it come from?")]),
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
     [{"tipo": "nao_existe", "filtro": {"w": "Container", "height": 48}, "rotulo": L("Nenhuma altura fixa em volta de texto.", "No fixed height around text.")},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2},
      {"tipo": "textos", "textos": ["Retirada às 7h30", "Mudar horário"]}],
     COD_RETIRADA_SOL,
     L("Sem a altura fixa, o cartão cresce com a letra. Numa Row, texto e botão disputam a mesma linha; com letra grande, quem perde é o texto. Uma **Column** com o texto em `Expanded` na primeira linha e o botão na segunda funciona em qualquer escala. Outra saída boa é `Wrap`, que joga o botão para baixo só quando não cabe.",
       "Without the fixed height, the card grows with the text. In a Row, text and button fight for the same line; with large text, the text loses. A **Column** with the text in `Expanded` on the first line and the button on the second works at any scale. Another good option is `Wrap`, which pushes the button down only when it doesn't fit."),
     [L("Troque o `Container(height: 48, ...)` por um `Padding` e a Row por uma Column com duas linhas.", "Swap the `Container(height: 48, ...)` for a `Padding` and the Row for a Column with two lines."),
      L("Primeira linha: `Row(children: [Icon(...), SizedBox(width: 8), Expanded(child: Text(...))])`; segunda: o `TextButton`.", "First line: `Row(children: [Icon(...), SizedBox(width: 8), Expanded(child: Text(...))])`; second: the `TextButton`.")]),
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
      (L("Inverter todas as fotos dos pães com um filtro de cor", "Invert all the bread photos with a colour filter"), False),
      (L("Desenhar só o tema claro, porque o escuro é enfeite", "Design only the light theme, because dark is decoration"), False)],
     L("Modo escuro é **outro tema completo**: cores vindas do `colorScheme` mudam sozinhas, as fixas não. Fotos ficam como são, e o contraste precisa ser medido de novo, porque cores que passam no claro podem falhar no escuro.", "Dark mode is **another full theme**: colours from the `colorScheme` change on their own, fixed ones don't. Photos stay as they are, and contrast must be measured again, because colours that pass in light can fail in dark."),
     [L("Cor fixa no código muda com o tema?", "Does a hard-coded colour change with the theme?"), L("São três as certas.", "Three are right.")]),
   escolha(L("O que este teste NÃO consegue garantir?", "What can this test NOT guarantee?"),
     [(L("Que todo alvo tocável do cartão tenha pelo menos 48 × 48 dp no Android", "That every tappable target in the card is at least 48 × 48 dp on Android"), False, L("Isso é exatamente o androidTapTargetGuideline.", "That's exactly androidTapTargetGuideline.")),
      (L("Que todo alvo tocável do cartão tenha um rótulo para o leitor de tela ler em voz alta", "That every tappable target in the card has a label for the screen reader to read aloud"), False, L("Isso é o labeledTapTargetGuideline.", "That's labeledTapTargetGuideline.")),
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
  [escolha(L("Para o cartão parar de quebrar com letra grande, o Pipo pôs `textScaler: TextScaler.noScaling` no MaterialApp. No celular dele, ficou perfeito. O que você diz?", "To stop the card breaking with large text, Pipo put `textScaler: TextScaler.noScaling` on MaterialApp. On his phone, it's perfect. What do you say?"),
     [(L("Que ele escondeu o problema: some a letra grande de quem mais precisa", "That he hid the problem: large text disappears for those who need it most"), True, L("Isso: some o layout quebrado, some junto quem não lê letra pequena.", "Right: the broken layout goes away, and so do people who can't read small text.")),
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

COD_MEUS_TESTES_INI = """class Horario {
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

/// Seus testes: devolva true só se `p` acertar todos os casos que você conferir.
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
   dart(L("Agora o papel se inverte: você escreve os **testes**. `meusTestes` recebe uma versão de `proximo` e devolve `true` só se ela acertar todos os casos que você conferir. O jogo vai passar a versão certa (tem que dar `true`) e quatro versões do Pipo, cada uma com um defeito diferente (cada uma tem que dar `false`). Pense nos casos de borda: lista fora de ordem, ônibus saindo exatamente agora, dia que acabou, dia sem ônibus. E lembre que uma versão com defeito pode **estourar** em vez de errar.",
          "Now the roles flip: you write the **tests**. `meusTestes` receives a version of `proximo` and returns `true` only if it gets every case you check right. The game will pass the correct version (must give `true`) and four of Pipo's versions, each with a different defect (each must give `false`). Think about edge cases: an unsorted list, a bus leaving exactly now, a day that's over, a day with no buses. And remember a defective version may **blow up** instead of getting it wrong."),
     COD_MEUS_TESTES_INI,
     [teste(L("Aceita a versão certa", "Accepts the correct version"), "meusTestes(proximo)", "true"),
      teste(L("Pega quem supõe a lista em ordem", "Catches the one assuming a sorted list"), "meusTestes((hs, agora) { for (final h in hs) { if (!h.saida.isBefore(agora)) return h; } return null; })", "false"),
      teste(L("Pega quem perde o ônibus saindo agora", "Catches the one missing the bus leaving now"), "meusTestes((hs, agora) { Horario? m; for (final h in hs) { if (!h.saida.isAfter(agora)) continue; if (m == null || h.saida.isBefore(m.saida)) m = h; } return m; })", "false"),
      teste(L("Pega quem devolve um ônibus que já foi", "Catches the one returning a bus that has gone"), "meusTestes((hs, agora) => proximo(hs, agora) ?? (hs.isEmpty ? null : hs.last))", "false"),
      teste(L("Pega quem estoura no dia sem ônibus", "Catches the one blowing up on a day with no buses"), "meusTestes((hs, agora) => hs.isEmpty ? throw StateError('vazia') : proximo(hs, agora))", "false")],
     COD_MEUS_TESTES_SOL,
     L("Um teste só do caso feliz aprova quase qualquer versão. Bons testes nascem dos **defeitos prováveis**: a ordem que se supôs, o `>` que devia ser `>=`, o fim da lista, a lista vazia. E o `try` faz o teste **reprovar** quem estoura, em vez de estourar junto. É assim que o Pipo teria pego o desconto do sábado: um teste com cupom, um sem, um com total zero.",
       "A happy-path-only test approves almost any version. Good tests come from **likely defects**: the assumed order, the `>` that should be `>=`, the end of the list, the empty list. And the `try` makes the test **fail** the version that blows up, instead of blowing up with it. That's how Pipo would have caught Saturday's discount: one test with a coupon, one without, one with a zero total."),
     [L("Monte uma lista fora de ordem (7h40, 7h10, 8h15) e confira quatro momentos: 7h00, 7h10 em ponto, 9h00 e uma lista vazia.", "Build an unsorted list (7:40, 7:10, 8:15) and check four moments: 7:00, 7:10 sharp, 9:00 and an empty list."),
      L("Cada conferência que falhar dá `return false;`; ponha tudo dentro de `try { ... } catch (e) { return false; }` e termine com `return true;`.", "Every check that fails does `return false;`; put everything inside `try { ... } catch (e) { return false; }` and end with `return true;`.")])],
  escolha(L("Perto da meia-noite, a agenda do posto mostra as vagas de amanhã como se fossem de hoje. Que teste você escreve primeiro?", "Near midnight, the health post's schedule shows tomorrow's slots as if they were today's. Which test do you write first?"),
     [(L("Um teste de unidade da função de datas, com um relógio injetado marcando 23h59 em ponto", "A unit test of the date function, with an injected clock set to exactly 23:59"), True, L("Isso: reproduz o defeito em milissegundos, sem esperar a meia-noite.", "Right: it reproduces the bug in milliseconds, without waiting for midnight.")),
      (L("Um teste de integração no aparelho real, agendado para rodar todo dia à meia-noite", "An integration test on a real device, scheduled to run every day at midnight"), False, L("Lento, depende do relógio de verdade e só falha uma vez por dia.", "Slow, depends on the real clock and only fails once a day.")),
      (L("Um teste golden da tela da agenda, para comparar a imagem das vagas antes e depois", "A golden test of the schedule screen, to compare the image of the slots before and after"), False, L("A imagem não diz qual data está errada nem por quê.", "The image doesn't say which date is wrong or why."))],
     L("Mesma pirâmide, outro defeito: o erro é de **lógica de datas**, então o teste é de **unidade**, com o **relógio como dependência** (um dublê de `DateTime.now`).", "Same pyramid, different defect: the error is in **date logic**, so the test is a **unit** test, with the **clock as a dependency** (a double for `DateTime.now`)."),
     [L("Onde mora o erro: na tela ou na conta da data?", "Where's the error: in the screen or in the date calculation?"), L("Como testar 23h59 sem esperar?", "How do you test 23:59 without waiting?")]),
  L("**Muitos** testes de unidade, **vários** de widget e **poucos** de integração. A tela recebe as dependências por **interface**, e o teste usa **dublês**. No teste de widget, depois de um toque vem **pump()**.", "**Many** unit tests, **several** widget tests and **few** integration tests. Screens receive dependencies through an **interface**, and tests use **doubles**. In a widget test, a tap is followed by **pump()**."),
  [escolha(L("O teste do botão Favoritar falha: depois de `await tester.tap(find.byIcon(Icons.favorite_border));`, a busca por `Icons.favorite` não acha nada. No celular, funciona. O que falta?", "The Favourite button test fails: after `await tester.tap(find.byIcon(Icons.favorite_border));`, searching for `Icons.favorite` finds nothing. On the phone, it works. What's missing?"),
     [(L("Um `await tester.pump();` depois do toque, para a tela refletir o setState", "An `await tester.pump();` after the tap, so the screen reflects setState"), True, L("Isso: no teste, o quadro seguinte só vem com pump.", "Right: in a test, the next frame only comes with pump.")),
      (L("Trocar `find.byIcon` por `find.text`, que acha widgets com mais segurança", "Swap `find.byIcon` for `find.text`, which finds widgets more reliably"), False, L("O ícone está certo; a tela é que ainda não foi redesenhada.", "The icon is right; the screen just hasn't been redrawn yet.")),
      (L("Rodar como teste de integração num aparelho, onde os quadros andam sozinhos", "Run it as an integration test on a device, where frames advance on their own"), False, L("Seria lento e caro para algo que um pump resolve.", "That would be slow and costly for something a pump fixes."))],
     L("setState agenda; **pump** desenha.", "setState schedules; **pump** draws."), [L("Quando a tela é redesenhada?", "When is the screen redrawn?"), L("No teste, quem manda no tempo?", "In a test, who controls time?")])],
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
          channel: stable
      - run: flutter pub get
      - run: dart format --output=none --set-exit-if-changed .
      - run: flutter analyze
      - run: flutter test --coverage
        continue-on-error: true
      - run: flutter build appbundle --release"""

M.append(missao("m12b", 12, L("Da oficina para a loja", "From the workshop to the store"), "koala",
  L("O app de serviços de Kora está pronto: padaria, farmácia e ônibus 110. A Koala junta a equipe: \"Daqui a pouco, quinhentas pessoas vão instalar isso. Uma versão quebrada não se desfaz: ela fica no celular delas até a próxima chegar. Então vamos publicar como quem sabe disso.\" O Pipo já tinha o dedo no botão \"Enviar para produção\".",
    "Kora's services app is ready: bakery, pharmacy and bus 110. Koala gathers the team: \"Soon, five hundred people will install this. A broken version can't be undone: it stays on their phones until the next one arrives. So let's publish like people who know that.\" Pipo already had his finger on the \"Send to production\" button."),
  L("Publicar é um processo com freios. A **versão** no pubspec tem nome e número de build (`version: 1.0.1+2`): o nome é para gente, o **build precisa subir a cada envio**. O pacote é um **App Bundle** assinado com a **chave de upload**; o Google guarda a chave de assinatura final (**Play App Signing**). Antes de todo mundo, **faixas**: teste interno, fechado, aberto, e **produção escalonada** (5%, 20%, 100%), que dá para **interromper**. Conta pessoal nova no Google Play só chega à produção depois de um **teste fechado com pelo menos 12 testadores por 14 dias seguidos**, e desde 31/08/2026 toda atualização precisa mirar o **Android 16 (targetSdk 36)**. No iOS: **certificado de distribuição** e **perfil de provisionamento**, arquivo no Xcode, **TestFlight** e a **revisão da Apple**; as dependências nativas migram do CocoaPods, que deixa de receber publicações em dezembro de 2026, para o **Swift Package Manager**. Um **CI** roda formatação, análise e testes em todo pull request e barra o que falhar. Ambientes separados com **flavors** e `--dart-define-from-file`. **Ofuscação** (`--obfuscate --split-debug-info`) exige **guardar os símbolos**, ou as falhas chegam ilegíveis. Depois, **monitorar** falhas e travamentos (ANR). E saber quando **nativo** (Kotlin com Compose, Swift com SwiftUI) é melhor que Flutter.",
    "Publishing is a process with brakes. The **version** in pubspec has a name and a build number (`version: 1.0.1+2`): the name is for people, the **build must go up with every upload**. The package is an **App Bundle** signed with the **upload key**; Google keeps the final signing key (**Play App Signing**). Before everyone, **tracks**: internal, closed and open testing, then **staged production** (5%, 20%, 100%), which can be **halted**. A new personal Google Play account only reaches production after a **closed test with at least 12 testers for 14 days in a row**, and since 31/08/2026 every update must target **Android 16 (targetSdk 36)**. On iOS: a **distribution certificate** and a **provisioning profile**, an Xcode archive, **TestFlight** and **Apple's review**; native dependencies move from CocoaPods, which stops taking new releases in December 2026, to **Swift Package Manager**. **CI** runs formatting, analysis and tests on every pull request and blocks whatever fails. Separate environments with **flavors** and `--dart-define-from-file`. **Obfuscation** (`--obfuscate --split-debug-info`) means **keeping the symbols**, or crash reports arrive unreadable. Afterwards, **monitor** crashes and freezes (ANRs). And know when **native** (Kotlin with Compose, Swift with SwiftUI) beats Flutter."),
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
     [L("`final partes = v.split('+');` dá o nome em `partes[0]` e o build em `int.parse(partes[1])`.", "`final partes = v.split('+');` gives the name in `partes[0]` and the build in `int.parse(partes[1])`."),
      L("Para o nome, `split('.').map(int.parse).toList()` e um laço que compara cada posição; a primeira diferença decide.", "For the name, `split('.').map(int.parse).toList()` and a loop comparing each position; the first difference decides.")]),
   linha(L("Na sexta, um teste quebrado passou pelo CI e o pacote foi gerado assim mesmo. Qual linha deixou isso acontecer?", "On Friday, a broken test got through CI and the package was built anyway. Which line let that happen?"),
     COD_CI, 18,
     L("`continue-on-error: true` transforma a falha dos testes em aviso: o passo fica amarelo e o trabalho segue até o build. Tire a linha; se um teste é instável, conserte o teste em vez de calar a suíte inteira. E marque esse trabalho como **obrigatório** na proteção da branch main, para nenhum PR entrar vermelho.",
       "`continue-on-error: true` turns test failures into a warning: the step goes yellow and the job carries on to the build. Remove the line; if a test is flaky, fix the test instead of silencing the whole suite. And mark this job as **required** in the main branch protection, so no PR merges red."),
     [L("Procure algo que mude o que acontece quando um passo falha.", "Look for something that changes what happens when a step fails."), L("Está logo abaixo do passo dos testes.", "It's right below the test step.")],
     porques={17: L("Rodar os testes com cobertura está certo; o problema é o que acontece quando eles falham.", "Running the tests with coverage is fine; the problem is what happens when they fail."),
              15: L("Conferir a formatação é bom e barra o PR quando falha, como deve.", "Checking formatting is good and blocks the PR when it fails, as it should."),
              19: L("O build só deveria rodar com tudo verde; quem o deixou rodar foi outra linha.", "The build should only run with everything green; a different line let it run.")},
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
     [L("O erro fala de perfil, não de chave.", "The error mentions a profile, not a key."), L("O que liga um app a um certificado na Apple?", "What ties an app to a certificate at Apple?")])],
  escolha(L("Agora é a primeira versão para iPhone. Qual caminho você segue?", "Now it's the first iPhone version. Which path do you follow?"),
     [(L("Gerar um arquivo com `flutter build` e mandar o instalador direto aos moradores pelo WhatsApp", "Build a file with `flutter build` and send the installer straight to the residents over WhatsApp"), False, L("O iPhone não instala apps fora da loja assim; e ninguém revisou nada.", "iPhones don't install apps from outside the store like that; and nobody reviewed anything.")),
      (L("Arquivar e enviar ao App Store Connect, testar pelo TestFlight e só então pedir a revisão", "Archive and upload to App Store Connect, test through TestFlight and only then request review"), True, L("Isso: os mesmos degraus, com as ferramentas da Apple.", "Right: the same steps, with Apple's tools.")),
      (L("Mandar direto para a revisão da Apple, que testa o app inteiro no lugar da equipe", "Send it straight to Apple's review, which tests the whole app in the team's place"), False, L("A revisão confere regras da loja, não os fluxos da padaria.", "Review checks store rules, not the bakery's flows."))],
     L("Mesma lógica de degraus, outra loja: **TestFlight** faz o papel das faixas de teste, e a **revisão da Apple** vem depois de a equipe ter testado, não no lugar disso.", "Same step-by-step logic, different store: **TestFlight** plays the role of the testing tracks, and **Apple's review** comes after the team has tested, not instead of it."),
     [L("Onde ficam os testadores no mundo da Apple?", "Where do testers live in Apple's world?"), L("A revisão da Apple testa seus fluxos?", "Does Apple's review test your flows?")]),
  L("**Build maior** a cada envio, **chave de upload** no Android, **certificado e perfil** no iOS, **CI** que barra o que falha, **faixas** (12 testadores por 14 dias em conta nova) e **produção escalonada**. **targetSdk** em dia e dependências no **Swift Package Manager**.", "A **higher build** on every upload, the **upload key** on Android, **certificate and profile** on iOS, **CI** that blocks failures, **tracks** (12 testers for 14 days on a new account) and **staged production**. An up-to-date **targetSdk** and dependencies on **Swift Package Manager**."),
  [escolha(L("Com 5% da vila na 2.0 da padaria, os travamentos (ANR) sobem de 0,2% para 0,9%. O que o lançamento escalonado garantiu?", "With 5% of the village on the bakery's 2.0, freezes (ANRs) rise from 0.2% to 0.9%. What did the staged rollout guarantee?"),
     [(L("Que o defeito chegou a poucos, e dá para interromper antes dos outros 95%", "That the defect reached few people, and you can halt before the other 95%"), True, L("Isso: errar para poucos e parar a tempo.", "Right: fail for few and stop in time.")),
      (L("Que os 5% voltam sozinhos para a versão anterior quando os números pioram", "That the 5% roll back to the previous version on their own when the numbers get worse"), False, L("Quem já atualizou fica na 2.0; voltar exige uma versão nova com build maior.", "Whoever updated stays on 2.0; going back needs a new version with a higher build.")),
      (L("Que a revisão da loja olhe de novo a versão antes de passar dos 5%", "That the store's review looks at the version again before it goes past 5%"), False, L("A revisão acontece uma vez, antes de qualquer porcentagem.", "Review happens once, before any percentage."))],
     L("Escalonar = **errar para poucos** e **interromper** a tempo.", "Staging = **failing for few** and **halting** in time."), [L("Quantas pessoas viram o defeito?", "How many people saw the defect?"), L("Quem já atualizou volta sozinho?", "Do people who updated go back on their own?")]),
   escolha(L("Em setembro de 2026, a Play Console recusa a atualização da padaria com o aviso \"targetSdkVersion 35\". O que você faz?", "In September 2026, the Play Console rejects the bakery update with the warning \"targetSdkVersion 35\". What do you do?"),
     [(L("Subir o targetSdk para 36 e testar as novidades do Android 16", "Raise targetSdk to 36 and test Android 16's changes"), True, L("Isso: desde 31/08/2026, atualizações precisam mirar o Android 16.", "Right: since 31/08/2026, updates must target Android 16.")),
      (L("Baixar o minSdk, para o app voltar a aceitar os aparelhos antigos", "Lower minSdk, so the app accepts older devices again"), False, L("minSdk é o mais antigo que instala; a exigência é sobre o alvo.", "minSdk is the oldest that installs; the requirement is about the target.")),
      (L("Publicar como app novo, com outro pacote, que tem mais prazo", "Publish as a new app, with another package, which gets more time"), False, L("App novo tem a mesma exigência, e as pessoas perderiam as atualizações.", "A new app has the same requirement, and people would lose their updates."))],
     L("O **targetSdk** diz para qual Android o app foi testado, e o Google Play sobe a exigência todo ano. Subir = **testar as mudanças** daquela versão.", "**targetSdk** says which Android the app was tested for, and Google Play raises the bar every year. Raising it = **testing that version's changes**."),
     [L("Qual dos dois números a mensagem cita?", "Which of the two numbers does the message mention?"), L("App novo escapa da regra?", "Does a new app escape the rule?")]),
   escolha(L("O build do iPhone avisa que um plugin de mapas, parado há dois anos, só tem Podspec, sem Package.swift. O que você faz?", "The iPhone build warns that a maps plugin, abandoned for two years, only has a Podspec, no Package.swift. What do you do?"),
     [(L("Copiar o Podspec para dentro do projeto e seguir usando o CocoaPods", "Copy the Podspec into the project and keep using CocoaPods"), False, L("O CocoaPods deixa de receber publicações em dezembro de 2026; ficar nele só adia o problema.", "CocoaPods stops taking new releases in December 2026; staying only postpones the problem.")),
      (L("Trocar por um plugin mantido que suporte o Swift Package Manager", "Swap it for a maintained plugin that supports Swift Package Manager"), True, L("Isso: dependência viva e no gerenciador que o ecossistema adotou.", "Right: a living dependency, on the manager the ecosystem adopted.")),
      (L("Tirar o iPhone do app até o autor do plugin voltar a publicar versões", "Drop iPhone from the app until the plugin's author publishes new versions"), False, L("Parar uma plataforma inteira por uma dependência é custo demais.", "Stopping a whole platform over one dependency costs far too much."))],
     L("Dependência nativa parada é risco. O caminho é o **Swift Package Manager**, que o Flutter já usa no iOS.", "An abandoned native dependency is a risk. The way forward is **Swift Package Manager**, which Flutter already uses on iOS."),
     [L("O que acontece com o CocoaPods em dezembro de 2026?", "What happens to CocoaPods in December 2026?"), L("Plugin parado vai se consertar sozinho?", "Will an abandoned plugin fix itself?")])],
  resumo=L("O app de serviços de Kora está pronto, e o Pipo quer mandar direto para produção, para todo mundo.", "Kora's services app is ready, and Pipo wants to send it straight to production, for everyone.")))

COD_ATUALIZA_INI = """enum Atualizacao { nenhuma, sugerir, obrigar }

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

Future<Atualizacao> verificar(ConfigRemota cfg, String instalada,
    {Duration limite = const Duration(seconds: 3)}) async {
  final m = await cfg.buscar();
  if (compararNomes(instalada, m['versao_minima'] as String) < 0) return Atualizacao.obrigar;
  return Atualizacao.sugerir;
}

// ---- dublê usado pelos testes (não precisa mexer) ----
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

M.append(missao("m12c", 12, L("O lançamento que precisou de freio", "The release that needed brakes"), "lurdes",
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
      (L("Seguir para 100%, já que 98,6% das sessões da versão nova não tiveram falha", "Carry on to 100%, since 98.6% of the new version's sessions had no crash"), False, L("1,4% é o triplo da versão anterior e passa do limite de \"mau comportamento\" do Google Play.", "1.4% is triple the previous version and above Google Play's \"bad behaviour\" threshold."))],
     L("O escalonamento existe para isso: **interromper** quando os números pioram (o Google Play deixa interromper e, depois, retomar). Quem já atualizou continua na versão nova. Não há \"desfazer\" na loja: a correção é **outra versão**, com **build maior**.", "Staged rollout exists for exactly this: **halt** when the numbers get worse (Google Play lets you halt and, later, resume). People who already updated stay on the new version. There's no \"undo\" in the store: the fix is **another version**, with a **higher build**."),
     [L("Compare com a versão anterior, não com zero.", "Compare with the previous version, not with zero."), L("Dá para reenviar um build antigo?", "Can you re-upload an old build?")],
     contexto=tabela([L("Versão", "Version"), L("Falhas percebidas", "User-perceived crashes"), L("Travamentos (ANR)", "Freezes (ANR)")],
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
     [L("Embrulhe `await cfg.buscar().timeout(limite)` num `try`, devolvendo `Atualizacao.nenhuma` no `catch`.", "Wrap `await cfg.buscar().timeout(limite)` in a `try`, returning `Atualizacao.nenhuma` in the `catch`."),
      L("Leia `final minima = m['versao_minima'];` e só compare se `minima is String`; depois o mesmo para a recomendada.", "Read `final minima = m['versao_minima'];` and only compare if `minima is String`; then the same for the recommended one.")]),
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
     [L("Tire a Row com o IconButton; deixe o FilledButton sozinho, com o texto curto \"Atualizar agora\".", "Remove the Row with the IconButton; leave the FilledButton alone, with the short text \"Atualizar agora\"."),
      L("Troque o `Center` por `SingleChildScrollView(padding: ..., child: Column(...))` e acrescente um `Text` que fale do servidor da vila.", "Swap the `Center` for `SingleChildScrollView(padding: ..., child: Column(...))` and add a `Text` that mentions the village server.")]),
   escolha(L("A 1.5.0 ficou 15 MB maior que a 1.4.0. Como você descobre o que engordou?", "1.5.0 is 15 MB bigger than 1.4.0. How do you find out what grew?"),
     [(L("Ligar a ofuscação, que encolhe o código e costuma resolver esse tipo de aumento", "Turn on obfuscation, which shrinks the code and usually fixes this kind of growth"), False, L("A ofuscação tira pouco, e não diz de onde veio o aumento.", "Obfuscation removes little, and doesn't say where the growth came from.")),
      (L("Gerar com `--analyze-size` para uma arquitetura e abrir o relatório no DevTools, parte por parte", "Build with `--analyze-size` for one architecture and open the report in DevTools, part by part"), True, L("Isso: o relatório mostra quanto pesa cada pacote, fonte e imagem.", "Right: the report shows how much each package, font and image weighs.")),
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
     [(L("Forçar a atualização de todo mundo pela configuração remota, mesmo sem uma versão corrigida publicada", "Force everyone to update through the remote config, even with no fixed version published yet"), False, L("Forçar para qual versão? Nenhuma corrige ainda; seria trancar a vila fora do app.", "Force to which version? None fixes it yet; it would lock the village out of the app.")),
      (L("Esperar a revisão sem mexer em nada, porque qualquer mudança remota exige uma versão nova na loja", "Wait for review without touching anything, because any remote change needs a new store version"), False, L("Configuração remota existe justamente para mudar comportamento sem versão nova.", "Remote config exists precisely to change behaviour without a new version.")),
      (L("Desligar a tela do ônibus pela configuração remota, com um aviso honesto, até a correção chegar à loja", "Switch off the bus screen through the remote config, with an honest notice, until the fix reaches the store"), True, L("Isso: a chave de desligar tira o dado errado do ar em minutos, e o resto do app segue.", "Right: the kill switch takes the wrong data off air in minutes, and the rest of the app carries on."))],
     L("Mesma configuração remota, outro uso: a **chave de desligar**. Dado errado sobre ônibus é pior que nenhum dado; desligar o recurso, com aviso honesto, compra o tempo da revisão.", "Same remote config, another use: the **kill switch**. Wrong bus data is worse than none; switching the feature off, with an honest notice, buys the time review takes."),
     [L("Existe versão corrigida para onde forçar?", "Is there a fixed version to force people to?"), L("O que dá para mudar sem passar pela loja?", "What can you change without going through the store?")]),
  L("No lançamento: **pause** quando os números pioram e corrija com **versão nova**; **envie os símbolos** antes de qualquer limpeza; procure o defeito nas **costuras** (permissão + ciclo de vida) e cubra com **teste**; **atualização forçada** e **chave de desligar** por configuração remota, com **padrão seguro** sem rede; e **meça** o tamanho antes de cortar.", "At release: **halt** when the numbers get worse and fix with a **new version**; **upload the symbols** before any clean-up; look for the defect at the **seams** (permission + lifecycle) and cover it with a **test**; **forced update** and **kill switch** through remote config, with a **safe default** offline; and **measure** size before cutting."),
  [escolha(L("Por que guardar a pasta de `--split-debug-info` de cada versão?", "Why keep the `--split-debug-info` folder for each version?"),
     [(L("Sem ela, as pilhas de falha da versão ofuscada ficam ilegíveis", "Without it, the obfuscated version's crash stacks are unreadable"), True, L("Isso: os símbolos traduzem os endereços.", "Right: the symbols translate the addresses.")),
      (L("A loja exige essa pasta junto com o App Bundle no momento do envio", "The store requires that folder alongside the App Bundle at upload time"), False, L("A loja não pede; quem precisa é você, ao ler falhas.", "The store doesn't ask for it; you need it, when reading crashes.")),
      (L("Ela guarda a chave de upload que assina as próximas versões", "It holds the upload key that signs the next versions"), False, L("A chave fica no keystore, em outro lugar seguro.", "The key lives in the keystore, somewhere else safe."))],
     L("Ofuscou? **Guarde os símbolos** daquela versão.", "Obfuscated? **Keep that version's symbols**."), [L("O que a ofuscação embaralha?", "What does obfuscation scramble?"), L("O que traduz de volta?", "What translates it back?")]),
   escolha(L("Na configuração remota, alguém digitou `versao_minima: 9.0.0` por engano. O que o seu `verificar` faz com quem está na 1.5.0?", "In the remote config, someone typed `versao_minima: 9.0.0` by mistake. What does your `verificar` do to people on 1.5.0?"),
     [(L("Obriga todos a atualizar para uma versão inexistente, trancando a vila fora do app", "Forces everyone to update to a version that doesn't exist, locking the village out"), True, L("Isso: a regra está certa, o dado não. Por isso mudança na configuração remota merece revisão e liberação aos poucos.", "Right: the rule is right, the data isn't. That's why remote config changes deserve review and a gradual rollout.")),
      (L("Ignora o valor, porque o timeout e o padrão seguro protegem contra números grandes", "Ignores the value, because the timeout and the safe default protect against large numbers"), False, L("O padrão seguro cobre falta de resposta, não resposta errada.", "The safe default covers no answer, not a wrong answer.")),
      (L("Mostra a sugestão de atualizar, porque a versão mínima só vale para quem está na 1.3", "Shows the update suggestion, because the minimum version only applies to people on 1.3"), False, L("1.5.0 < 9.0.0: a regra da mínima obriga.", "1.5.0 < 9.0.0: the minimum rule forces it."))],
     L("Configuração remota é **código sem compilador**: revise, libere aos poucos e tenha como voltar.", "Remote config is **code without a compiler**: review it, roll it out gradually and keep a way back."),
     [L("1.5.0 é menor que 9.0.0?", "Is 1.5.0 lower than 9.0.0?"), L("O padrão seguro vale para quê?", "What does the safe default cover?")])],
  resumo=L("A versão 1.5.0 fecha ao pedir notificação, chega ilegível ao painel, engordou 15 MB, e a API antiga vai desligar.", "Version 1.5.0 crashes when asking for notifications, reaches the dashboard unreadable, grew 15 MB, and the old API is about to switch off."), desafio=True))
