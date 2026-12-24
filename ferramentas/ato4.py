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
   ordenar(L("Ponha o fluxo bom da câmera em ordem.", "Put the good camera flow in order."),
     [L("A pessoa toca em **Enviar receita**", "The person taps **Send prescription**"),
      L("O app lê `Permission.camera.status`, sem mostrar nada", "The app reads `Permission.camera.status`, showing nothing"),
      L("Se ainda não pediu, mostra a própria explicação: para que serve e para onde vai a foto", "If it hasn't asked yet, it shows its own explanation: what it's for and where the photo goes"),
      L("Chama `request()` e o sistema mostra a caixa", "It calls `request()` and the system shows the dialog"),
      L("Concedida: abre a câmera. Negada: oferece a galeria pelo seletor do sistema", "Granted: opens the camera. Denied: offers the gallery through the system picker")],
     L("Primeiro o **gesto** que dá sentido ao pedido, depois a **leitura silenciosa** do status, a **explicação** do app, a **caixa do sistema** e, por fim, os dois caminhos de saída.", "First the **gesture** that gives the request meaning, then the **silent read** of the status, the app's **explanation**, the **system dialog** and, finally, the two ways out."),
     [L("Nada acontece antes do toque da pessoa.", "Nothing happens before the person's tap."), L("A explicação vem antes da caixa, nunca depois.", "The explanation comes before the dialog, never after.")]),
   escolha(L("A Apple recusou a versão da farmácia citando a diretriz 5.1.1. O que está errado no Info.plist?", "Apple rejected the pharmacy version citing guideline 5.1.1. What's wrong in the Info.plist?"),
     [(L("A frase não diz para que a câmera serve nem o que acontece com a foto", "The sentence doesn't say what the camera is for or what happens to the photo"), True, L("Isso: a Apple exige um propósito claro, como \"Usamos a câmera para fotografar sua receita e enviá-la só à farmácia\".", "Right: Apple requires a clear purpose, such as \"We use the camera to photograph your prescription and send it only to the pharmacy\".")),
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
  [escolha(L("O que `status.isPermanentlyDenied` quer dizer no Android?", "What does `status.isPermanentlyDenied` mean on Android?"),
     [(L("A pessoa recusou de um jeito que o sistema não mostra mais a caixa", "The person refused in a way that the system no longer shows the dialog"), True, L("Isso: só os Ajustes reabrem.", "Right: only Settings can reopen it.")),
      (L("O aparelho não tem câmera traseira, então o pedido nunca vai funcionar", "The device has no rear camera, so the request will never work at all"), False, L("Falta de hardware é outra situação; aqui a pessoa decidiu.", "Missing hardware is another situation; here the person decided.")),
      (L("A permissão foi esquecida no manifesto e o sistema bloqueou o app", "The permission was left out of the manifest and the system blocked the app"), False, L("Sem declarar no manifesto, o pedido nem chega a mostrar a caixa; é outro erro.", "Without declaring in the manifest, the request never shows a dialog; that's a different bug."))],
     L("Negada permanentemente = **a caixa não volta**. O app explica e oferece os Ajustes.", "Permanently denied = **the dialog won't come back**. The app explains and offers Settings."),
     [L("Pense em quem tomou a decisão.", "Think about who made the decision."), L("O que muda dali em diante?", "What changes from then on?")])],
  resumo=L("O app da farmácia pede tudo na abertura, e depois de duas recusas o botão Enviar receita fica mudo.", "The pharmacy app asks for everything on launch, and after two refusals the Send prescription button goes silent.")))

COD_APAGAR = """Future<void> apagarConta(BuildContext context) async {
  await api.apagarConta(sessao.usuarioId);
  await cofre.deleteAll();
  await banco.limparTudo();
  await prefs.clear();
  await analytics.setUserId(sessao.usuarioId);
  if (!context.mounted) return;
  context.go('/boas-vindas');
}"""

COD_PICKER = """final picker = ImagePicker();
final XFile? foto = await picker.pickImage(
  source: ImageSource.gallery,
  maxWidth: 1600,
  imageQuality: 80,
);"""

M.append(missao("m10b", 10, L("O que o app não precisa saber", "What the app doesn't need to know"), "lurdes",
  L("A Dona Lurdes chega na oficina com o celular na mão e a letra no máximo: \"Por que o app da padaria quer saber onde eu estou o dia inteiro, quem são meus contatos e a data do meu aniversário? Eu só quero encomendar pão!\" O Pipo abre o código e descobre que metade desses pedidos nem é dele: vem de um pacote de \"engajamento\" que ele instalou.",
    "Dona Lurdes arrives at the workshop with her phone in hand and the text at maximum size: \"Why does the bakery app want to know where I am all day, who my contacts are and my birthday? I just want to order bread!\" Pipo opens the code and finds half of those requests aren't even his: they come from an \"engagement\" package he installed."),
  L("Privacidade é decisão de projeto, não texto jurídico no rodapé. A **LGPD** pede **finalidade** (para que serve cada dado), **necessidade** (o mínimo para essa finalidade) e uma **base legal** (por exemplo, executar o serviço pedido, ou **consentimento** livre e revogável para o que é extra). Na prática: o **seletor de fotos do sistema** entrega só a foto escolhida, sem permissão nenhuma; **localização aproximada** basta para \"perto de mim\"; tudo o que os **SDKs de terceiros** coletam entra na sua conta, no formulário **Data safety** do Google Play e nos **rótulos de privacidade** e no **manifesto de privacidade** da App Store; e quem cria conta no app precisa conseguir **apagar a conta dentro do app**.",
    "Privacy is a design decision, not legal text in the footer. Brazil's **LGPD** (like the GDPR) asks for **purpose** (what each piece of data is for), **necessity** (the minimum for that purpose) and a **legal basis** (for example, delivering the requested service, or free, revocable **consent** for anything extra). In practice: the **system photo picker** returns only the chosen photo, with no permission at all; **approximate location** is enough for \"near me\"; everything **third-party SDKs** collect counts as yours, in Google Play's **Data safety** form and in the App Store's **privacy labels** and **privacy manifest**; and anyone who creates an account in the app must be able to **delete it inside the app**."),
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
      (L("E-mail para mandar promoções da semana", "Email to send weekly offers"), "consent"),
      (L("Identificador de publicidade para anúncios personalizados", "Advertising ID for personalised ads"), "consent"),
      (L("CPF para comprar pão no balcão", "Tax ID number to buy bread at the counter"), "nao"),
      (L("Histórico de localização em segundo plano, \"para melhorar o app\"", "Background location history, \"to improve the app\""), "nao")],
     L("O que **entrega o serviço pedido** tem base no próprio serviço. O que é **extra** (marketing, anúncios) pede **consentimento** separado e revogável. E o que **não serve a finalidade nenhuma** declarada, como CPF para pão ou rastreio \"para melhorar\", simplesmente não se coleta.", "What **delivers the requested service** rests on the service itself. What's **extra** (marketing, ads) needs separate, revocable **consent**. And what **serves no declared purpose**, like a tax ID for bread or tracking \"to improve things\", simply isn't collected."),
     [L("Pergunte: a pessoa pediu algo que depende disso?", "Ask: did the person request something that depends on it?"), L("\"Para melhorar o app\" não é finalidade concreta.", "\"To improve the app\" isn't a concrete purpose.")]),
   escolha(L("O app usa um SDK de mapas e um de análise de uso. O que vai no formulário Data safety do Google Play?", "The app uses a maps SDK and a usage-analytics SDK. What goes in Google Play's Data safety form?"),
     [(L("Também tudo o que esses SDKs coletam e enviam, mesmo que seu código nunca toque nesses dados", "Also everything those SDKs collect and send, even if your code never touches that data"), True, L("Isso: para a loja e para a lei, o app é responsável por tudo que roda dentro dele.", "Right: for the store and the law, the app is responsible for everything running inside it.")),
      (L("Só os dados que o seu próprio código envia para o servidor da padaria, que é o que você controla", "Only the data your own code sends to the bakery's server, which is the part you control"), False, L("Os SDKs rodam no seu app, com o seu nome na loja: a coleta deles é declarada por você.", "The SDKs run in your app, under your name in the store: their collection is declared by you.")),
      (L("Nada sobre os SDKs, porque cada empresa declara os dados dela no próprio site", "Nothing about the SDKs, because each company declares its data on its own website"), False, L("A pessoa que instala vê só a sua ficha na loja; ela precisa estar completa.", "The person installing only sees your store listing; it must be complete."))],
     L("SDK de terceiro **é o seu app coletando**. Antes de instalar um pacote, leia o que ele coleta; na App Store, SDKs comuns trazem um **manifesto de privacidade** (PrivacyInfo.xcprivacy) que entra na conta do app.", "A third-party SDK **is your app collecting**. Before installing a package, read what it collects; on the App Store, common SDKs ship a **privacy manifest** (PrivacyInfo.xcprivacy) that counts towards the app."),
     [L("Em nome de quem o app aparece na loja?", "Under whose name does the app appear in the store?"), L("Quem a Dona Lurdes vai culpar?", "Who will Dona Lurdes blame?")]),
   escolha(L("Para mostrar \"padarias no seu bairro\", que permissão o app declara no Android?", "To show \"bakeries in your area\", which permission does the app declare on Android?"),
     [(L("`ACCESS_FINE_LOCATION`, para a lista sair na ordem exata de distância", "`ACCESS_FINE_LOCATION`, so the list comes out in exact order of distance"), False, L("Ordem exata entre padarias a 300 m e 400 m não muda a escolha de ninguém.", "Exact order between bakeries 300 m and 400 m away changes nobody's choice.")),
      (L("`ACCESS_COARSE_LOCATION`, que dá uma área de cerca de 3 km² e basta", "`ACCESS_COARSE_LOCATION`, which gives an area of about 3 km² and is enough"), True, L("Isso: aproximada resolve \"no seu bairro\" e expõe muito menos.", "Right: approximate solves \"in your area\" and exposes far less.")),
      (L("`ACCESS_BACKGROUND_LOCATION`, para a lista já estar pronta quando abrir", "`ACCESS_BACKGROUND_LOCATION`, so the list is already ready when the app opens"), False, L("Segundo plano é o acesso mais sensível e não ajuda em nada aqui.", "Background is the most sensitive access and doesn't help at all here."))],
     L("A **aproximada** mostra o bairro sem revelar a casa. Desde o Android 12, mesmo quem pede a precisa pode receber só a aproximada; o app tem que funcionar bem com ela.", "**Approximate** shows the area without revealing the house. Since Android 12, even apps asking for precise can be granted only approximate; the app must work well with it."),
     [L("\"No seu bairro\" precisa de que precisão?", "\"In your area\" needs what precision?"), L("Qual delas expõe menos?", "Which one exposes the least?")]),
   linha(L("A pessoa tocou em \"Apagar minha conta\". Qual linha contradiz o pedido dela?", "The person tapped \"Delete my account\". Which line contradicts their request?"),
     COD_APAGAR, 6,
     L("Logo depois de apagar tudo, a linha 6 **identifica a pessoa de novo** no serviço de análise. O certo é o contrário: `analytics.resetAnalyticsData()` (ou equivalente) e pedir ao serviço que apague o histórico ligado àquele id.", "Right after deleting everything, line 6 **identifies the person again** in the analytics service. The right move is the opposite: `analytics.resetAnalyticsData()` (or equivalent) and asking the service to delete the history tied to that id."),
     [L("Procure uma linha que volta a ligar a pessoa a algo.", "Look for a line that ties the person to something again."), L("Quem mais guarda dados dela além do seu servidor?", "Who else keeps their data besides your server?")],
     porques={2: L("Apagar no servidor é o principal: está certo.", "Deleting on the server is the main thing: it's correct."),
              5: L("Limpar as preferências do aparelho está certo.", "Clearing the device preferences is correct."),
              7: L("Conferir mounted depois de vários await é o certo antes de navegar.", "Checking mounted after several awaits is right before navigating.")})],
  escolha(L("O posto de saúde quer usar um SDK gratuito de \"engajamento\" que lê a lista de apps instalados no aparelho. O que você recomenda?", "The health post wants to use a free \"engagement\" SDK that reads the list of apps installed on the device. What do you recommend?"),
     [(L("Instalar e declarar tudo no Data safety, já que a declaração honesta resolve o problema", "Install it and declare everything in Data safety, since an honest declaration solves the problem"), False, L("Declarar não torna necessário: a lista de apps revela saúde, religião e finanças sem servir à vacinação.", "Declaring doesn't make it necessary: the app list reveals health, religion and finances without serving vaccination.")),
      (L("Instalar, mas pedir consentimento numa caixa na abertura, com o botão Aceitar em destaque e letra grande", "Install it, but ask for consent in a launch dialog, with the Accept button highlighted in large text"), False, L("Consentimento empurrado na abertura não é livre, e o dado continua sem finalidade.", "Consent pushed at launch isn't free, and the data still has no purpose.")),
      (L("Não usar: o SDK coleta algo sem relação com vacinas, e o Google Play restringe essa leitura", "Don't use it: the SDK collects something unrelated to vaccines, and Google Play restricts that read"), True, L("Isso: sem finalidade, não há base; e a loja limita a consulta de apps instalados a casos justificados.", "Right: no purpose, no basis; and the store limits querying installed apps to justified cases."))],
     L("Gratuito para quem? Um SDK que coleta **além da finalidade** do app é custo para a pessoa e risco para o posto. Minimização vale para o que você escreve **e para o que você instala**.", "Free for whom? An SDK that collects **beyond the app's purpose** costs the person and endangers the health post. Minimisation applies to what you write **and to what you install**."),
     [L("Que finalidade do app de vacinas depende da lista de apps?", "Which purpose of the vaccine app depends on the app list?"), L("Declarar algo o torna necessário?", "Does declaring something make it necessary?")]),
  L("Cada dado precisa de **finalidade**, **necessidade** e **base legal**. Prefira o **seletor do sistema** e a **localização aproximada**, responda pelos **SDKs** que instala e deixe **apagar a conta** dentro do app.", "Every piece of data needs a **purpose**, **necessity** and a **legal basis**. Prefer the **system picker** and **approximate location**, answer for the **SDKs** you install and let people **delete their account** inside the app."),
  [escolha(L("Por que o seletor de fotos do sistema é melhor que pedir acesso à galeria?", "Why is the system photo picker better than asking for gallery access?"),
     [(L("Entrega ao app só as fotos escolhidas, sem pedir permissão", "It hands the app only the chosen photos, without asking permission"), True, L("Isso: o mínimo, sem caixa de permissão.", "Right: the minimum, with no permission dialog.")),
      (L("Comprime as fotos sozinho e assim economiza a rede da vila", "It compresses photos on its own and so saves the village's data"), False, L("A compressão é outro ajuste; a vantagem aqui é de privacidade.", "Compression is a separate setting; the advantage here is privacy.")),
      (L("Só funciona com contas logadas, o que deixa o envio mais seguro", "It only works with signed-in accounts, which makes uploading safer"), False, L("O seletor não depende de conta nenhuma.", "The picker doesn't depend on any account."))],
     L("Seletor do sistema = **só o escolhido**, sem permissão.", "System picker = **only what was chosen**, no permission."), [L("Quem vê a galeria inteira?", "Who sees the whole gallery?"), L("Há caixa de permissão?", "Is there a permission dialog?")])],
  resumo=L("O app da padaria pede localização, contatos e aniversário para vender pão, e parte disso vem de um pacote de terceiros.", "The bakery app asks for location, contacts and birthday to sell bread, and part of it comes from a third-party package.")))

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

M.append(missao("m11a", 11, L("Um app para quem não enxerga a tela", "An app for people who can't see the screen"), "pipo",
  L("O Seu Anselmo, que perdeu a visão há anos, encomenda pão pelo telefone fixo. A filha instalou o app da padaria com o **TalkBack** ligado. Ele desliza o dedo pelo cartão do pão integral e ouve: \"pão integral... doze e cinquenta... botão\". Botão de quê? Ele toca, nada acontece; o botão é tão pequeno que o dedo caiu do lado. O Pipo jura que o app \"funciona\".",
    "Seu Anselmo, who lost his sight years ago, orders bread by landline. His daughter installed the bakery app with **TalkBack** on. He slides his finger over the wholegrain loaf card and hears: \"wholegrain loaf... twelve fifty... button\". A button for what? He taps, nothing happens; the button is so small his finger landed beside it. Pipo swears the app \"works\"."),
  L("O Flutter monta, ao lado da árvore de widgets, uma **árvore de semântica**: é ela que o **TalkBack** (Android) e o **VoiceOver** (iOS) leem. Widgets do Material já vêm com nome, papel (botão, campo) e estado; um **ícone solto** não diz nada, então precisa de **tooltip**, **semanticLabel** ou um **Semantics** com rótulo. **MergeSemantics** junta pedaços numa leitura só; **ExcludeSemantics** esconde o que é só decoração. Além do leitor de tela: **alvo de toque** de pelo menos **48 × 48 dp** (o Material e o Android pedem 48; a Apple, 44 pt), **contraste** de **4,5:1** para texto comum e **3:1** para texto grande e para ícones e bordas, e **nunca depender só de cor**.",
    "Next to the widget tree, Flutter builds a **semantics tree**: that's what **TalkBack** (Android) and **VoiceOver** (iOS) read. Material widgets come with a name, role (button, field) and state; a **bare icon** says nothing, so it needs a **tooltip**, a **semanticLabel** or a **Semantics** with a label. **MergeSemantics** joins pieces into a single reading; **ExcludeSemantics** hides what's mere decoration. Beyond the screen reader: a **tap target** of at least **48 × 48 dp** (Material and Android ask for 48; Apple, 44 pt), **contrast** of **4.5:1** for normal text and **3:1** for large text and for icons and borders, and **never relying on colour alone**."),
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
     L("Quatro barreiras, quatro ajustes: **48 × 48** para o dedo, **tooltip** para o leitor de tela, **respeitar a letra do sistema** em vez de `TextScaler.noScaling` e o **coral escuro**, que passa de 4,5:1 sobre o branco.", "Four barriers, four settings: **48 × 48** for the finger, a **tooltip** for the screen reader, **following the system text size** instead of `TextScaler.noScaling`, and the **dark coral**, which beats 4.5:1 on white."),
     [L("Leia cada checagem vermelha: ela diz quem fica de fora.", "Read each red check: it says who is left out."), L("O coral claro é bonito, mas some no branco.", "The light coral is pretty, but fades on white.")]),
   classificar(L("Pela WCAG, cada caso passa ou não passa no contraste mínimo?", "Under WCAG, does each case pass the minimum contrast or not?"),
     [("passa", L("Passa", "Passes")), ("nao", L("Não passa", "Fails"))],
     [(L("Texto de 16 px com contraste 4,6:1", "16 px text with 4.6:1 contrast"), "passa"),
      (L("Texto de 16 px com contraste 3,2:1", "16 px text with 3.2:1 contrast"), "nao"),
      (L("Título de 24 px com contraste 3,2:1", "24 px heading with 3.2:1 contrast"), "passa"),
      (L("Ícone de botão de 24 px com 2,1:1 contra o fundo", "24 px button icon at 2.1:1 against the background"), "nao"),
      (L("Borda de campo de texto com 3,4:1", "Text-field border at 3.4:1"), "passa"),
      (L("Texto de 14 px em negrito com 4,0:1", "14 px bold text at 4.0:1"), "nao")],
     L("Texto comum precisa de **4,5:1**. Texto **grande** (cerca de 24 px, ou 18,7 px em negrito) e **componentes de interface** (ícones, bordas) precisam de **3:1**. 14 px em negrito ainda é texto comum.", "Normal text needs **4.5:1**. **Large** text (about 24 px, or 18.7 px bold) and **UI components** (icons, borders) need **3:1**. 14 px bold is still normal text."),
     [L("Primeiro descubra se é texto comum, texto grande ou componente.", "First work out whether it's normal text, large text or a component."), L("Os limites são 4,5:1 e 3:1.", "The thresholds are 4.5:1 and 3:1.")]),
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
   numero(L("O ícone de lixeira tem 20 dp. Quantos dp de espaço de toque em volta, de cada lado, para a área chegar a 48 dp?", "The bin icon is 20 dp. How many dp of tap space around it, on each side, for the area to reach 48 dp?"),
     14, L("48 − 20 = 28 dp a distribuir, **14 dp** de cada lado. O desenho continua pequeno; a área que responde ao dedo é que cresce. O IconButton já faz isso sozinho.", "48 − 20 = 28 dp to spread out, **14 dp** on each side. The drawing stays small; the area that responds to the finger is what grows. IconButton already does this on its own."),
     [L("Quanto falta de 20 para 48?", "How much is missing from 20 to 48?"), L("Divida a diferença pelos dois lados.", "Split the difference between both sides.")], unidade="dp", tolerancia=0, dica_erro=L("A sobra se divide em dois lados iguais.", "The leftover splits into two equal sides."))],
  escolha(L("No app do ônibus 110, o tempo de chegada aparece verde (chegando), amarelo ou vermelho (atrasado), sem texto. O que você muda?", "In the bus 110 app, the arrival time shows green (arriving), yellow or red (late), with no text. What do you change?"),
     [(L("Escrever \"chega em 3 min\" ou \"atrasado 10 min\", e deixar a cor só como reforço", "Write \"arrives in 3 min\" or \"10 min late\", and keep colour only as reinforcement"), True, L("Isso: a informação vira palavra, que todo mundo e o leitor de tela entendem.", "Right: the information becomes words, which everyone and the screen reader understand.")),
      (L("Trocar verde e vermelho por azul e laranja, que os daltônicos distinguem melhor", "Swap green and red for blue and orange, which colour-blind people tell apart better"), False, L("Melhora para alguns daltônicos, mas cego e leitor de tela continuam sem nada.", "Better for some colour-blind people, but blind users and screen readers still get nothing.")),
      (L("Adicionar uma legenda das cores no rodapé da tela, explicando o que cada uma quer dizer", "Add a colour legend at the bottom of the screen, explaining what each one means"), False, L("Obriga a decorar e voltar à legenda; a cor continua carregando a informação.", "It forces people to memorise and check the legend; colour still carries the information."))],
     L("Mesma regra, outro serviço: **nunca só cor**. O texto é a informação; a cor ajuda a bater o olho.", "Same rule, different service: **never colour alone**. The text is the information; colour helps at a glance."),
     [L("Quem não vê a cor fica sabendo como?", "How do people who can't see the colour find out?"), L("Palavras servem a todos.", "Words serve everyone.")]),
  L("Dê **nome e papel** a tudo que se toca, **48 × 48 dp** de alvo, **4,5:1** para texto (3:1 para texto grande e ícones) e **nunca só cor**. Teste ouvindo o app com TalkBack e VoiceOver.", "Give everything you can touch a **name and role**, a **48 × 48 dp** target, **4.5:1** for text (3:1 for large text and icons) and **never colour alone**. Test by listening to the app with TalkBack and VoiceOver."),
  [escolha(L("Um IconButton sem tooltip, só com o ícone de lápis. O que o TalkBack diz?", "An IconButton with no tooltip, just a pencil icon. What does TalkBack say?"),
     [(L("Algo como \"botão\", sem dizer o que ele faz", "Something like \"button\", without saying what it does"), True, L("Isso: o papel existe, o nome não.", "Right: the role exists, the name doesn't.")),
      (L("\"Lápis\", lendo o nome do ícone Icons.edit em voz alta", "\"Pencil\", reading the name of the Icons.edit icon aloud"), False, L("O nome da constante do ícone não vira rótulo.", "The icon constant's name doesn't become a label.")),
      (L("Nada: o leitor de tela pula botões que não têm rótulo", "Nothing: the screen reader skips buttons without a label"), False, L("Ele para no botão, mas não sabe nomeá-lo.", "It stops on the button, but can't name it."))],
     L("Ícone sem rótulo = **\"botão\"**. tooltip resolve.", "Icon without a label = **\"button\"**. A tooltip fixes it."), [L("O papel vem do IconButton.", "The role comes from IconButton."), L("E o nome, de onde viria?", "And the name, where would it come from?")])],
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

M.append(missao("m11b", 11, L("Letra grande, tela pequena", "Big text, small screen"), "lurdes",
  L("A Dona Lurdes usa o celular com a letra em **200%**. No app da padaria, \"Retirada às 7h30\" aparece cortado no meio, os botões se sobrepõem e, à noite, com o modo escuro do aparelho, o app continua branco e ofusca. \"Esse app foi feito para gente de vinte anos\", ela diz. E ela tem razão.",
    "Dona Lurdes uses her phone with text at **200%**. In the bakery app, \"Pick-up at 7:30\" is cut in half, buttons overlap and, at night, with the phone in dark mode, the app stays white and dazzles. \"This app was made for twenty-year-olds\", she says. And she's right."),
  L("Adaptar é aceitar o que a pessoa já configurou no aparelho. A **escala de texto** chega pelo **TextScaler** do MediaQuery; o Android vai até 200% e o iOS passa disso nos tamanhos de acessibilidade. Travar com `TextScaler.noScaling` exclui quem mais precisa; o certo é **layout que cresce**: sem **altura fixa** em volta de texto, com Expanded, Wrap e rolagem. **Modo escuro** vem de `darkTheme` + `themeMode: ThemeMode.system`, com cores lidas do `colorScheme`. **Reduzir movimento** vem de `MediaQuery.disableAnimationsOf`. **Idiomas** com gen-l10n e arquivos **ARB**, onde **plurais** seguem as regras de cada língua. E dá para **testar no CI** (meetsGuideline), além de testar à mão com o leitor de tela.",
    "Adapting means accepting what the person has already set on their device. **Text scale** arrives through MediaQuery's **TextScaler**; Android goes up to 200% and iOS beyond that in the accessibility sizes. Locking it with `TextScaler.noScaling` excludes those who need it most; the right answer is a **layout that grows**: no **fixed height** around text, with Expanded, Wrap and scrolling. **Dark mode** comes from `darkTheme` + `themeMode: ThemeMode.system`, with colours read from the `colorScheme`. **Reduced motion** comes from `MediaQuery.disableAnimationsOf`. **Languages** come with gen-l10n and **ARB** files, where **plurals** follow each language's rules. And you can **test it in CI** (meetsGuideline), as well as by hand with the screen reader."),
  [termo(L("Escala de texto", "Text scale"), L("Multiplicador de tamanho de letra que a pessoa escolhe no aparelho e o app recebe pelo TextScaler.", "The text-size multiplier the person picks on the device, which the app receives through TextScaler.")),
   termo(L("ARB", "ARB"), L("Arquivo JSON de traduções do Flutter; o gen-l10n gera dele uma classe com um método por texto.", "Flutter's JSON translation file; gen-l10n generates a class from it with one method per string."))],
  [linha(L("Com a letra em 200%, \"Retirada às 7h30\" sai cortado. Qual linha causa o corte?", "With text at 200%, \"Pick-up at 7:30\" gets cut. Which line causes the cut?"),
     COD_ALTURA, 2,
     L("A **altura fixa de 48** não acompanha a letra: com 200%, o texto precisa de quase o dobro e é cortado. Troque por `constraints: const BoxConstraints(minHeight: 48)`: no mínimo 48, e cresce quando precisar.", "The **fixed height of 48** doesn't follow the text: at 200%, the text needs nearly double and gets cut. Swap it for `constraints: const BoxConstraints(minHeight: 48)`: at least 48, and growing when needed."),
     [L("O texto respeita a escala. Quem não deixa ele crescer?", "The text follows the scale. What stops it growing?"), L("Procure um número que deveria ser um mínimo.", "Look for a number that should be a minimum.")],
     porques={8: L("O texto está certo: ele cresce com a escala. Quem o corta é o contêiner.", "The text is fine: it grows with the scale. The container is what cuts it."),
              3: L("O espaçamento lateral não corta nada na vertical.", "The side padding cuts nothing vertically.")}),
   escolha(L("Por que usar o plural do ARB em vez de montar `'$n itens'` no código?", "Why use the ARB plural instead of building `'$n items'` in code?"),
     [(L("Porque cada idioma tem suas regras de plural, e a tradução decide as formas sem mexer no código", "Because each language has its own plural rules, and the translation decides the forms without touching the code"), True, L("Isso: o árabe tem seis formas, o português e o inglês têm \"um\" e \"outros\", com exceções.", "Right: Arabic has six forms, Portuguese and English have \"one\" and \"other\", with exceptions.")),
      (L("Porque o gen-l10n não aceita números dentro de textos simples, só dentro de mensagens com plural", "Because gen-l10n doesn't accept numbers inside simple strings, only inside messages written with the plural syntax"), False, L("Ele aceita placeholders em qualquer mensagem; o ganho aqui é a gramática.", "It accepts placeholders in any message; the gain here is grammar.")),
      (L("Porque assim o texto ocupa menos memória e a tela carrega mais rápido no aparelho simples", "Because that way the text uses less memory and the screen loads faster on a basic phone"), False, L("A diferença de memória é irrelevante; o problema é \"1 itens\".", "The memory difference is irrelevant; the problem is \"1 items\"."))],
     L("`'$n itens'` gera \"1 itens\" e não tem como virar árabe ou polonês. O formato **ICU** do ARB (`plural, =0{...} =1{...} other{...}`) deixa **cada tradução** escrever as formas da própria língua.", "`'$n items'` produces \"1 items\" and can't become Arabic or Polish. The ARB's **ICU** format (`plural, =0{...} =1{...} other{...}`) lets **each translation** write its own language's forms."),
     [L("O que acontece com n = 1 no jeito ingênuo?", "What happens with n = 1 the naive way?"), L("Todos os idiomas têm só singular e plural?", "Do all languages have only singular and plural?")],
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
   ordenar(L("Ponha em ordem um teste manual com TalkBack do fluxo de encomenda.", "Put a manual TalkBack test of the ordering flow in order."),
     [L("Ligar o TalkBack nos ajustes de acessibilidade do aparelho", "Turn on TalkBack in the device's accessibility settings"),
      L("Abrir o app e deslizar para a direita, item a item, desde o topo", "Open the app and swipe right, item by item, from the top"),
      L("Conferir que cada item diz nome, papel e estado (\"Pão integral, botão, adicionado\")", "Check that each item says name, role and state (\"Wholegrain loaf, button, added\")"),
      L("Fazer a encomenda inteira só com os gestos do leitor, sem olhar a tela", "Complete the whole order using only the reader's gestures, without looking at the screen"),
      L("Anotar onde travou ou ficou confuso e virar cada nota uma correção", "Note where it got stuck or confusing and turn each note into a fix")],
     L("Primeiro **ligar**, depois **percorrer** a tela, **ouvir** cada item, **cumprir a tarefa** de ponta a ponta e só então **corrigir**. A tarefa inteira importa mais que telas soltas.", "First **turn it on**, then **walk through** the screen, **listen** to each item, **complete the task** end to end and only then **fix**. The whole task matters more than isolated screens."),
     [L("Sem ligar o leitor, nada começa.", "Nothing starts without turning the reader on."), L("A tarefa completa vem antes das anotações.", "The complete task comes before the notes.")])],
  escolha(L("Uma família síria chegou à vila e o app ganha árabe, que se lê da direita para a esquerda. O que o código precisa usar?", "A Syrian family arrived in the village and the app gains Arabic, read right to left. What should the code use?"),
     [(L("`EdgeInsets.only(left: 16)` e `Alignment.centerLeft`, conferidos a olho em cada tela do app antes de cada versão", "`EdgeInsets.only(left: 16)` and `Alignment.centerLeft`, checked by eye on every screen of the app before each release"), False, L("\"Esquerda\" fixa fica errada em árabe: o início da linha passa a ser a direita.", "A fixed \"left\" is wrong in Arabic: the start of the line becomes the right.")),
      (L("Uma segunda versão de cada tela, escrita só para árabe, escolhida pelo idioma no build", "A second version of every screen, written just for Arabic, chosen by language in build"), False, L("Duplica tudo e envelhece mal; o Flutter já espelha sozinho.", "It duplicates everything and ages badly; Flutter already mirrors on its own.")),
      (L("`EdgeInsetsDirectional.only(start: 16)` e `AlignmentDirectional.centerStart`, que se espelham sozinhos", "`EdgeInsetsDirectional.only(start: 16)` and `AlignmentDirectional.centerStart`, which mirror on their own"), True, L("Isso: start e end seguem a direção do idioma.", "Right: start and end follow the language's direction."))],
     L("Mesma ideia de adaptação: em vez de \"esquerda\" e \"direita\", **início** e **fim**. Com as versões *Directional*, a tela se espelha sozinha quando o idioma é da direita para a esquerda.", "Same idea of adapting: instead of \"left\" and \"right\", **start** and **end**. With the *Directional* versions, the screen mirrors itself when the language runs right to left."),
     [L("Em árabe, onde começa a linha?", "In Arabic, where does a line start?"), L("Procure palavras que não dizem lado fixo.", "Look for words that don't name a fixed side.")]),
  L("Respeite o que a pessoa configurou: **letra do sistema** (sem altura fixa em volta de texto), **modo escuro**, **reduzir movimento** e **idioma** com plurais e direção. Teste no CI com **meetsGuideline** e à mão com o leitor de tela.", "Respect what the person has set: **system text size** (no fixed height around text), **dark mode**, **reduced motion** and **language** with plurals and direction. Test in CI with **meetsGuideline** and by hand with the screen reader."),
  [escolha(L("Qual é o problema de `textScaler: TextScaler.noScaling` no app inteiro?", "What's the problem with `textScaler: TextScaler.noScaling` across the whole app?"),
     [(L("Ignora a letra grande que a pessoa escolheu e exclui quem mais precisa", "It ignores the large text the person chose and excludes those who need it most"), True, L("Isso: some o layout quebrado, some junto quem não lê letra pequena.", "Right: the broken layout goes away, and so do people who can't read small text.")),
      (L("Deixa o app mais lento, porque o texto é medido duas vezes a cada quadro", "It slows the app, because text is measured twice on every frame"), False, L("Não há custo de desempenho relevante; o custo é de gente.", "There's no relevant performance cost; the cost is in people.")),
      (L("Só funciona no Android; no iPhone o sistema aumenta a letra mesmo assim", "It only works on Android; on iPhone the system enlarges text anyway"), False, L("Vale nas duas plataformas, e por isso exclui nas duas.", "It applies on both platforms, and so it excludes on both."))],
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
    if (falhar) throw const SocketException('sem rede');
    return const [Horario(7, 10), Horario(7, 40)];
  }
}

// no teste:
await tester.pumpWidget(MaterialApp(
  home: TelaOnibus(api: ApiFalsa(falhar: true)),
));"""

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
   numero(L("A suíte tem 180 testes de unidade (5 ms cada), 60 de widget (150 ms cada) e 4 de integração (90 s cada). Quantos segundos ela leva, rodando um teste por vez?", "The suite has 180 unit tests (5 ms each), 60 widget tests (150 ms each) and 4 integration tests (90 s each). How many seconds does it take, running one test at a time?"),
     369.9, L("0,9 s + 9 s + 360 s = **369,9 s**. Quatro testes de integração custam 40 vezes mais que todos os de widget juntos: por isso a pirâmide tem **base larga** e **topo estreito**.", "0.9 s + 9 s + 360 s = **369.9 s**. Four integration tests cost 40 times more than all the widget tests together: that's why the pyramid has a **wide base** and a **narrow top**."),
     [L("Converta tudo para segundos antes de somar.", "Convert everything to seconds before adding."), L("180 × 0,005; 60 × 0,15; 4 × 90.", "180 × 0.005; 60 × 0.15; 4 × 90.")], unidade="s", tolerancia=0.5,
     dica_erro=L("Confira as conversões: 5 ms são 0,005 s.", "Check the conversions: 5 ms is 0.005 s."))],
  escolha(L("Perto da meia-noite, a agenda do posto mostra as vagas de amanhã como se fossem de hoje. Que teste você escreve primeiro?", "Near midnight, the health post's schedule shows tomorrow's slots as if they were today's. Which test do you write first?"),
     [(L("Um teste de unidade da função de datas, com um relógio injetado marcando 23h59", "A unit test of the date function, with an injected clock set to 23:59"), True, L("Isso: reproduz o defeito em milissegundos, sem esperar a meia-noite.", "Right: it reproduces the bug in milliseconds, without waiting for midnight.")),
      (L("Um teste de integração no aparelho real, agendado para rodar todo dia à meia-noite", "An integration test on a real device, scheduled to run every day at midnight"), False, L("Lento, depende do relógio de verdade e só falha uma vez por dia.", "Slow, depends on the real clock and only fails once a day.")),
      (L("Um teste golden da tela da agenda, para comparar a imagem das vagas antes e depois", "A golden test of the schedule screen, to compare the image of the slots before and after"), False, L("A imagem não diz qual data está errada nem por quê.", "The image doesn't say which date is wrong or why."))],
     L("Mesma pirâmide, outro defeito: o erro é de **lógica de datas**, então o teste é de **unidade**, com o **relógio como dependência** (um dublê de `DateTime.now`).", "Same pyramid, different defect: the error is in **date logic**, so the test is a **unit** test, with the **clock as a dependency** (a double for `DateTime.now`)."),
     [L("Onde mora o erro: na tela ou na conta da data?", "Where's the error: in the screen or in the date calculation?"), L("Como testar 23h59 sem esperar?", "How do you test 23:59 without waiting?")]),
  L("**Muitos** testes de unidade, **vários** de widget e **poucos** de integração. A tela recebe as dependências por **interface**, e o teste usa **dublês**. No teste de widget, depois de um toque vem **pump()**.", "**Many** unit tests, **several** widget tests and **few** integration tests. Screens receive dependencies through an **interface**, and tests use **doubles**. In a widget test, a tap is followed by **pump()**."),
  [escolha(L("No teste de widget, depois de `tester.tap(...)`, por que chamar `pump()`?", "In a widget test, after `tester.tap(...)`, why call `pump()`?"),
     [(L("Para o teste avançar um quadro e a tela refletir o setState", "So the test advances a frame and the screen reflects setState"), True, L("Isso.", "Right.")),
      (L("Para limpar a memória do toque e permitir um segundo toque", "To clear the tap from memory and allow a second tap"), False, L("Toques não ficam guardados assim.", "Taps aren't stored like that.")),
      (L("Para o Flutter salvar o estado do widget no disco", "So Flutter saves the widget's state to disk"), False, L("Nada é salvo em disco num teste de widget.", "Nothing is saved to disk in a widget test."))],
     L("setState agenda; **pump** desenha.", "setState schedules; **pump** draws."), [L("Quando a tela é redesenhada?", "When is the screen redrawn?"), L("No teste, quem manda no tempo?", "In a test, who controls time?")])],
  resumo=L("O Pipo testou o desconto no celular dele, sem cupom, e no sábado o carrinho deu pão de graça para quem tinha cupom.", "Pipo tested the discount on his own phone, without a coupon, and on Saturday the cart gave free bread to anyone with a coupon.")))

COD_SCRIPT = """flutter test
flutter build appbundle --release --obfuscate --split-debug-info=build/simbolos
rm -rf build/simbolos
fastlane supply --aab build/app/outputs/bundle/release/app-release.aab --track internal"""

M.append(missao("m12b", 12, L("Da oficina para a loja", "From the workshop to the store"), "koala",
  L("O app de serviços de Kora está pronto: padaria, farmácia e ônibus 110. A Koala junta a equipe: \"Daqui a pouco, quinhentas pessoas vão instalar isso. Uma versão quebrada não se desfaz: ela fica no celular delas até a próxima chegar. Então vamos publicar como quem sabe disso.\" O Pipo já tinha o dedo no botão \"Enviar para produção\".",
    "Kora's services app is ready: bakery, pharmacy and bus 110. Koala gathers the team: \"Soon, five hundred people will install this. A broken version can't be undone: it stays on their phones until the next one arrives. So let's publish like people who know that.\" Pipo already had his finger on the \"Send to production\" button."),
  L("Publicar é um processo com freios. A **versão** no pubspec tem nome e número de build (`version: 1.0.1+2`): o nome é para gente, o **build precisa subir a cada envio**. O pacote é um **App Bundle** assinado com a **chave de upload**; o Google guarda a chave de assinatura final (**Play App Signing**). Antes de todo mundo, **faixas**: teste interno, fechado, aberto, e **produção escalonada** (5%, 20%, 100%), que dá para **pausar**. No iOS: arquivo no Xcode, **TestFlight** e a **revisão da Apple**. Ambientes separados com **flavors** e `--dart-define-from-file`. **Ofuscação** (`--obfuscate --split-debug-info`) exige **guardar os símbolos**, ou as falhas chegam ilegíveis. Depois, **monitorar** falhas e travamentos (ANR). E saber quando **nativo** (Kotlin com Compose, Swift com SwiftUI) é melhor que Flutter.",
    "Publishing is a process with brakes. The **version** in pubspec has a name and a build number (`version: 1.0.1+2`): the name is for people, the **build must go up with every upload**. The package is an **App Bundle** signed with the **upload key**; Google keeps the final signing key (**Play App Signing**). Before everyone, **tracks**: internal, closed and open testing, then **staged production** (5%, 20%, 100%), which can be **halted**. On iOS: an Xcode archive, **TestFlight** and **Apple's review**. Separate environments with **flavors** and `--dart-define-from-file`. **Obfuscation** (`--obfuscate --split-debug-info`) means **keeping the symbols**, or crash reports arrive unreadable. Afterwards, **monitor** crashes and freezes (ANRs). And know when **native** (Kotlin with Compose, Swift with SwiftUI) beats Flutter."),
  [termo(L("Número de build", "Build number"), L("Parte depois do + na versão; a loja recusa um número repetido ou menor.", "The part after the + in the version; the store rejects a repeated or lower number.")),
   termo(L("Chave de upload", "Upload key"), L("Chave sua que assina o pacote enviado; a loja confere e reassina com a chave final.", "Your key that signs the uploaded package; the store checks it and re-signs with the final key.")),
   termo(L("Lançamento escalonado", "Staged rollout"), L("Entregar a versão a uma porcentagem crescente de pessoas, podendo pausar.", "Delivering the version to a growing percentage of people, with the option to halt."))],
  [lab(L("Faça a versão nova da padaria ser aceita pela loja, testada antes e lançada com risco baixo.", "Get the bakery's new version accepted by the store, tested beforehand and released with low risk."),
     "publicar", ["versao", "assinatura", "testes", "faixa"], {"versao": "repete", "assinatura": "debug", "testes": "nenhum", "faixa": "producao"},
     ["aceita_loja", "testado", "risco_baixo"], {"versao": "sobe", "assinatura": "upload", "testes": "ci", "faixa": "escalonada"},
     L("A loja só aceita **build novo** (1.0.1+2) assinado com a **chave de upload**. Os **testes no CI** rodam antes de cada envio, e o lançamento **escalonado** limita o estrago se algo escapar.", "The store only accepts a **new build** (1.0.1+2) signed with the **upload key**. **CI tests** run before every upload, and a **staged** rollout limits the damage if something slips through."),
     [L("A loja diz por que recusou: leia a primeira linha.", "The store says why it rejected: read the first line."), L("Aceito não quer dizer seguro: olhe as outras duas checagens.", "Accepted doesn't mean safe: look at the other two checks.")]),
   escolha(L("Você corrigiu um erro de digitação e vai enviar de novo à Play Store. Qual é a próxima versão?", "You fixed a typo and will upload to the Play Store again. What's the next version?"),
     [(L("`2.3.1+41`: o nome sobe e o build pode ficar igual", "`2.3.1+41`: the name goes up and the build can stay the same"), False, L("A loja recusa: o build 41 já foi usado.", "The store rejects it: build 41 has already been used.")),
      (L("`2.3.0+41`: o mesmo pacote, só que reassinado", "`2.3.0+41`: the same package, just re-signed"), False, L("Reassinar não muda o número; a loja recusa da mesma forma.", "Re-signing doesn't change the number; the store rejects it all the same.")),
      (L("`2.3.1+42`: correção no nome e build maior", "`2.3.1+42`: a patch in the name and a higher build"), True, L("Isso: o nome conta para gente, o build para a loja.", "Right: the name speaks to people, the build to the store."))],
     L("O número depois do **+** vira o **versionCode** (Android) e o **CFBundleVersion** (iOS): **sempre maior** que o anterior. O nome segue a convenção de versão semântica: correção sobe o último número.", "The number after the **+** becomes the **versionCode** (Android) and the **CFBundleVersion** (iOS): **always higher** than the last. The name follows semantic versioning: a fix bumps the last number."),
     [L("A loja olha qual das duas partes?", "Which of the two parts does the store look at?"), L("Pode repetir um número já enviado?", "Can you repeat a number already uploaded?")],
     contexto=codigo("version: 2.3.0+41", arquivo="pubspec.yaml")),
   linha(L("Uma semana depois do lançamento, os relatórios de falha chegam só com endereços de memória, ilegíveis. Qual linha causou isso?", "A week after release, crash reports arrive with only memory addresses, unreadable. Which line caused this?"),
     COD_SCRIPT, 3,
     L("`--split-debug-info` separa os **símbolos** que traduzem a pilha ofuscada de volta para nomes de função. A linha 3 **apaga** esses arquivos. Eles precisam ser guardados por versão (ou enviados ao serviço de falhas) e usados com `flutter symbolize`.", "`--split-debug-info` separates the **symbols** that translate the obfuscated stack back into function names. Line 3 **deletes** those files. They must be kept per version (or uploaded to the crash service) and used with `flutter symbolize`."),
     [L("Ofuscar embaralha os nomes. O que desembaralha?", "Obfuscating scrambles names. What unscrambles them?"), L("Procure uma linha que joga algo fora.", "Look for a line that throws something away.")],
     porques={2: L("Ofuscar está certo; o problema é o que acontece com os símbolos depois.", "Obfuscating is fine; the problem is what happens to the symbols afterwards."),
              4: L("Enviar para o teste interno primeiro é o caminho certo.", "Uploading to internal testing first is the right path.")}),
   ordenar(L("Ponha em ordem o caminho da versão até todo mundo.", "Put the version's path to everyone in order."),
     [L("`flutter test` e `integration_test` passam no CI", "`flutter test` and `integration_test` pass in CI"),
      L("Gerar o App Bundle de release, assinado com a chave de upload", "Build the release App Bundle, signed with the upload key"),
      L("Enviar à faixa de teste interno e usar no próprio aparelho", "Upload to the internal testing track and use it on your own phone"),
      L("Promover para o teste fechado com moradores voluntários", "Promote to closed testing with volunteer residents"),
      L("Produção escalonada: 5%, depois 20%, depois 100%, olhando as falhas", "Staged production: 5%, then 20%, then 100%, watching for crashes")],
     L("Cada degrau mostra o app para **mais gente** só depois de o degrau anterior provar que está tudo bem. Do CI à equipe, da equipe aos voluntários, dos voluntários a uma fatia da vila e, por fim, a todos.", "Each step shows the app to **more people** only after the previous one proved all is well. From CI to the team, from the team to volunteers, from volunteers to a slice of the village and, finally, to everyone."),
     [L("Nada sai da oficina sem os testes passarem.", "Nothing leaves the workshop without tests passing."), L("100% é sempre o último passo.", "100% is always the last step.")]),
   escolha(L("Com 20% da vila na versão nova, o painel mostra isto. O que você faz?", "With 20% of the village on the new version, the dashboard shows this. What do you do?"),
     [(L("Pausar o lançamento escalonado, corrigir e enviar uma versão com build maior", "Halt the staged rollout, fix it and upload a version with a higher build"), True, L("Isso: para o estrago nos 20% e a correção segue o caminho normal.", "Right: it stops the damage at 20% and the fix follows the normal path.")),
      (L("Voltar à versão anterior, enviando de novo à loja o mesmo pacote antigo que funcionava", "Roll back to the previous version, re-uploading the same old package that used to work to the store"), False, L("A loja não aceita build repetido; \"voltar\" é publicar uma versão nova com o código antigo.", "The store won't accept a repeated build; \"rolling back\" means publishing a new version with the old code.")),
      (L("Seguir para 100%, já que 98,6% das sessões da versão nova não tiveram falha", "Carry on to 100%, since 98.6% of the new version's sessions had no crash"), False, L("1,4% é o triplo da versão anterior e passa do limite de \"mau comportamento\" do Google Play.", "1.4% is triple the previous version and above Google Play's \"bad behaviour\" threshold."))],
     L("O escalonamento existe para isso: **pausar** quando os números pioram. Não há \"desfazer\" na loja: a correção é **outra versão**, com **build maior**.", "Staged rollout exists for exactly this: **halt** when the numbers get worse. There's no \"undo\" in the store: the fix is **another version**, with a **higher build**."),
     [L("Compare com a versão anterior, não com zero.", "Compare with the previous version, not with zero."), L("Dá para reenviar um build antigo?", "Can you re-upload an old build?")],
     contexto=tabela([L("Versão", "Version"), L("Falhas percebidas", "User-perceived crashes"), L("Travamentos (ANR)", "Freezes (ANR)")],
       [["1.4.0 (37)", "0,45%", "0,21%"], [L("1.5.0 (38), 20% da vila", "1.5.0 (38), 20% of the village"), "1,40%", "0,24%"]],
       L("Painel do Google Play, últimos 2 dias", "Google Play dashboard, last 2 days"))),
   escolha(L("O posto de saúde quer, além do app, um widget na tela inicial do iPhone e do Android com a próxima vacina. O que você propõe?", "Besides the app, the health post wants a home-screen widget on iPhone and Android showing the next vaccine. What do you propose?"),
     [(L("Reescrever o app inteiro em Swift e Kotlin, porque o Flutter não tem como aparecer na tela inicial de nenhum dos dois sistemas", "Rewrite the whole app in Swift and Kotlin, because Flutter has no way to appear on the home screen of either system"), False, L("Jogaria fora o app pronto por causa de uma peça pequena.", "It would throw away the finished app for the sake of one small piece.")),
      (L("Desenhar o widget em Flutter e pedir ao sistema que mostre o app em miniatura na tela inicial", "Draw the widget in Flutter and ask the system to show the app in miniature on the home screen"), False, L("Os sistemas não rodam o Flutter dentro dos widgets da tela inicial.", "The systems don't run Flutter inside home-screen widgets.")),
      (L("Manter o app em Flutter e escrever os widgets em código nativo (SwiftUI e Jetpack Glance), lendo os dados do app", "Keep the app in Flutter and write the widgets in native code (SwiftUI and Jetpack Glance), reading the app's data"), True, L("Isso: cada parte com a ferramenta certa, conversando por dados compartilhados.", "Right: each part with the right tool, talking through shared data."))],
     L("Flutter rende quando **a mesma interface** serve às duas plataformas. Recursos que **o sistema desenha** (widgets da tela inicial, Live Activities, complicações de relógio) são **nativos**, e convivem com o app Flutter. Projetos que vivem desses recursos, ou que precisam de cada novidade do sistema no dia do lançamento, ou de um app mínimo, podem ser **nativos de vez**.", "Flutter pays off when **the same interface** serves both platforms. Features **the system draws** (home-screen widgets, Live Activities, watch complications) are **native**, and live alongside the Flutter app. Projects built around those features, or needing every new OS feature on launch day, or a minimal app, may be better **fully native**."),
     [L("Quem desenha o widget da tela inicial: o app ou o sistema?", "Who draws the home-screen widget: the app or the system?"), L("Precisa jogar fora o que já funciona?", "Do you need to throw away what already works?")])],
  escolha(L("Agora é a primeira versão para iPhone. Qual caminho você segue?", "Now it's the first iPhone version. Which path do you follow?"),
     [(L("Gerar um arquivo com `flutter build` e mandar o instalador direto aos moradores pelo WhatsApp", "Build a file with `flutter build` and send the installer straight to the residents over WhatsApp"), False, L("O iPhone não instala apps fora da loja assim; e ninguém revisou nada.", "iPhones don't install apps from outside the store like that; and nobody reviewed anything.")),
      (L("Arquivar e enviar ao App Store Connect, testar pelo TestFlight e só então pedir a revisão", "Archive and upload to App Store Connect, test through TestFlight and only then request review"), True, L("Isso: os mesmos degraus, com as ferramentas da Apple.", "Right: the same steps, with Apple's tools.")),
      (L("Mandar direto para a revisão da Apple, que testa o app inteiro no lugar da equipe", "Send it straight to Apple's review, which tests the whole app in the team's place"), False, L("A revisão confere regras da loja, não os fluxos da padaria.", "Review checks store rules, not the bakery's flows."))],
     L("Mesma lógica de degraus, outra loja: **TestFlight** faz o papel das faixas de teste, e a **revisão da Apple** vem depois de a equipe ter testado, não no lugar disso.", "Same step-by-step logic, different store: **TestFlight** plays the role of the testing tracks, and **Apple's review** comes after the team has tested, not instead of it."),
     [L("Onde ficam os testadores no mundo da Apple?", "Where do testers live in Apple's world?"), L("A revisão da Apple testa seus fluxos?", "Does Apple's review test your flows?")]),
  L("**Build maior** a cada envio, **chave de upload**, **testes no CI**, **faixas** e **produção escalonada** que dá para pausar. **Guarde os símbolos** da ofuscação e **monitore** depois. Nativo onde o **sistema desenha**; Flutter onde a interface é a mesma.", "A **higher build** on every upload, the **upload key**, **CI tests**, **tracks** and **staged production** you can halt. **Keep the obfuscation symbols** and **monitor** afterwards. Native where the **system draws**; Flutter where the interface is shared."),
  [escolha(L("Para que serve o lançamento escalonado?", "What is a staged rollout for?"),
     [(L("Limitar a quantas pessoas um defeito chega, com a opção de pausar", "Limiting how many people a defect reaches, with the option to halt"), True, L("Isso.", "Right.")),
      (L("Economizar a banda da loja, que envia a versão aos poucos", "Saving the store's bandwidth, which sends the version bit by bit"), False, L("A banda não é o motivo; o risco é.", "Bandwidth isn't the reason; risk is.")),
      (L("Esperar a revisão da loja terminar antes de chegar a todos", "Waiting for the store's review to finish before reaching everyone"), False, L("A revisão acontece antes de qualquer porcentagem.", "Review happens before any percentage."))],
     L("Escalonar = **errar para poucos**.", "Staging = **failing for few**."), [L("O que acontece se houver falha em 5%?", "What happens if there's a crash at 5%?"), L("E em 100%?", "And at 100%?")]),
   escolha(L("Por que guardar a pasta de `--split-debug-info` de cada versão?", "Why keep the `--split-debug-info` folder for each version?"),
     [(L("Sem ela, as pilhas de falha da versão ofuscada ficam ilegíveis", "Without it, the obfuscated version's crash stacks are unreadable"), True, L("Isso: os símbolos traduzem os endereços.", "Right: the symbols translate the addresses.")),
      (L("A loja exige essa pasta junto com o App Bundle no envio", "The store requires that folder alongside the App Bundle on upload"), False, L("A loja não pede; quem precisa é você, ao ler falhas.", "The store doesn't ask for it; you need it, when reading crashes.")),
      (L("Ela guarda a chave de upload que assina as próximas versões", "It holds the upload key that signs the next versions"), False, L("A chave fica no keystore, em outro lugar seguro.", "The key lives in the keystore, somewhere else safe."))],
     L("Ofuscou? **Guarde os símbolos** daquela versão.", "Obfuscated? **Keep that version's symbols**."), [L("O que a ofuscação embaralha?", "What does obfuscation scramble?"), L("O que traduz de volta?", "What translates it back?")])],
  resumo=L("O app de serviços de Kora está pronto, e o Pipo quer mandar direto para produção, para todo mundo.", "Kora's services app is ready, and Pipo wants to send it straight to production, for everyone."), desafio=True))
