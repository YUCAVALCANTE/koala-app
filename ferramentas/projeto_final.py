"""Projeto final (GDD): o aplicativo de serviços da vila de Kora, com navegação, dados locais, acessibilidade e
consumo de uma API de demonstração. Oito decisões de quem lidera o app, sem dicas."""
from conteudo import L, nota, tabela, codigo

def op(t, p, porque):
    return {"texto": t, "pontos": p, "porque": porque}

COD_API = """Future<List<Horario>> horarios(String linha) async {
  final r = await http.get(Uri.parse('$base/onibus/$linha'));
  final dados = jsonDecode(r.body) as List;
  return dados.map((j) => Horario.fromJson(j)).toList();
}

Future<void> enviarPedido(Pedido p) async {
  await http.post(Uri.parse('$base/pedidos'), body: jsonEncode(p.toJson()));
}"""

PROJETO = {
  "id": "projeto-final", "minimo": 70,
  "titulo": L("O app de serviços da vila", "The village services app"),
  "cenario": L("A prefeitura de Kora contratou a oficina da Koala para um app só com os serviços do dia a dia: encomendar na padaria, mandar a receita à farmácia e ver os horários do ônibus 110. A API de demonstração já existe, a vila tem muitos aparelhos simples e internet que cai, e boa parte dos moradores usa letra grande ou leitor de tela. Você lidera o projeto. Oito decisões, sem dicas.",
               "Kora's town hall hired Koala's workshop for an app with just the everyday services: ordering from the bakery, sending prescriptions to the pharmacy and checking bus 110's times. The demo API already exists, the village has many basic phones and patchy internet, and many residents use large text or a screen reader. You lead the project. Eight decisions, no hints."),
  "como": L("Para cada decisão, escolha a opção que você defenderia diante da prefeitura e da equipe. No fim, você recebe uma nota de 0 a 100 com o comentário de cada escolha. Aprovação a partir de 70; dá para refazer, e vale a melhor nota.",
            "For each decision, pick the option you would defend before the town hall and the team. At the end you get a score from 0 to 100 with feedback on each choice. Pass from 70; you can redo it, and your best score counts."),
  "decisoes": [
    {"tema": L("Escopo e plataformas", "Scope and platforms"), "enunciado": L("O que entra na primeira versão, e em que plataformas?", "What goes into the first version, and on which platforms?"),
     "contexto": [tabela([L("Aparelho", "Device"), L("Moradores", "Residents"), L("Observação", "Note")],
       [[L("Android simples (2 GB de RAM)", "Basic Android (2 GB RAM)"), "61%", L("Android 11 a 14", "Android 11 to 14")], [L("Android intermediário", "Mid-range Android"), "17%", L("Android 14 a 16", "Android 14 to 16")], ["iPhone", "22%", L("iOS 17 ou mais novo", "iOS 17 or newer")]],
       L("Pesquisa da prefeitura com 400 moradores", "Town hall survey of 400 residents"))],
     "opcoes": [
      op(L("Os nove serviços da prefeitura de uma vez, em Flutter, para ninguém da vila ficar de fora no lançamento", "All nine town hall services at once, in Flutter, so nobody in the village is left out at launch"), 4, L("Nove serviços pela metade valem menos que três inteiros; o prazo e a qualidade estouram.", "Nine half-done services are worth less than three complete ones; deadline and quality both blow up.")),
      op(L("Os três serviços pedidos bem feitos, Android e iOS com o mesmo código Flutter, testados num aparelho de 2 GB", "The three requested services done well, Android and iOS from the same Flutter code, tested on a 2 GB phone"), 13, L("Ótimo: escopo que cabe, as duas plataformas da vila e o aparelho mais comum como referência.", "Great: a scope that fits, both of the village's platforms and the most common phone as the reference.")),
      op(L("Só Android primeiro, nativo em Kotlin, porque é a maioria da vila, e depois reescrever tudo em Swift para o iPhone", "Android only first, native in Kotlin, as it's the majority, and then rewrite everything in Swift for the iPhone"), 6, L("Deixa 22% da vila esperando e paga duas vezes pela mesma interface.", "It leaves 22% of the village waiting and pays twice for the same interface."))]},
    {"tema": L("Navegação e links", "Navigation and links"), "enunciado": L("Como organizar as telas e os caminhos entre elas?", "How do you organise the screens and the paths between them?"),
     "contexto": [nota(L("A farmácia manda pelo WhatsApp links como kora.app/farmacia/pedido/88. Tocar no link precisa abrir aquele pedido no app, e o botão voltar precisa levar a um lugar que faça sentido.", "The pharmacy sends WhatsApp links like kora.app/farmacia/pedido/88. Tapping the link must open that order in the app, and the back button must lead somewhere sensible."), L("Pedido da farmácia", "Pharmacy request"))],
     "opcoes": [
      op(L("Navigator.push em todo lugar, passando o objeto inteiro do pedido de tela em tela, sem rotas nomeadas", "Navigator.push everywhere, passing the whole order object from screen to screen, with no named routes"), 5, L("Funciona dentro do app, mas um link de fora não tem objeto para passar: não abre o pedido 88.", "It works inside the app, but a link from outside has no object to pass: it can't open order 88.")),
      op(L("Uma tela única com abas e todo o resto em diálogos sobrepostos, para não precisar de rotas nem de links", "A single screen with tabs and everything else in stacked dialogs, so there's no need for any routes or links"), 3, L("Diálogos não têm endereço nem voltar previsível; o link do WhatsApp fica impossível.", "Dialogs have no address or predictable back; the WhatsApp link becomes impossible.")),
      op(L("go_router com rotas por id, como /farmacia/pedido/:id, e uma aba por serviço com StatefulShellRoute", "go_router with id-based routes, such as /farmacia/pedido/:id, and a tab per service with StatefulShellRoute"), 13, L("Ótimo: cada tela tem endereço, o link abre direto e cada aba guarda a própria pilha.", "Great: every screen has an address, the link opens directly and each tab keeps its own stack."))]},
    {"tema": L("Onde mora o estado", "Where state lives"), "enunciado": L("Onde ficam o carrinho, a sessão e o estado de cada tela?", "Where do the cart, the session and each screen's state live?"),
     "opcoes": [
      op(L("Uma variável global com o app inteiro dentro, que qualquer tela lê e altera quando precisar", "One global variable holding the whole app, which any screen reads and changes whenever it needs"), 2, L("Ninguém sabe quem mudou o quê, e a tela não é avisada para se redesenhar.", "Nobody knows who changed what, and screens aren't told to redraw.")),
      op(L("Estado de cada tela no State dela; carrinho e sessão num ChangeNotifier no topo, ouvido com ListenableBuilder", "Each screen's state in its own State; cart and session in a ChangeNotifier at the top, listened to with ListenableBuilder"), 12, L("Ótimo: estado local fica local, o compartilhado tem um dono e avisa quem depende dele.", "Great: local state stays local, shared state has one owner and notifies whoever depends on it.")),
      op(L("Tudo em StatefulWidgets na raiz, passando carrinho e sessão por construtor através de seis níveis de telas do app", "Everything in StatefulWidgets at the root, passing cart and session through constructors down six levels of the app's screens"), 5, L("Funciona, mas cada tela do meio carrega dados que não usa e redesenha à toa.", "It works, but every screen in between carries data it doesn't use and redraws for nothing."))]},
    {"tema": L("Dados no aparelho", "Data on the device"), "enunciado": L("O que fica guardado no celular, e como o app lida com a internet que cai?", "What's kept on the phone, and how does the app cope with internet dropping out?"),
     "opcoes": [
      op(L("Pedidos e lista de compras num banco local (drift), fila de envio para quando a rede volta e token no armazenamento seguro", "Orders and shopping list in a local database (drift), a send queue for when the network returns and the token in secure storage"), 13, L("Ótimo: o app funciona sem rede, não perde pedido e o segredo fica cifrado.", "Great: the app works offline, loses no order and the secret stays encrypted.")),
      op(L("Tudo em shared_preferences como texto JSON, inclusive o token de login, porque é de longe o pacote mais simples de configurar e de usar", "Everything in shared_preferences as JSON text, including the login token, because it's by far the simplest package to set up and use"), 3, L("Simples hoje, lento com centenas de itens amanhã, e o token fica legível.", "Simple today, slow with hundreds of items tomorrow, and the token is readable.")),
      op(L("Nada guardado: sem rede, o app mostra \"sem conexão\" em todas as telas e espera a internet voltar", "Nothing stored: with no network, the app shows \"no connection\" on every screen and waits for the internet"), 5, L("Honesto, mas inútil na vila onde a rede cai todo dia; e o pedido digitado se perde.", "Honest, but useless in a village where the network drops daily; and the typed order is lost."))]},
    {"tema": L("Consumo da API", "Consuming the API"), "enunciado": L("A primeira versão do acesso à API está abaixo. O que muda antes de lançar?", "The first version of the API access is below. What changes before launch?"),
     "contexto": [codigo(COD_API, titulo=L("lib/dados/api.dart, versão do Pipo", "lib/dados/api.dart, Pipo's version"))],
     "opcoes": [
      op(L("Repetir qualquer requisição que falhar cinco vezes seguidas, inclusive o POST do pedido, para nada se perder no caminho entre o celular da pessoa e o servidor da padaria", "Retry any failed request five times in a row, including the order POST, so nothing gets lost on the way between the person's phone and the bakery's server"), 3, L("Repetir o POST sem chave de idempotência cria pedidos em dobro na padaria.", "Retrying the POST without an idempotency key creates duplicate orders at the bakery.")),
      op(L("Mostrar na tela a exceção exatamente como veio, para a pessoa mandar um print e o suporte entender o problema", "Show the exception on screen exactly as it came, so the person can send a screenshot and support understands"), 4, L("Assusta quem usa e não diz o que fazer; o detalhe técnico vai para o registro de falhas.", "It scares users and says nothing about what to do; technical detail belongs in the crash log.")),
      op(L("Timeout de 10 s, conferir o status HTTP, repetir com espera crescente só os GET, chave de idempotência no POST e estados de carregando, erro e vazio", "A 10 s timeout, checking the HTTP status, retrying GETs with growing waits, an idempotency key on the POST and loading, error and empty states"), 13, L("Ótimo: nada espera para sempre, erro vira mensagem útil e pedido nunca duplica.", "Great: nothing waits forever, errors become useful messages and orders never duplicate."))]},
    {"tema": L("Permissões e privacidade", "Permissions and privacy"), "enunciado": L("Como o app trata câmera, localização e dados pessoais?", "How does the app handle camera, location and personal data?"),
     "opcoes": [
      op(L("Câmera só no envio da receita, seletor de fotos do sistema como alternativa, localização aproximada opcional e apagar a conta no app", "Camera only when sending a prescription, the system photo picker as an alternative, optional approximate location and account deletion in the app"), 12, L("Ótimo: o mínimo, no contexto, com plano B e com a pessoa no controle.", "Great: the minimum, in context, with a plan B and the person in control.")),
      op(L("Pedir câmera, fotos e localização precisa logo na primeira abertura, para não interromper ninguém no meio de uma tarefa mais tarde, quando importa", "Ask for camera, photos and precise location right at first launch, so that nobody is interrupted in the middle of a task later on, when it matters"), 3, L("Pedido sem contexto vira recusa, e localização precisa não serve a nenhum dos três serviços.", "A request without context turns into a refusal, and precise location serves none of the three services.")),
      op(L("Não usar a câmera de jeito nenhum: a pessoa digita à mão o nome e a dose de cada remédio da receita", "Don't use the camera at all: the person types each medicine's name and dose from the prescription by hand"), 5, L("Evita a permissão, mas transfere o risco para a digitação de remédios, e a farmácia precisa ver a receita.", "It avoids the permission, but shifts the risk to typing medicines, and the pharmacy needs to see the prescription."))]},
    {"tema": L("Acessibilidade", "Accessibility"), "enunciado": L("Como garantir que a Dona Lurdes e o Seu Anselmo conseguem usar o app?", "How do you make sure Dona Lurdes and Seu Anselmo can use the app?"),
     "opcoes": [
      op(L("Criar um \"modo acessível\" separado, ligado nos ajustes do app, com letras grandes e botões maiores", "Create a separate \"accessible mode\", switched on in the app settings, with large text and bigger buttons"), 4, L("Duas versões envelhecem mal, e o app ignora o que a pessoa já configurou no aparelho.", "Two versions age badly, and the app ignores what the person already set on their device.")),
      op(L("Deixar a acessibilidade para a segunda versão, depois de medir quantos moradores realmente precisam dela, com dados de uso coletados na primeira versão", "Leave accessibility for the second version, after measuring how many residents really need it, with usage data collected in the first version"), 1, L("Quem não consegue usar não aparece na medição; e consertar depois custa mais.", "People who can't use it don't show up in the measurement; and fixing it later costs more.")),
      op(L("Rótulo em todo ícone, alvos de 48 dp, letra do sistema até 200% sem cortes, testes de diretriz no CI e teste com TalkBack e VoiceOver", "A label on every icon, 48 dp targets, system text up to 200% without clipping, guideline tests in CI and testing with TalkBack and VoiceOver"), 12, L("Ótimo: acessível por padrão, conferido por máquina e por gente.", "Great: accessible by default, checked by machines and by people."))]},
    {"tema": L("Testes e lançamento", "Testing and release"), "enunciado": L("Como a versão chega com segurança aos moradores?", "How does the version reach residents safely?"),
     "opcoes": [
      op(L("Testes de unidade e de widget no CI a cada mudança, integração antes de cada versão, faixas de teste e produção escalonada com as falhas monitoradas", "Unit and widget tests in CI on every change, integration before each version, testing tracks and staged production with crashes monitored"), 12, L("Ótimo: defeito pego cedo, e o que escapar atinge poucos e pode ser pausado.", "Great: defects caught early, and whatever slips through reaches few people and can be halted.")),
      op(L("Só testes de integração, que passam pelo app inteiro de ponta a ponta e por isso já cobrem todo o resto", "Only integration tests, which go through the whole app end to end and so already cover everything else"), 5, L("Lentos, frágeis e ruins para apontar a causa; a base da pirâmide faz falta.", "Slow, brittle and poor at pinpointing causes; the base of the pyramid is missing.")),
      op(L("Testar à mão no celular do Pipo e da Koala e publicar 100% de uma vez, para todos receberem a novidade juntos, no mesmo dia, sem esperar fase de teste nenhuma", "Test by hand on Pipo's and Koala's phones and publish 100% at once, so everyone gets the news together, on the same day, without waiting for any testing phase"), 2, L("Dois aparelhos não são a vila, e um defeito atinge todo mundo ao mesmo tempo.", "Two phones aren't the village, and a defect hits everyone at the same time."))]},
  ],
}
assert sum(max(o["pontos"] for o in d["opcoes"]) for d in PROJETO["decisoes"]) == 100

# A melhor opção de cada decisão gira entre as posições, para a resposta não ficar sempre no mesmo lugar.
for _k, _d in enumerate(PROJETO["decisoes"]):
    _ops = _d["opcoes"]
    _melhor = max(_ops, key=lambda o: o["pontos"])
    _resto = [o for o in _ops if o is not _melhor]
    _alvo = (_k + 2) % len(_ops)
    _d["opcoes"] = _resto[:_alvo] + [_melhor] + _resto[_alvo:]
