"""Ato 1 · Descobrir: mundos 1 (Pocket) e 2 (Screens). O mundo 3 (Dart) fica em ato1b.py.
Código para Flutter 3.50 / Dart 3.14 (dez/2026): Material vem de package:material_ui."""
from conteudo import *

M = []

# ======================= Mundo 1 · Pocket =======================
CRITERIO_INI = r"""/// Critério de aceite da enfermeira:
/// "a lista de horários aparece em até 2 s em pelo menos 9 de cada 10 tentativas".
/// temposMs = o que o teste mediu em cada tentativa, em milissegundos.
bool criterioCumprido(List<int> temposMs, {int limiteMs = 2000, double fracao = 0.9}) {
  var dentro = 0;
  for (final t in temposMs) {
    if (t < limiteMs) dentro++;
  }
  return dentro / temposMs.length > fracao;
}
"""
COLA_DART = codigo(r"""// Cola de Dart mínimo (o mundo Dart aprofunda tudo isto)
bool maiorDeIdade(int idade) {      // função: tipo de retorno, nome, parâmetros
  if (idade < 0) return false;      // if com comparação: < <= > >= == !=
  return idade >= 18;               // devolve um bool
}

final tempos = [1800, 2100, 900];          // uma List<int>
final rapidos = tempos.where((t) => t <= 2000); // filtra: (1800, 900)
final n = rapidos.length;                  // 2
final fracao = n / tempos.length;          // / sempre dá double: 0.666...
final vazio = tempos.isEmpty;              // false""", titulo=L("Cola de Dart mínimo", "Minimal Dart cheat sheet"))

CRITERIO_SOL = r"""/// Critério de aceite da enfermeira:
/// "a lista de horários aparece em até 2 s em pelo menos 9 de cada 10 tentativas".
/// temposMs = o que o teste mediu em cada tentativa, em milissegundos.
bool criterioCumprido(List<int> temposMs, {int limiteMs = 2000, double fracao = 0.9}) {
  if (temposMs.isEmpty) return false; // sem medição não há aceite
  final dentro = temposMs.where((t) => t <= limiteMs).length; // "até 2 s" inclui 2000
  return dentro / temposMs.length >= fracao; // "pelo menos 9 de 10" inclui 9
}
"""

M.append(missao("m01a", 1, L("O pedido do posto de saúde", "The health centre's request"), "koala",
  L("A enfermeira do posto de saúde de Kora mandou um bilhete: “Queremos um app para marcar consulta. Tem que ser **rápido** e **fácil**.” O Pipo já abriu o editor para desenhar telas. Antes, a Koala pede uma coisa: transformar o bilhete em **requisitos** que dê para conferir, e depois conferir de verdade, com código.",
    "The nurse at Kora's health centre sent a note: “We want an app to book appointments. It has to be **fast** and **easy**.” Pipo has already opened the editor to draw screens. First, Koala asks for one thing: turn the note into **requirements** that can be checked, and then actually check them, with code."),
  L("Um **requisito funcional** diz o que o app faz (marcar, cancelar, lembrar a consulta). Um **requisito não funcional** diz como ele precisa se comportar (abrir em até 3 s num aparelho de entrada, funcionar com letra a 200%, aguentar a rede cair). “Rápido” e “fácil” só viram requisito quando ganham **condição, limite e frequência**: em que aparelho e rede, quantos segundos, em quantas tentativas. Aí o critério de aceite vira um teste automático que diz sim ou não.",
    "A **functional requirement** says what the app does (book, cancel, remind you of the appointment). A **non-functional requirement** says how it must behave (open within 3 s on an entry-level phone, work with text at 200%, survive the network dropping). “Fast” and “easy” only become requirements when they get **a condition, a limit and a frequency**: which device and network, how many seconds, in how many attempts. Then the acceptance criterion becomes an automated test that says yes or no."),
  [termo(L("Requisito funcional", "Functional requirement"), L("Uma coisa que o app faz para a pessoa.", "Something the app does for the person.")),
   termo(L("Requisito não funcional", "Non-functional requirement"), L("Uma qualidade medível: desempenho, acessibilidade, segurança, uso offline.", "A measurable quality: performance, accessibility, security, offline use.")),
   termo(L("Critério de aceite", "Acceptance criterion"), L("O teste que diz se o requisito foi cumprido: dado, quando, então, com número.", "The test that says whether the requirement was met: given, when, then, with a number."))],
  [classificar(L("Separe o que o app faz do jeito como ele precisa se comportar.", "Separate what the app does from how it must behave."),
     [("func", L("Funcional", "Functional")), ("nao", L("Não funcional", "Non-functional"))],
     [(L("Cancelar uma consulta marcada", "Cancel a booked appointment"), "func"),
      (L("Abrir em até 3 s num Android com 2 GB de RAM", "Open within 3 s on an Android phone with 2 GB of RAM"), "nao"),
      (L("Avisar um dia antes da consulta", "Send a reminder the day before"), "func"),
      (L("Continuar legível com a letra do sistema em 200%", "Stay readable with system text at 200%"), "nao"),
      (L("Mostrar a consulta marcada mesmo sem internet", "Show the booked appointment even without internet"), "nao"),
      (L("Guardar o CPF só pelo tempo necessário e apagar quando a pessoa pedir", "Keep the CPF only as long as needed and delete it when the person asks"), "nao")],
     L("Cancelar e lembrar são **funções**. Tempo de abertura, letra grande, uso sem rede e retenção de dados são **qualidades** medíveis: não funcionais, mas tão obrigatórias quanto as funções (a última vem da LGPD).",
       "Cancelling and reminding are **functions**. Launch time, large text, offline use and data retention are measurable **qualities**: non-functional, but just as mandatory as the functions (the last one comes from Brazil's LGPD data law)."),
     [L("Pergunte: isso é uma ação que a pessoa pede ao app?", "Ask: is this an action the person asks the app for?"),
      L("Velocidade, legibilidade, uso offline e privacidade descrevem como o app se comporta.", "Speed, readability, offline use and privacy describe how the app behaves.")]),
   escolha(L("Qual destas versões de “o app tem que ser rápido” é um requisito que dá para testar?", "Which of these versions of “the app has to be fast” is a requirement you can test?"),
     [(L("A lista de horários aparece em até 2 s num Moto E com 3G, em 9 de 10 tentativas", "The list of times appears within 2 s on a Moto E on 3G, in 9 out of 10 attempts"), True, L("Isso: aparelho, rede, limite e frequência. Dá para medir e dizer sim ou não.", "Yes: device, network, limit and frequency. You can measure it and say yes or no.")),
      (L("A lista de horários aparece em até 2 s, medida no celular da equipe com o Wi-Fi do posto", "The list of times appears within 2 s, measured on the team's phone using the centre's Wi-Fi"), False, L("Tem número, mas a condição é a errada: o aparelho e a rede da equipe não são os dos pacientes.", "It has a number, but the wrong condition: the team's phone and network aren't the patients'.")),
      (L("A lista de horários carrega rápido em qualquer aparelho que a população tiver", "The list of times loads quickly on any phone the population might own"), False, L("“Rápido” e “qualquer aparelho” não dizem quando o teste passa.", "“Quickly” and “any phone” don't say when the test passes."))],
     L("Requisito testável tem **condição** (aparelho, rede), **limite** (2 s) e **frequência** (9 em 10). Medir no Wi-Fi do posto com um celular bom é o erro mais comum: o teste passa e o paciente na zona rural continua esperando.",
       "A testable requirement has a **condition** (device, network), a **limit** (2 s) and a **frequency** (9 in 10). Measuring on the centre's Wi-Fi with a good phone is the most common mistake: the test passes and the patient in the countryside keeps waiting."),
     [L("Qual delas mede nas condições de quem vai usar?", "Which one measures under the users' conditions?"),
      L("Procure aparelho de entrada, rede móvel e frequência na mesma frase.", "Look for an entry-level device, mobile network and frequency in the same sentence.")]),
   multipla(L("A enfermeira contou quem usa o posto. Quais itens entram como restrição do app?", "The nurse described who uses the centre. Which items become constraints on the app?"),
     [(L("Metade dos pacientes tem Android de entrada, com 2 GB de RAM e pouco espaço livre", "Half the patients have entry-level Android phones with 2 GB of RAM and little free space"), True),
      (L("Na zona rural o sinal é 3G e cai várias vezes por dia", "In the countryside the signal is 3G and drops several times a day"), True),
      (L("Muitos idosos usam letra grande e alguns usam o TalkBack", "Many older people use large text and some use TalkBack"), True),
      (L("A equipe prefere Firebase porque já usou em outro projeto", "The team prefers Firebase because it used it on another project"), False),
      (L("O Pipo quer usar a biblioteca de animação mais baixada do pub.dev", "Pipo wants to use the most downloaded animation library on pub.dev"), False)],
     L("Aparelho fraco, rede instável e acessibilidade são **restrições de quem usa** e mudam a arquitetura (tamanho do app, cache offline, layout que cresce). Firebase e biblioteca de animação são **soluções** que a equipe gostaria de usar: se entrarem como requisito, travam decisões antes da hora.",
       "Weak devices, unstable networks and accessibility are **users' constraints** and shape the architecture (app size, offline cache, layouts that grow). Firebase and an animation library are **solutions** the team would like to use: written as requirements, they lock in decisions too early."),
     [L("Quais itens descrevem as pessoas e os aparelhos, e quais descrevem ferramentas?", "Which items describe people and devices, and which describe tools?"),
      L("São três: aparelho, rede e acessibilidade.", "There are three: device, network and accessibility.")]),
   ordenar(L("Ponha em ordem o caminho do bilhete até o requisito pronto para o desenvolvimento.", "Put in order the path from the note to a requirement ready for development."),
     [L("Ouvir quem vai usar: enfermeira, pacientes, recepção", "Listen to the users: nurse, patients, front desk"),
      L("Escrever a história: como paciente, quero remarcar sem ir ao posto", "Write the story: as a patient, I want to reschedule without going to the centre"),
      L("Dar critério de aceite com número e condição", "Add an acceptance criterion with a number and a condition"),
      L("Priorizar com a enfermeira o que entra na primeira versão", "Prioritise with the nurse what goes in the first version"),
      L("Só então desenhar telas e escolher a tecnologia", "Only then draw screens and choose the technology")],
     L("Primeiro as pessoas, depois a necessidade em forma de história, depois o critério que prova que ficou pronto, depois a prioridade. Telas e tecnologia vêm por último, porque dependem de tudo isso.",
       "People first, then the need as a story, then the criterion that proves it's done, then priority. Screens and technology come last, because they depend on all of that."),
     [L("Desenhar telas antes de ouvir alguém é o erro do Pipo.", "Drawing screens before listening to anyone is Pipo's mistake."),
      L("O critério de aceite vem logo depois da história.", "The acceptance criterion comes right after the story.")]),
   escolha(L("O critério de aceite abaixo foi escrito para “remarcar consulta”. O que está faltando nele?", "The acceptance criterion below was written for “reschedule an appointment”. What is missing from it?"),
     [(L("O que acontece se a rede cair no meio, sem marcar duas vezes nem deixar dúvida", "What happens if the network drops midway, without booking twice or leaving doubt"), True, L("Isso: com 3G instável, esse é o caso mais comum, e o texto nem cita.", "Yes: on unstable 3G that's the most common case, and the text doesn't mention it.")),
      (L("Quantos horários livres a tela de escolha mostra antes de precisar rolar a lista", "How many free slots the picker screen shows before the list has to scroll"), False, L("É detalhe de interface, que pode mudar sem mudar o que se aceita.", "That's an interface detail, which can change without changing what's accepted.")),
      (L("Que a notificação de confirmação toque o som padrão que a pessoa escolheu no aparelho", "That the confirmation notification plays the default sound the person chose on the phone"), False, L("Vale anotar, mas não é o risco que faria a pessoa perder a consulta.", "Worth noting, but it's not the risk that would make the person miss the appointment."))],
     L("Um bom critério cobre o caminho feliz **e** as falhas prováveis. No contexto da vila, a rede caindo no meio é previsível: o app precisa dizer se remarcou ou não, sem deixar a pessoa na dúvida e sem marcar duas vezes (no mundo Network isso vira **idempotência**).",
       "A good criterion covers the happy path **and** the likely failures. In the village, the network dropping midway is predictable: the app must say whether it rescheduled or not, without leaving the person unsure and without booking twice (in the Network world this becomes **idempotency**)."),
     [L("Releia as restrições da vila. Qual delas o critério ignora?", "Reread the village's constraints. Which one does the criterion ignore?"),
      L("Pense no 3G que cai várias vezes por dia.", "Think about the 3G that drops several times a day.")],
     contexto=nota(L("Dado que tenho uma consulta marcada, quando escolho outro horário livre e toco em Confirmar, então vejo o novo horário na tela inicial e recebo a confirmação por notificação.",
                     "Given I have a booked appointment, when I pick another free slot and tap Confirm, then I see the new time on the home screen and get a confirmation notification."),
                   L("Critério escrito pelo Pipo", "Criterion written by Pipo"))),
   dart(L("O teste de desempenho do posto mede 10 ou 20 aberturas da lista e precisa decidir se o critério passou. O Pipo escreveu a função, mas ela reprova medições que deveriam passar. Corrija **criterioCumprido** para seguir o critério ao pé da letra: “em até 2 s” e “pelo menos 9 de 10”. Sem medição nenhuma, o critério não passa.",
          "The centre's performance test measures 10 or 20 launches of the list and must decide whether the criterion passed. Pipo wrote the function, but it fails measurements that should pass. Fix **criterioCumprido** to follow the criterion to the letter: “within 2 s” and “at least 9 out of 10”. With no measurements at all, the criterion doesn't pass."),
     CRITERIO_INI,
     [teste(L("9 de 10 dentro do limite: passa", "9 of 10 within the limit: passes"), "criterioCumprido([1800, 1500, 1900, 1200, 1700, 1600, 1950, 1400, 1850, 2600])", "true"),
      teste(L("exatamente 2000 ms conta como “até 2 s”", "exactly 2000 ms counts as “within 2 s”"), "criterioCumprido([2000, 2000, 2000, 2000, 2000, 2000, 2000, 2000, 2000, 2000])", "true"),
      teste(L("8 de 10: não passa", "8 of 10: fails"), "criterioCumprido([1800, 1500, 2100, 1200, 1700, 1600, 1950, 1400, 1850, 2600])", "false"),
      teste(L("18 de 20 também é 90%", "18 of 20 is also 90%"), "criterioCumprido([for (var i = 0; i < 18; i++) 1000, 3000, 3100])", "true"),
      teste(L("outro critério: 3 de 4 em até 1 s", "another criterion: 3 of 4 within 1 s"), "criterioCumprido([500, 700, 2100, 900], limiteMs: 1000, fracao: 0.75)", "true"),
      teste(L("sem medição: não passa", "no measurements: fails"), "criterioCumprido([])", "false")],
     CRITERIO_SOL,
     L("Dois erros de fronteira, os mais comuns em código de critério: **“até 2 s” inclui 2000** (é `<=`, não `<`) e **“pelo menos 9 de 10” inclui 90%** (é `>=`, não `>`). Com `<` e `>`, uma medição perfeitamente aceitável reprova e alguém “afrouxa” o critério sem perceber o bug. E lista vazia precisa de resposta explícita: 0 dividido por 0 dá `NaN` em Dart, e qualquer comparação com `NaN` é falsa, o que aqui acerta por acaso.",
       "Two boundary bugs, the most common in criterion code: **“within 2 s” includes 2000** (it's `<=`, not `<`) and **“at least 9 out of 10” includes 90%** (it's `>=`, not `>`). With `<` and `>`, a perfectly acceptable measurement fails and someone “relaxes” the criterion without noticing the bug. And an empty list needs an explicit answer: 0 divided by 0 is `NaN` in Dart, and any comparison with `NaN` is false, which only works here by luck."),
     [L("Leia o critério palavra por palavra: “até” e “pelo menos” incluem o limite?", "Read the criterion word by word: do “within” and “at least” include the limit?"),
      L("Rode o teste dos 2000 ms e o dos 18 de 20: quais comparações deixam o próprio limite de fora? E o que acontece ao dividir por uma lista sem itens?", "Run the 2000 ms test and the 18-of-20 test: which comparisons leave the limit itself out? And what happens when you divide by a list with no items?")],
     contexto=COLA_DART)],
  escolha(L("A farmácia pede: “o app tem que funcionar para todo mundo”. Qual reescrita vira requisito verificável?", "The pharmacy asks: “the app has to work for everyone”. Which rewrite becomes a checkable requirement?"),
     [(L("Todas as telas passam no teste automático de acessibilidade e funcionam com TalkBack e letra a 200%", "Every screen passes the automated accessibility test and works with TalkBack and text at 200%"), True, L("Isso: diz como verificar e em que condições.", "Yes: it says how to check and under which conditions.")),
      (L("As telas seguem as diretrizes do Material 3 e passaram pela revisão de uma designer experiente", "The screens follow the Material 3 guidelines and went through review by an experienced UX designer"), False, L("Seguir diretrizes ajuda, mas não diz em que condição a pessoa consegue usar.", "Following guidelines helps, but it doesn't say under which condition the person can use it.")),
      (L("O app foi testado por pessoas da equipe com celulares de várias marcas e tamanhos diferentes", "The app was tested by team members on phones of several brands and different sizes"), False, L("Testar com a equipe não cobre leitor de tela nem letra grande.", "Testing with the team doesn't cover screen readers or large text."))],
     L("“Todo mundo” vira requisito quando nomeia as **condições** (leitor de tela, letra a 200%) e o **teste** que prova o cumprimento. No mundo Inclusive você vai escrever esse teste.",
       "“Everyone” becomes a requirement when it names the **conditions** (screen reader, text at 200%) and the **test** that proves it. In the Inclusive world you'll write that test."),
     [L("Qual das três dá para conferir com um teste ou um aparelho na mão?", "Which of the three can you check with a test or a phone in hand?"),
      L("Procure TalkBack e um número.", "Look for TalkBack and a number.")]),
  L("Requisito bom tem **condição, limite e frequência**; “rápido” e “fácil” só valem quando viram número, e o critério vira um teste que diz sim ou não.", "A good requirement has **a condition, a limit and a frequency**; “fast” and “easy” only count once they become numbers, and the criterion becomes a test that says yes or no."),
  [escolha(L("A recepção pede: “o app não pode travar”. Qual reescrita a Koala aprova?", "The front desk asks: “the app must not freeze”. Which rewrite does Koala approve?"),
     [(L("Taxa de ANR percebida abaixo de 0,47% dos usuários ativos por dia, no Android vitals", "User-perceived ANR rate below 0.47% of daily active users, in Android vitals"), True, L("Isso: métrica, limite e fonte da medição; é o limiar geral que o Google Play usa.", "Yes: a metric, a limit and a measurement source; it's the overall threshold Google Play uses.")),
      (L("O app não trava em nenhum aparelho, testado pela equipe antes de cada nova versão", "The app doesn't freeze on any phone, tested by the team before each new release"), False, L("“Nenhum aparelho” não se prova, e a equipe não tem os aparelhos dos pacientes.", "“Any phone” can't be proven, and the team doesn't have the patients' phones.")),
      (L("O app responde rápido a cada toque, sem travar, mesmo quando a internet do posto estiver lenta", "The app responds quickly to every tap, without freezing, even when the centre's internet is slow"), False, L("Boa intenção, sem número nem forma de medir.", "Good intention, with no number or way to measure."))],
     L("No Android, “travar” tem nome e medida: **ANR** (a tela fica 5 s sem responder a um toque). O Android vitals conta a **porcentagem de usuários ativos por dia** que viram um ANR, não de sessões: o limite geral é **0,47%**, e **8%** em um modelo de aparelho específico. Para falhas percebidas, o limite geral é **1,09%**. Passou, o Play pode reduzir a visibilidade do app na loja.",
       "On Android, “freezing” has a name and a measure: an **ANR** (the screen stays unresponsive to a tap for 5 s). Android vitals counts the **percentage of daily active users** who saw an ANR, not of sessions: the overall threshold is **0.47%**, and **8%** on a single device model. For user-perceived crashes, the overall threshold is **1.09%**. Cross it, and Play may reduce the app's visibility in the store."),
     [L("Qual opção tem uma métrica com nome e um limite?", "Which option has a named metric and a limit?"), L("ANR é a palavra do Android para app travado.", "ANR is Android's word for a frozen app.")]),
   escolha(L("No meio do projeto, a enfermeira lembra: “na zona rural a pessoa precisa ver a consulta marcada sem sinal”. O Pipo diz que põe isso na versão 2. Por que a Koala discorda?", "Midway through the project, the nurse remembers: “in the countryside people need to see their booked appointment with no signal”. Pipo says he'll add it in version 2. Why does Koala disagree?"),
     [(L("Porque uso offline muda a arquitetura: dados guardados no aparelho e sincronização desde o início", "Because offline use changes the architecture: data stored on the device and syncing from the start"), True, L("Isso: decidir isso tarde custa reescrever as telas que leem direto da rede.", "Yes: deciding it late means rewriting the screens that read straight from the network.")),
      (L("Porque a LGPD exige que dado de saúde fique guardado só no aparelho, longe de servidores", "Because the LGPD requires health data to stay stored only on the device, away from servers"), False, L("A LGPD trata dado de saúde como sensível e pede cuidado redobrado, mas não proíbe servidor; o motivo aqui é técnico e vem dos pacientes.", "The LGPD treats health data as sensitive and demands extra care, but doesn't ban servers; the reason here is technical and comes from the patients.")),
      (L("Porque o requisito novo é funcional, e requisito funcional tem prioridade sobre os não funcionais na primeira versão", "Because the new requirement is functional, and functional requirements take priority over non-functional ones in the first version"), False, L("É não funcional, e nem todo requisito entra na primeira versão: o problema é o custo de adiar este.", "It's non-functional, and not every requirement makes version one: the problem is the cost of postponing this one."))],
     L("Requisitos não funcionais decidem a arquitetura; alguns ficam caros se chegarem tarde.", "Non-functional requirements shape the architecture; some get expensive if they arrive late."),
     [L("O que precisa existir no aparelho para funcionar sem rede?", "What must exist on the device to work offline?"), L("Dados guardados e sincronização.", "Stored data and syncing.")]),
   linha(L("O critério da farmácia é “o remédio aparece em **no máximo** 3 s”. O teste abaixo reprova uma medição de exatamente 3000 ms. Qual linha está errada?", "The pharmacy's criterion is “the medicine shows up in **at most** 3 s”. The test below fails a measurement of exactly 3000 ms. Which line is wrong?"),
     "bool aparecerRapido(List<int> temposMs) {\n  if (temposMs.isEmpty) return false;\n  for (final t in temposMs) {\n    if (t >= 3000) return false;\n  }\n  return true;\n}",
     4,
     L("“No máximo 3 s” **inclui** 3000. A linha 4 reprova o próprio limite: o certo é `if (t > 3000) return false;`. O mesmo erro de fronteira da missão, agora do outro lado da comparação.",
       "“At most 3 s” **includes** 3000. Line 4 fails the limit itself: it should be `if (t > 3000) return false;`. The same boundary bug as in the mission, now on the other side of the comparison."),
     [L("Qual linha decide o que reprova?", "Which line decides what fails?"), L("3000 está dentro ou fora de “no máximo 3 s”?", "Is 3000 inside or outside “at most 3 s”?")],
     porques={2: L("Lista vazia reprovar está certo: sem medição não há aceite.", "Failing an empty list is right: no measurements, no acceptance.")})],
  resumo=L("O posto pediu um app “rápido e fácil”, e isso ainda não diz nada.", "The health centre asked for a “fast and easy” app, and that doesn't say anything yet.")))

SEMVER_INI = r"""/// O pubspec.yaml do app diz:  http: ^1.4.2
/// Escreva a regra que o pub usa para decidir se uma versão publicada serve.
/// Versões no formato MAIOR.MENOR.CORREÇÃO, sem sufixos.

/// partes e comparar já estão prontas no código fixo, acima do editor.

bool aceita(String restricao, String versao) {
  final base = partes(restricao.substring(1)); // tira o ^
  final v = partes(versao);
  return v[0] == base[0]; // errado: esquece a base e a regra antes do 1.0
}
"""
SEMVER_PRE = r"""// Pronto para usar (código fixo):
/// Pronto para usar: '1.10.0' vira [1, 10, 0].
List<int> partes(String s) => s.split('.').map(int.parse).toList();

/// Pronto para usar: negativo se a < b, zero se iguais, positivo se a > b (compara como números).
int comparar(List<int> a, List<int> b) {
  for (var i = 0; i < 3; i++) {
    if (a[i] != b[i]) return a[i] - b[i];
  }
  return 0;
}
"""
SEMVER_SOL = r"""/// O pubspec.yaml do app diz:  http: ^1.4.2
/// Escreva a regra que o pub usa para decidir se uma versão publicada serve.
/// Versões no formato MAIOR.MENOR.CORREÇÃO, sem sufixos.

/// partes e comparar já estão prontas no código fixo, acima do editor.

bool aceita(String restricao, String versao) {
  final base = partes(restricao.substring(1)); // tira o ^
  final v = partes(versao);
  // ^1.4.2 = >=1.4.2 <2.0.0; antes do 1.0, a menor é que quebra: ^0.3.1 = >=0.3.1 <0.4.0
  final teto = base[0] > 0 ? [base[0] + 1, 0, 0] : [0, base[1] + 1, 0];
  return comparar(v, base) >= 0 && comparar(v, teto) < 0;
}
"""

M.append(missao("m01b", 1, L("Onde o app vai rodar, e como ele é montado", "Where the app will run, and how it's built"), "pipo",
  L("O Pipo tem um iPhone e fez um protótipo em SwiftUI. Lindo. Só que 80% dos pacientes do posto usam Android, e a equipe da vila tem uma pessoa só para programar. A Koala abre a planilha: **nativo, multiplataforma ou web?** E, decidido isso, vem o resto: instalar o Flutter, entender os modos de execução e manter as dependências sem quebrar o app.",
    "Pipo owns an iPhone and built a prototype in SwiftUI. Beautiful. Except 80% of the centre's patients use Android, and the village team has a single developer. Koala opens the spreadsheet: **native, cross-platform or web?** Once that's settled, the rest follows: installing Flutter, understanding the run modes and keeping dependencies up to date without breaking the app."),
  L("**Nativo** (Kotlin com Jetpack Compose, Swift com SwiftUI) acessa tudo, mas são dois apps. O **Flutter** desenha os próprios pixels com o motor **Impeller** e, em **release**, compila Dart **AOT** para código de máquina; em **debug**, roda Dart com **JIT**, o que permite o **hot reload** (troca o código e mantém o estado) e o **hot restart** (recomeça o app e zera o estado). Desempenho se mede em **profile**, no aparelho real. As dependências ficam no **pubspec.yaml** com versões **semver**: `^1.4.2` aceita até antes da 2.0.0.",
    "**Native** (Kotlin with Jetpack Compose, Swift with SwiftUI) reaches everything, but it means two apps. **Flutter** draws its own pixels with the **Impeller** engine and, in **release**, compiles Dart **AOT** to machine code; in **debug**, it runs Dart with a **JIT**, which enables **hot reload** (swaps the code and keeps the state) and **hot restart** (restarts the app and resets the state). Performance is measured in **profile** mode, on a real device. Dependencies live in **pubspec.yaml** with **semver** versions: `^1.4.2` accepts anything before 2.0.0."),
  [termo(L("AOT e JIT", "AOT and JIT"), L("AOT compila antes de instalar (release, rápido); JIT compila enquanto roda (debug, permite hot reload).", "AOT compiles before installing (release, fast); JIT compiles while running (debug, enables hot reload).")),
   termo(L("Hot reload", "Hot reload"), L("Injeta o código novo e roda o build de novo, mantendo o estado; initState e main não rodam outra vez.", "Injects the new code and reruns build, keeping state; initState and main don't run again.")),
   termo(L("Semver", "Semver"), L("MAIOR.MENOR.CORREÇÃO: a maior muda quando a API quebra.", "MAJOR.MINOR.PATCH: the major changes when the API breaks."))],
  [classificar(L("Ligue cada abordagem ao jeito como ela chega na tela.", "Match each approach to how it reaches the screen."),
     [("flutter", L("Flutter", "Flutter")), ("rn", L("React Native", "React Native")), ("nativo", L("Nativo", "Native")), ("pwa", L("PWA", "PWA"))],
     [(L("Pinta cada pixel com o próprio motor; o botão é desenhado pelo app", "Paints every pixel with its own engine; the button is drawn by the app"), "flutter"),
      (L("Código JavaScript pede ao sistema componentes de verdade, como a View do Android", "JavaScript code asks the system for real components, like Android's View"), "rn"),
      (L("Compose e SwiftUI, cada um com a sua linguagem e o seu projeto", "Compose and SwiftUI, each with its own language and project"), "nativo"),
      (L("HTML, CSS e JavaScript no navegador, instalado pela tela inicial", "HTML, CSS and JavaScript in the browser, installed from the home screen"), "pwa")],
     L("A diferença que mais pesa: o Flutter **não usa** os componentes do sistema, ele desenha tudo. Por isso a tela é igual nos dois sistemas, e por isso ele precisa reimplementar com cuidado o comportamento de cada plataforma (rolagem, acessibilidade, texto). O preço é levar o motor dentro do app: um “Olá” em Flutter ocupa alguns MB a mais que o nativo.",
       "The difference that matters most: Flutter **doesn't use** the system's components, it draws everything. That's why the screen looks the same on both systems, and why it must carefully reimplement each platform's behaviour (scrolling, accessibility, text). The price is shipping the engine inside the app: a Flutter “Hello” takes a few MB more than native."),
     [L("Qual deles não pede nada pronto ao sistema para desenhar?", "Which one doesn't ask the system for anything ready-made to draw?"),
      L("O React Native traduz para componentes nativos; o Flutter pinta.", "React Native maps to native components; Flutter paints.")]),
   escolha(L("Com uma pessoa só programando e 80% dos pacientes no Android, qual escolha atende o posto?", "With a single developer and 80% of patients on Android, which choice suits the centre?"),
     [(L("Dois apps nativos, Kotlin e Swift, porque lembrete e uso offline pedem acesso direto ao sistema", "Two native apps, Kotlin and Swift, because reminders and offline use need direct system access"), False, L("Flutter também acessa notificação e armazenamento; dois apps dobram o trabalho de uma pessoa só.", "Flutter also reaches notifications and storage; two apps double one person's work.")),
      (L("Uma PWA, porque dispensa loja, atualiza sozinha e abre em qualquer navegador do aparelho", "A PWA, because it skips the store, updates itself and opens in any browser on the phone"), False, L("Lembrete confiável e uso offline robusto são justamente onde a PWA é mais fraca, sobretudo no iOS.", "Reliable reminders and robust offline use are exactly where PWAs are weakest, especially on iOS.")),
      (L("Um app Flutter, com um código para Android e iOS e notificação local nos dois", "A Flutter app, with one codebase for Android and iOS and local notifications on both"), True, L("Isso: um código, desempenho de app compilado e acesso a notificação e armazenamento.", "Yes: one codebase, compiled-app performance and access to notifications and storage."))],
     L("Com equipe pequena, **um código para os dois sistemas** pesa muito. O Flutter entrega app compilado, com acesso ao que o posto precisa (notificação, armazenamento local). Nativo seria a escolha se o app dependesse de superfícies do sistema que o Flutter não desenha.",
       "With a small team, **one codebase for both systems** matters a lot. Flutter delivers a compiled app with access to what the centre needs (notifications, local storage). Native would be the choice if the app relied on system surfaces Flutter doesn't draw."),
     [L("Conte quantas pessoas vão manter o código.", "Count how many people will maintain the code."),
      L("Lembrete e offline precisam de recursos do aparelho, e o Flutter chega neles.", "Reminders and offline need device features, and Flutter reaches them.")]),
   multipla(L("O app precisa ler o sensor de passos do Android para o programa de caminhada do posto. O que vale num app Flutter?", "The app must read Android's step sensor for the centre's walking programme. What holds in a Flutter app?"),
     [(L("Dá para usar um plugin do pub.dev, que por baixo chama o código nativo", "You can use a plugin from pub.dev, which calls native code underneath"), True),
      (L("Com o JNIgen, o Dart chama APIs Java e Kotlin direto, sem escrever canal de plataforma", "With JNIgen, Dart calls Java and Kotlin APIs directly, without writing a platform channel"), True),
      (L("O sensor só fica acessível se a tela for escrita em Compose dentro do app Flutter", "The sensor is only reachable if the screen is written in Compose inside the Flutter app"), False),
      (L("O app continua precisando pedir a permissão de atividade física ao sistema", "The app still has to ask the system for the physical activity permission"), True)],
     L("O Flutter conversa com o sistema por **plugins** (canais de plataforma) e por interop direto (**FFIgen** para C e Objective-C/Swift, **JNIgen** para Java e Kotlin). FFIgen e JNIgen são pacotes do Dart no pub.dev, com versão própria: confira o changelog de cada um antes de usar. Ler um sensor não depende de quem desenha a tela. E permissão é regra do sistema operacional: vale para qualquer tecnologia.",
       "Flutter talks to the system through **plugins** (platform channels) and through direct interop (**FFIgen** for C and Objective-C/Swift, **JNIgen** for Java and Kotlin). FFIgen and JNIgen are Dart packages on pub.dev, versioned on their own: check each one's changelog before using it. Reading a sensor doesn't depend on who draws the screen. And permissions are an operating system rule: they apply to any technology."),
     [L("Desenhar a tela sozinho não impede de chamar o sistema.", "Drawing the screen yourself doesn't stop you from calling the system."),
      L("Só uma das quatro é falsa.", "Only one of the four is false.")]),
   classificar(L("O Pipo está com o app aberto no celular, em debug. Para cada mudança, o que basta para ver o efeito?", "Pipo has the app open on his phone, in debug. For each change, what's enough to see the effect?"),
     [("reload", L("Hot reload (o estado fica)", "Hot reload (state stays)")), ("restart", L("Hot restart (o estado zera)", "Hot restart (state resets)")), ("build", L("Parar e rodar de novo", "Stop and run again"))],
     [(L("Trocar o texto de um botão dentro do build", "Change a button's text inside build"), "reload"),
      (L("Mudar a cor-semente do tema no MaterialApp", "Change the theme's seed colour in MaterialApp"), "reload"),
      (L("Mudar o valor que o initState põe no contador", "Change the value initState puts in the counter"), "restart"),
      (L("Mudar o valor inicial de uma variável global final", "Change the initial value of a final global variable"), "restart"),
      (L("Adicionar um plugin com código nativo no pubspec.yaml", "Add a plugin with native code to pubspec.yaml"), "build"),
      (L("Declarar uma permissão nova no AndroidManifest.xml", "Declare a new permission in AndroidManifest.xml"), "build")],
     L("O **hot reload** injeta o Dart novo e roda os **build** de novo; o que já rodou (initState, main, inicializadores globais e estáticos) não roda outra vez, então o valor velho continua lá. O **hot restart** recomeça o Dart do zero e perde o estado. O que é **nativo** (plugin com código Kotlin ou Swift, manifesto, Info.plist) exige compilar o app outra vez.",
       "**Hot reload** injects the new Dart and reruns **build**; what has already run (initState, main, global and static initialisers) doesn't run again, so the old value stays. **Hot restart** restarts Dart from scratch and loses state. Anything **native** (a plugin with Kotlin or Swift code, the manifest, Info.plist) requires building the app again."),
     [L("Pergunte: esse código roda de novo a cada build, ou rodou uma vez só?", "Ask: does this code run again on every build, or did it run only once?"),
      L("Manifesto e plugin nativo não são Dart: o motor de reload não chega neles.", "The manifest and native plugins aren't Dart: the reload machinery can't reach them.")]),
   escolha(L("A lista de horários engasga no Moto E de um paciente. O Pipo rodou no emulador em debug e viu 14 quadros por segundo. Como medir de um jeito que valha?", "The list of times stutters on a patient's Moto E. Pipo ran it on the emulator in debug and saw 14 frames per second. How do you measure in a way that counts?"),
     [(L("Rodar em modo profile num Moto E de verdade e olhar os quadros no DevTools", "Run in profile mode on a real Moto E and look at the frames in DevTools"), True, L("Isso: profile é compilado AOT como o release, mas mantém as ferramentas de medição.", "Yes: profile is AOT-compiled like release, but keeps the measuring tools.")),
      (L("Rodar em release no emulador, porque release é o modo que o paciente recebe da loja", "Run in release on the emulator, because release is the mode the patient gets from the store"), False, L("Release não tem DevTools, e o emulador no computador não se comporta como um Moto E.", "Release has no DevTools, and an emulator on a computer doesn't behave like a Moto E.")),
      (L("Continuar em debug no aparelho, porque só o debug mostra quanto cada quadro demorou", "Stay in debug on the phone, because only debug shows how long each frame took"), False, L("Debug roda com JIT e verificações extras: é lento de propósito e engana a medição.", "Debug runs with a JIT and extra checks: it's slow on purpose and skews the measurement."))],
     L("**Debug** é para desenvolver (JIT, asserts, hot reload) e é lento de propósito. **Release** é o que vai para a loja, sem ferramentas. **Profile** fica no meio: código AOT, com a linha do tempo do DevTools ligada. E mede-se no **aparelho real mais fraco** do público, não no emulador.",
       "**Debug** is for developing (JIT, asserts, hot reload) and is slow on purpose. **Release** is what goes to the store, with no tools. **Profile** sits in between: AOT code, with the DevTools timeline switched on. And you measure on the audience's **weakest real device**, not on the emulator."),
     [L("Qual modo é compilado como o release mas ainda deixa medir?", "Which mode is compiled like release but still lets you measure?"),
      L("flutter run --profile, no aparelho.", "flutter run --profile, on the device.")]),
   dart(L("O pubspec.yaml do app diz `http: ^1.4.2`. Escreva **aceita(restricao, versao)** com a regra do circunflexo que o pub usa: aceita da versão base até antes da próxima versão que quebra a API. Antes do 1.0, quem quebra é a versão **menor**: `^0.3.1` aceita até antes de 0.4.0. As funções **partes** e **comparar** já estão prontas (comparam como números, então 1.10.0 > 1.9.0); você só muda **aceita**.",
          "The app's pubspec.yaml says `http: ^1.4.2`. Write **aceita(restricao, versao)** with the caret rule pub uses: it accepts from the base version up to before the next API-breaking version. Before 1.0, the **minor** version is the breaking one: `^0.3.1` accepts up to before 0.4.0. The functions **partes** and **comparar** are ready (they compare as numbers, so 1.10.0 > 1.9.0); you only change **aceita**."),
     SEMVER_INI,
     [teste(L("^1.4.2 aceita a própria 1.4.2", "^1.4.2 accepts 1.4.2 itself"), "aceita('^1.4.2', '1.4.2')", "true"),
      teste(L("^1.4.2 aceita 1.9.0", "^1.4.2 accepts 1.9.0"), "aceita('^1.4.2', '1.9.0')", "true"),
      teste(L("^1.4.2 aceita 1.10.0 (número, não texto)", "^1.4.2 accepts 1.10.0 (numbers, not text)"), "aceita('^1.4.2', '1.10.0')", "true"),
      teste(L("^1.4.2 recusa 2.0.0, que quebra a API", "^1.4.2 rejects 2.0.0, which breaks the API"), "aceita('^1.4.2', '2.0.0')", "false"),
      teste(L("^1.4.2 recusa 1.4.1, mais velha que a base", "^1.4.2 rejects 1.4.1, older than the base"), "aceita('^1.4.2', '1.4.1')", "false"),
      teste(L("^0.3.1 aceita 0.3.9", "^0.3.1 accepts 0.3.9"), "aceita('^0.3.1', '0.3.9')", "true"),
      teste(L("^0.3.1 recusa 0.4.0: antes do 1.0, a menor quebra", "^0.3.1 rejects 0.4.0: before 1.0, the minor breaks"), "aceita('^0.3.1', '0.4.0')", "false")],
     SEMVER_SOL,
     L("`^1.4.2` significa **>=1.4.2 <2.0.0**: correções e funções novas entram, mudança que quebra não. Antes do 1.0 o pub trata a **menor** como a que quebra (`^0.3.1` = >=0.3.1 <0.4.0). Comparar versões como texto erra (\"1.10.0\" < \"1.9.0\" em ordem alfabética); compare parte por parte, como número. É essa regra que decide o que `flutter pub upgrade` pode trazer sem você editar o pubspec, e o pubspec.lock grava a versão exata escolhida para todo mundo da equipe usar a mesma.",
       "`^1.4.2` means **>=1.4.2 <2.0.0**: fixes and new features come in, breaking changes don't. Before 1.0, pub treats the **minor** as the breaking one (`^0.3.1` = >=0.3.1 <0.4.0). Comparing versions as text gets it wrong (\"1.10.0\" < \"1.9.0\" alphabetically); compare part by part, as numbers. This rule decides what `flutter pub upgrade` can bring in without you editing pubspec, and pubspec.lock records the exact version chosen so the whole team uses the same one."),
     [L("Uma versão serve quando fica entre dois limites: um embaixo (a base) e um em cima (o teto). Qual é o teto de ^1.4.2? E o de ^0.3.1?", "A version fits when it sits between two limits: one below (the base) and one above (the ceiling). What's the ceiling for ^1.4.2? And for ^0.3.1?"),
      L("O teto depende de a parte maior ser zero ou não. Depois, use comparar duas vezes: uma com a base, outra com o teto, e pense se cada limite entra ou fica de fora.", "The ceiling depends on whether the major part is zero. Then use comparar twice: once with the base, once with the ceiling, and think about whether each limit is in or out.")],
     contexto=nota(L("Uma `List<int>` se escreve `[1, 0, 0]` e se lê com `lista[0]`. O ternário `cond ? a : b` escolhe um dos dois valores. `&&` é “e”.", "A `List<int>` is written `[1, 0, 0]` and read with `list[0]`. The ternary `cond ? a : b` picks one of two values. `&&` means “and”."),
                   L("Dart que este exercício usa", "Dart this exercise uses")), preludio=SEMVER_PRE),
   escolha(L("O Pipo rodou `flutter pub outdated` no app da vila. O que um `flutter pub upgrade` simples (sem opções) vai fazer?", "Pipo ran `flutter pub outdated` on the village app. What will a plain `flutter pub upgrade` (no options) do?"),
     [(L("Subir só o http para 1.2.2; o go_router pede mudar a restrição e ler o que quebrou", "Bump only http to 1.2.2; go_router needs a constraint change and a read of what broke"), True, L("Isso: Upgradable é o que cabe nas restrições atuais; o resto exige decisão.", "Yes: Upgradable is what fits the current constraints; the rest needs a decision.")),
      (L("Levar as três dependências para a coluna Latest, porque é para isso que o upgrade existe", "Move the three dependencies to the Latest column, because that's what upgrade is for"), False, L("Sem --major-versions, o upgrade respeita as restrições do pubspec: go_router 17 não cabe em ^14.", "Without --major-versions, upgrade respects pubspec constraints: go_router 17 doesn't fit ^14.")),
      (L("Subir go_router para 17.0.0 e deixar o http, porque a 17 aparece na coluna Resolvable", "Bump go_router to 17.0.0 and leave http alone, because 17 shows in the Resolvable column"), False, L("Resolvable diz o que seria possível mudando a restrição, não o que o upgrade simples faz.", "Resolvable says what would be possible by changing the constraint, not what a plain upgrade does."))],
     L("**Upgradable** = cabe nas restrições do pubspec (o upgrade simples traz). **Resolvable** = possível se você mudar a restrição (`flutter pub upgrade --major-versions`, depois ler o changelog e rodar os testes). **Latest** maior que Resolvable = alguma dependência segura a versão (aqui, o intl é fixado pelo próprio SDK do Flutter). Versão nova que quebra não se aceita no escuro.",
       "**Upgradable** = fits pubspec's constraints (a plain upgrade brings it). **Resolvable** = possible if you change the constraint (`flutter pub upgrade --major-versions`, then read the changelog and run the tests). **Latest** above Resolvable = some dependency is holding the version back (here, intl is pinned by the Flutter SDK itself). A breaking new version is never accepted blindly."),
     [L("Olhe a coluna Upgradable: é ela que o upgrade simples segue.", "Look at the Upgradable column: that's what a plain upgrade follows."),
      L("go_router 17 está fora de ^14.8.1.", "go_router 17 is outside ^14.8.1.")],
     contexto=tabela([L("Pacote", "Package"), L("Atual", "Current"), "Upgradable", "Resolvable", "Latest"],
                     [["http", "1.2.1", "1.2.2", "1.2.2", "1.2.2"],
                      ["go_router", "14.8.1", "14.8.1", "17.0.0", "17.0.0"],
                      ["intl", "0.19.0", "0.19.0", "0.19.0", "0.20.2"]],
                     L("Saída do flutter pub outdated (números de exemplo)", "flutter pub outdated output (example numbers)")))],
  escolha(L("Caso novo: o Pipo instalou o Flutter num notebook Linux para mandar o app para o celular Android dele. O que ele faz agora?", "New case: Pipo installed Flutter on a Linux laptop to send the app to his Android phone. What does he do now?"),
     [(L("Instalar o cmdline-tools pelo SDK Manager do Android Studio e então aceitar as licenças", "Install cmdline-tools through Android Studio's SDK Manager and then accept the licences"), True, L("Isso: o comando de licenças depende do cmdline-tools, e o Xcode não importa no Linux.", "Yes: the licences command depends on cmdline-tools, and Xcode doesn't matter on Linux.")),
      (L("Rodar só flutter doctor --android-licenses, porque o cmdline-tools é um componente opcional", "Run only flutter doctor --android-licenses, because cmdline-tools is an optional component"), False, L("O comando de licenças usa o cmdline-tools; sem ele, falha.", "The licences command uses cmdline-tools; without it, it fails.")),
      (L("Resolver o Xcode primeiro, porque o doctor só libera o Android com todos os itens em ordem", "Fix Xcode first, because doctor only unlocks Android once every item is in order"), False, L("Cada item é independente; Xcode só existe no macOS e só serve para iOS.", "Each item is independent; Xcode only exists on macOS and is only for iOS."))],
     L("O **flutter doctor** lista cada cadeia de ferramentas separadamente. Para Android basta a linha do Android ficar verde: SDK, **cmdline-tools** e licenças aceitas. Xcode só existe no macOS: para gerar o app de iOS, a equipe vai precisar de um Mac (ou de um serviço de CI com macOS) mais tarde.",
       "**flutter doctor** lists each toolchain separately. For Android you only need the Android line to turn green: SDK, **cmdline-tools** and accepted licences. Xcode only exists on macOS: to build the iOS app, the team will need a Mac (or a CI service with macOS) later."),
     [L("Leia as duas linhas com ✗ embaixo do Android toolchain, na ordem.", "Read the two ✗ lines under Android toolchain, in order."),
      L("Uma ferramenta falta, e a outra depende dela.", "One tool is missing, and the other depends on it.")],
     contexto=codigo("$ flutter doctor\n[✓] Flutter (Channel stable, 3.50.4, on Ubuntu 26.04 LTS)\n[!] Android toolchain - develop for Android devices (Android SDK version 36.0.0)\n    ✗ cmdline-tools component is missing.\n    ✗ Android license status unknown.\n      Run `flutter doctor --android-licenses` to accept the SDK licenses.\n[✗] Xcode - develop for iOS and macOS (Xcode not installed)\n[✓] Chrome - develop for the web\n[✓] Connected device (2 available)", titulo=L("Terminal do Pipo", "Pipo's terminal"))),
  L("Plataforma sai dos **requisitos e da equipe**. No dia a dia: hot reload mantém o estado, hot restart zera, mudança nativa pede novo build; desempenho se mede em **profile** no aparelho real; dependência sobe dentro do **^** e o que quebra exige decisão.", "Platform choice comes from **requirements and the team**. Day to day: hot reload keeps state, hot restart resets it, native changes need a new build; performance is measured in **profile** on a real device; dependencies move within the **^** and breaking changes need a decision."),
  [escolha(L("A rodoviária quer um app só para Android que mostre o próximo ônibus 110 num widget da tela inicial e no Android Auto. O que a Koala recomenda?", "The bus station wants an Android-only app showing the next 110 bus in a home-screen widget and in Android Auto. What does Koala recommend?"),
     [(L("Kotlin com Jetpack Compose e Glance, porque o app vive em superfícies do sistema", "Kotlin with Jetpack Compose and Glance, because the app lives in system surfaces"), True, L("Isso: um sistema só, e telas que o motor do Flutter não desenha.", "Yes: a single system, and screens Flutter's engine doesn't draw.")),
      (L("Flutter, porque um código só custa menos do que manter um app nativo", "Flutter, because a single codebase costs less than maintaining a native app"), False, L("Aqui não há dois sistemas, e widget e Android Auto exigiriam código nativo de qualquer jeito.", "There aren't two systems here, and widgets and Android Auto would need native code anyway.")),
      (L("Uma PWA, porque horário de ônibus é só uma lista e não precisa de instalação", "A PWA, because bus times are just a list and need no installation at all"), False, L("PWA não aparece como widget da tela inicial nem no Android Auto.", "A PWA can't appear as a home-screen widget or in Android Auto."))],
     L("Nativo ganha com um sistema só e superfícies do sistema.", "Native wins with a single system and system surfaces."),
     [L("Quais dessas telas o Flutter não desenha?", "Which of these screens does Flutter not draw?"), L("Widget da tela inicial e Android Auto são do sistema.", "Home-screen widgets and Android Auto belong to the system.")]),
   escolha(L("O Pipo mudou `_quantidade = 0` para `_quantidade = 1` dentro do initState e deu hot reload. A tela continua mostrando 0. O que aconteceu?", "Pipo changed `_quantidade = 0` to `_quantidade = 1` inside initState and hot reloaded. The screen still shows 0. What happened?"),
     [(L("O hot reload manteve o State já criado, e o initState nunca roda de novo nele; precisa de hot restart", "Hot reload kept the existing State, and initState never runs again on it; it needs a hot restart"), True, L("Isso: o reload preserva o estado, então o valor antigo continua.", "Yes: reload preserves state, so the old value stays.")),
      (L("O hot reload só funciona com StatelessWidget; com State é preciso parar e compilar de novo", "Hot reload only works with StatelessWidget; with State you must stop and build again"), False, L("Funciona com State, e é justamente por preservá-lo que o valor não mudou.", "It works with State, and it's precisely because it preserves it that the value didn't change.")),
      (L("O arquivo não foi salvo, porque o hot reload aplica as mudanças feitas em Dart, inclusive no initState", "The file wasn't saved, because hot reload applies changes made in Dart, initState included"), False, L("Nem toda mudança em Dart aparece no reload: o que já rodou uma vez fica como estava.", "Not every Dart change shows on reload: what already ran once stays as it was."))],
     L("Reload preserva o estado; o que roda uma vez pede restart.", "Reload preserves state; what runs once needs a restart."),
     [L("Quando o initState roda?", "When does initState run?"), L("Uma vez, quando o State nasce.", "Once, when the State is created.")]),
   linha(L("O build de ontem passou e o de hoje quebrou, sem ninguém mexer no código. O pubspec.lock não está no git. Qual linha do pubspec.yaml deixou isso acontecer?", "Yesterday's build passed and today's broke, with nobody touching the code. pubspec.lock isn't in git. Which pubspec.yaml line let that happen?"),
     "name: kora_servicos\nenvironment:\n  sdk: ^3.14.0\ndependencies:\n  flutter:\n    sdk: flutter\n  http: any\n  go_router: ^14.8.1\n  shared_preferences: ^2.5.3",
     7,
     L("`http: any` aceita **qualquer** versão, inclusive uma 2.0 que quebra a API. Sem o pubspec.lock no git, cada máquina resolve de novo e pega a mais nova. Duas correções: restrição com `^` e o **pubspec.lock no repositório** de todo app (pacote publicado é que não versiona o lock).",
       "`http: any` accepts **any** version, including a 2.0 that breaks the API. Without pubspec.lock in git, each machine resolves again and picks the newest. Two fixes: a `^` constraint and **pubspec.lock in the repository** for every app (only published packages leave the lock out)."),
     [L("Qual restrição não tem teto?", "Which constraint has no ceiling?"), L("Pense no que cada restrição deixa o pub escolher amanhã, sem ninguém editar o arquivo.", "Think about what each constraint lets pub pick tomorrow, without anyone editing the file.")],
     porques={3: L("`^3.14.0` limita o SDK do Dart; não é o que mudou de ontem para hoje.", "`^3.14.0` limits the Dart SDK; that's not what changed since yesterday."),
              8: L("`^14.8.1` não deixa passar a 15, que quebraria.", "`^14.8.1` won't let 15 through, which would break.")})],
  resumo=L("O protótipo do Pipo é só para iPhone, e a vila usa quase toda Android.", "Pipo's prototype is iPhone-only, and nearly all the village uses Android.")))

FLAVOR_INI = r"""/// Confere o arquivo de flavor que vai em --dart-define-from-file (ex.: config/prod.json).
/// Devolve a lista de problemas, na ordem: faltas, flavor, http, segredos.
///   'falta:FLAVOR' / 'falta:API_URL'  chave obrigatória ausente
///   'flavor'      FLAVOR não é dev, staging nem prod
///   'http'        API_URL não começa com https://
///   'segredo:X'   chave X parece segredo (tem SECRET ou SENHA no nome): não pode ir para o app
List<String> problemas(Map<String, String> cfg) {
  final p = <String>[];
  if (!cfg.containsKey('API_URL')) p.add('falta:API_URL');
  if (cfg['API_URL']!.startsWith('http')) {
    // tudo certo?
  } else {
    p.add('http');
  }
  return p;
}
"""
FLAVOR_SOL = r"""/// Confere o arquivo de flavor que vai em --dart-define-from-file (ex.: config/prod.json).
/// Devolve a lista de problemas, na ordem: faltas, flavor, http, segredos.
///   'falta:FLAVOR' / 'falta:API_URL'  chave obrigatória ausente
///   'flavor'      FLAVOR não é dev, staging nem prod
///   'http'        API_URL não começa com https://
///   'segredo:X'   chave X parece segredo (tem SECRET ou SENHA no nome): não pode ir para o app
List<String> problemas(Map<String, String> cfg) {
  final p = <String>[];
  for (final k in ['FLAVOR', 'API_URL']) {
    if (!cfg.containsKey(k)) p.add('falta:$k');
  }
  final flavor = cfg['FLAVOR'];
  if (flavor != null && !['dev', 'staging', 'prod'].contains(flavor)) p.add('flavor');
  final url = cfg['API_URL'];
  if (url != null && !url.startsWith('https://')) p.add('http');
  for (final k in cfg.keys) {
    final nome = k.toUpperCase();
    if (nome.contains('SECRET') || nome.contains('SENHA')) p.add('segredo:$k');
  }
  return p;
}
"""
COLA_MAPA = nota(L("`Map<String, String>` guarda pares chave e valor: `cfg['API_URL']` lê (dá `null` se não existir), `cfg.containsKey('X')` pergunta se a chave existe e `for (final k in cfg.keys)` percorre as chaves. Texto tem `startsWith`, `contains` e `toUpperCase()`. `lista.add(x)` acrescenta no fim. `!` em `x!` diz “confie, não é nulo”, e quebra o programa se for.",
                   "`Map<String, String>` stores key and value pairs: `cfg['API_URL']` reads (gives `null` if missing), `cfg.containsKey('X')` asks whether the key exists and `for (final k in cfg.keys)` walks the keys. Strings have `startsWith`, `contains` and `toUpperCase()`. `list.add(x)` appends at the end. `!` in `x!` says “trust me, it's not null”, and crashes the program if it is."),
                 L("Dart que este exercício usa", "Dart this exercise uses"))

M.append(missao("m01c", 1, L("Da bancada ao aparelho", "From the workbench to the phone"), "pipo",
  L("O Pipo já sabe que o app vai ser em Flutter. Abriu o terminal, digitou `flutter create app` e o projeto nasceu como **com.example.app**. A Koala para tudo: esse nome vai para a loja e não muda mais. Antes da primeira tela, a bancada precisa ficar de pé: identidade do app, ícone, ambientes de teste e produção, regras de estilo e o app rodando no celular da enfermeira.",
    "Pipo already knows the app will be built in Flutter. He opened the terminal, typed `flutter create app` and the project was born as **com.example.app**. Koala stops everything: that name goes to the store and never changes again. Before the first screen, the workbench has to be set up: the app's identity, icon, test and production environments, style rules and the app running on the nurse's phone."),
  L("`flutter create --org br.gov.kora kora_servicos` cria o projeto com a identidade certa: **applicationId** no Android e **bundle id** no iOS, que a loja usa para reconhecer o app para sempre. O código Dart mora em **lib/**, os testes em **test/**, e **android/** e **ios/** são projetos nativos de verdade (manifesto, Info.plist, assinatura). O **pubspec.yaml** declara dependências, **assets** e fontes; ícone e tela de abertura saem de pacotes como **flutter_launcher_icons** e **flutter_native_splash**. **Flavors** separam dev e produção, e `--dart-define-from-file=config/prod.json` passa configuração ao Dart, mas **não guarda segredo**: tudo que vai no app pode ser lido por quem o instala. **analysis_options.yaml** com **flutter_lints** e `dart format` acabam com briga de estilo. No celular: modo desenvolvedor, depuração USB ou Wi-Fi e `flutter devices`.",
    "`flutter create --org br.gov.kora kora_servicos` creates the project with the right identity: the **applicationId** on Android and the **bundle id** on iOS, which the store uses to recognise the app forever. Dart code lives in **lib/**, tests in **test/**, and **android/** and **ios/** are real native projects (manifest, Info.plist, signing). **pubspec.yaml** declares dependencies, **assets** and fonts; the icon and launch screen come from packages like **flutter_launcher_icons** and **flutter_native_splash**. **Flavors** separate dev and production, and `--dart-define-from-file=config/prod.json` passes configuration to Dart, but **keeps no secrets**: anything shipped in the app can be read by whoever installs it. **analysis_options.yaml** with **flutter_lints** and `dart format` end style arguments. On the phone: developer mode, USB or Wi-Fi debugging and `flutter devices`."),
  [termo(L("applicationId e bundle id", "applicationId and bundle id"), L("O nome único do app na loja (ex.: br.gov.kora.servicos). Trocar depois de publicar é publicar outro app.", "The app's unique store name (e.g. br.gov.kora.servicos). Changing it after publishing means publishing another app.")),
   termo(L("Flavor", "Flavor"), L("Variante do mesmo app (dev, staging, prod) com id, nome e configuração próprios.", "A variant of the same app (dev, staging, prod) with its own id, name and configuration.")),
   termo(L("Lint", "Lint"), L("Regra automática que o `flutter analyze` confere no código, como “use const quando der”.", "An automatic rule `flutter analyze` checks in the code, like “use const when you can”."))],
  [ordenar(L("Ponha em ordem o caminho do zero até o app rodando no celular da enfermeira.", "Put in order the path from scratch to the app running on the nurse's phone."),
     [L("Criar o projeto com flutter create --org br.gov.kora kora_servicos", "Create the project with flutter create --org br.gov.kora kora_servicos"),
      L("Acertar o pubspec: dependências, assets, ícone e tela de abertura", "Set up pubspec: dependencies, assets, icon and launch screen"),
      L("Ligar o modo desenvolvedor e a depuração USB no celular", "Turn on developer mode and USB debugging on the phone"),
      L("Conectar o cabo e conferir que ele aparece em flutter devices", "Plug in the cable and check that it shows up in flutter devices"),
      L("Rodar flutter run com o flavor dev naquele aparelho", "Run flutter run with the dev flavor on that device")],
     L("A identidade vem primeiro porque não muda depois. O pubspec define o que o app leva. O celular só aceita o app depois de liberar a depuração, e o `flutter devices` confirma que o computador o enxerga (se não aparecer, é cabo, driver ou a autorização na tela do celular). Por último, `flutter run --flavor dev` instala a versão de teste.",
       "Identity comes first because it doesn't change later. The pubspec defines what the app carries. The phone only accepts the app after debugging is enabled, and `flutter devices` confirms the computer sees it (if it doesn't, it's the cable, the driver or the authorisation prompt on the phone). Finally, `flutter run --flavor dev` installs the test build."),
     [L("O que não dá para mudar depois vem antes de tudo.", "What can't change later comes before everything."),
      L("O computador só enxerga o celular depois que ele libera a depuração.", "The computer only sees the phone after it allows debugging.")]),
   escolha(L("O app foi para o teste interno do Play como com.example.app. O Pipo quer trocar para br.gov.kora.servicos antes de abrir para o público. O que muda?", "The app went to Play internal testing as com.example.app. Pipo wants to switch to br.gov.kora.servicos before opening it to the public. What changes?"),
     [(L("A loja trata como outro app: cria uma ficha nova, e quem testou não recebe a atualização", "The store treats it as another app: a new listing, and testers won't get the update"), True, L("Isso: o id é a identidade do app. Ainda dá para trocar agora, porque só a equipe instalou; depois do público, não.", "Yes: the id is the app's identity. It can still be changed now, since only the team installed it; after going public, it can't.")),
      (L("Nada para quem já instalou, porque a loja reconhece o app pela chave de assinatura dele", "Nothing for those who installed it, because the store recognises the app by its signing key"), False, L("A assinatura prova quem publicou, mas quem identifica o app é o applicationId.", "The signature proves who published it, but the applicationId is what identifies the app.")),
      (L("Só o nome que aparece embaixo do ícone; o id é interno e pode mudar em qualquer versão", "Only the name under the icon; the id is internal and can change in any version"), False, L("O nome embaixo do ícone (label) muda à vontade; o id não.", "The name under the icon (label) can change freely; the id can't."))],
     L("**applicationId** (Android) e **bundle id** (iOS) são a identidade do app na loja, no sistema e nos dados guardados no aparelho. Trocar depois de publicar = app novo, sem as avaliações, sem os usuários e sem os dados de quem já usa. Por isso o `--org` certo vai no `flutter create`, e o `com.example` nunca chega à loja (o Play recusa esse prefixo).",
       "The **applicationId** (Android) and **bundle id** (iOS) are the app's identity in the store, in the system and in the data stored on the device. Changing it after publishing = a new app, without the reviews, the users or the existing users' data. That's why the right `--org` goes in `flutter create`, and `com.example` never reaches the store (Play rejects that prefix)."),
     [L("O que a loja usa para saber que a versão 2 é do mesmo app da versão 1?", "What does the store use to know version 2 belongs to the same app as version 1?"),
      L("Separe o nome que a pessoa vê do nome que o sistema usa.", "Separate the name the person sees from the name the system uses.")]),
   linha(L("O logo da padaria não aparece no app: `Image.asset('assets/img/logo.png')` dá “Unable to load asset”. O arquivo existe. Qual linha do pubspec.yaml está no lugar errado?", "The bakery logo doesn't show in the app: `Image.asset('assets/img/logo.png')` gives “Unable to load asset”. The file exists. Which pubspec.yaml line is in the wrong place?"),
     "name: kora_servicos\nversion: 1.0.0+1\nenvironment:\n  sdk: ^3.14.0\ndependencies:\n  flutter:\n    sdk: flutter\n  http: ^1.4.2\nassets:\n  - assets/img/\nflutter:\n  uses-material-design: true",
     9,
     L("`assets:` precisa ficar **dentro** da seção `flutter:`, com recuo (`flutter:` e embaixo `  assets:` e `    - assets/img/`). Na raiz do arquivo, o Flutter simplesmente ignora a chave, e o arquivo não entra no pacote do app. YAML é recuo: dois espaços mudam o significado.",
       "`assets:` must sit **inside** the `flutter:` section, indented (`flutter:` and below it `  assets:` and `    - assets/img/`). At the file's root, Flutter just ignores the key, and the file isn't bundled into the app. YAML is indentation: two spaces change the meaning."),
     [L("Em que seção do pubspec o Flutter procura a lista de arquivos do app?", "Which pubspec section does Flutter look in for the app's file list?"),
      L("Em YAML, o recuo decide a qual seção cada chave pertence.", "In YAML, indentation decides which section each key belongs to.")],
     porques={10: L("A pasta listada está certa; o problema é a chave acima dela.", "The listed folder is right; the problem is the key above it."),
              11: L("A seção flutter: está certa; o assets é que ficou fora dela.", "The flutter: section is right; it's assets that ended up outside it.")}),
   classificar(L("O app do posto vai ter flavors dev e prod. O que pode ir no arquivo do --dart-define-from-file e o que nunca vai para o app?", "The health centre app will have dev and prod flavors. What can go in the --dart-define-from-file file and what never goes in the app?"),
     [("app", L("Pode ir no app", "Can go in the app")), ("servidor", L("Fica só no servidor", "Stays on the server only"))],
     [(L("O endereço da API de produção", "The production API address"), "app"),
      (L("O nome do flavor, para mostrar uma faixa “DEV”", "The flavor name, to show a “DEV” banner"), "app"),
      (L("A chave do Maps restrita ao id do app", "The Maps key restricted to the app's id"), "app"),
      (L("A senha do banco de dados do posto", "The health centre's database password"), "servidor"),
      (L("A chave privada da conta de serviço do Firebase", "The Firebase service account private key"), "servidor"),
      (L("O token da API de SMS que manda os lembretes", "The SMS API token that sends the reminders"), "servidor")],
     L("Tudo que vai no app pode ser extraído do arquivo instalado em minutos, com dart-define, ofuscação ou não. Configuração pública (URL, nome do flavor, chave de cliente **restrita** ao app no console do serviço) pode ir. Credencial que dá poder (banco, conta de serviço, token que manda SMS e gasta dinheiro) fica no servidor; o app pede ao servidor, que confere quem é a pessoa.",
       "Anything shipped in the app can be extracted from the installed file in minutes, dart-define, obfuscation or not. Public configuration (URL, flavor name, a client key **restricted** to the app in the service's console) can go in. Credentials that grant power (database, service account, a token that sends SMS and costs money) stay on the server; the app asks the server, which checks who the person is."),
     [L("Pergunte: se um estranho ler este valor do app instalado, o que ele consegue fazer?", "Ask: if a stranger reads this value from the installed app, what can they do?"),
      L("Chave restrita ao app no console do serviço é pública por desenho.", "A key restricted to the app in the service's console is public by design.")]),
   dart(L("Antes de cada build de produção, o CI confere o arquivo de flavor. Corrija **problemas(cfg)** para seguir o comentário: as duas chaves obrigatórias, o FLAVOR válido, a URL com **https://** e nenhuma chave com cara de segredo. Hoje ela quebra quando falta a API_URL e aceita `http://`.",
          "Before every production build, CI checks the flavor file. Fix **problemas(cfg)** to follow the comment: both required keys, a valid FLAVOR, the URL with **https://** and no key that looks like a secret. Today it crashes when API_URL is missing and accepts `http://`."),
     FLAVOR_INI,
     [teste(L("arquivo certo: nenhum problema", "correct file: no problems"), "problemas({'FLAVOR': 'prod', 'API_URL': 'https://api.kora.gov.br'})", "[]"),
      teste(L("sem a URL: avisa, sem quebrar", "no URL: reports it, without crashing"), "problemas({'FLAVOR': 'dev'})", "[falta:API_URL]"),
      teste(L("vazio: as duas faltas, na ordem", "empty: both missing, in order"), "problemas({})", "[falta:FLAVOR, falta:API_URL]"),
      teste(L("http:// não serve", "http:// won't do"), "problemas({'FLAVOR': 'prod', 'API_URL': 'http://api.kora.gov.br'})", "[http]"),
      teste(L("flavor inventado", "made-up flavor"), "problemas({'FLAVOR': 'producao', 'API_URL': 'https://api.kora.gov.br'})", "[flavor]"),
      teste(L("segredo no arquivo do app", "secret in the app's file"), "problemas({'FLAVOR': 'prod', 'API_URL': 'https://x.br', 'DB_SENHA': '123', 'stripe_secret': 'sk'})", "[segredo:DB_SENHA, segredo:stripe_secret]")],
     FLAVOR_SOL,
     L("Três ideias de bancada num exercício. **Chave pode faltar**: `cfg['API_URL']!` quebra o build com um erro sem explicação; leia como `String?` e trate o nulo. **https** é obrigatório (no Android, tráfego em texto puro é bloqueado por padrão desde o Android 9; no iOS, o ATS faz o mesmo). E **segredo não vai para o app**: o CI recusar o arquivo é o jeito barato de ninguém esquecer.",
       "Three workbench ideas in one exercise. **A key may be missing**: `cfg['API_URL']!` breaks the build with an unexplained error; read it as `String?` and handle null. **https** is mandatory (on Android, cleartext traffic is blocked by default since Android 9; on iOS, ATS does the same). And **secrets don't go in the app**: CI rejecting the file is the cheap way to make sure nobody forgets."),
     [L("Leia o comentário como uma lista de conferências e faça uma por vez, na ordem pedida.", "Read the comment as a list of checks and do one at a time, in the order asked."),
      L("Ler uma chave que pode faltar devolve um valor que pode ser nulo; teste isso antes de perguntar como o texto começa. Para os segredos, percorra todas as chaves e olhe o nome de cada uma sem ligar para maiúsculas.", "Reading a key that may be missing returns a value that may be null; check that before asking how the text starts. For secrets, walk every key and look at each name regardless of case.")],
     contexto=COLA_MAPA,
     proibe=[regra_codigo(r"!\.", "Sem `!` para ler uma chave que pode faltar.", "No `!` to read a key that may be missing.")]),
   escolha(L("A enfermeira quer testar o app no celular dela hoje à tarde. O Pipo rodou flutter build appbundle e mandou o arquivo .aab pelo WhatsApp. Por que não instala?", "The nurse wants to test the app on her phone this afternoon. Pipo ran flutter build appbundle and sent the .aab file over WhatsApp. Why won't it install?"),
     [(L("O .aab é para a loja montar os APKs de cada aparelho; para instalar direto, gere um APK", "The .aab is for the store to build per-device APKs; to install directly, build an APK"), True, L("Isso: `flutter build apk`, ou melhor, uma faixa de teste interno no Play.", "Yes: `flutter build apk`, or better, an internal testing track on Play.")),
      (L("Falta assinar o .aab com a chave de upload, e o Android recusa instalar arquivo sem assinatura", "The .aab still needs signing with the upload key, and Android refuses to install an unsigned file"), False, L("Assinatura importa, mas mesmo assinado o .aab não é instalável: ele é formato de publicação.", "Signing matters, but even signed, an .aab isn't installable: it's a publishing format.")),
      (L("O build saiu em modo debug, e o Android só instala app de fora da loja se for release", "The build came out in debug mode, and Android only sideloads apps built in release"), False, L("`build appbundle` já sai em release; e o Android instala APK debug normalmente.", "`build appbundle` already builds in release; and Android installs a debug APK just fine."))],
     L("**Android App Bundle (.aab)** é o formato que o Play exige: a loja gera dele APKs otimizados para cada aparelho. Ele não é instalável direto. Para um teste rápido no aparelho: `flutter run` com o cabo, `flutter build apk --debug` (ou `--release` assinado) ou, o mais profissional, o **teste interno** do Play, que entrega o .aab de verdade para até 100 pessoas em minutos.",
       "The **Android App Bundle (.aab)** is the format Play requires: the store generates per-device optimised APKs from it. It isn't directly installable. For a quick test on a device: `flutter run` with the cable, `flutter build apk --debug` (or a signed `--release`) or, the most professional option, Play **internal testing**, which delivers the real .aab to up to 100 people in minutes."),
     [L("Quem transforma o .aab em algo que o celular instala?", "Who turns the .aab into something the phone can install?"),
      L("Existe outro formato que o próprio build sabe gerar.", "There's another format the build itself can produce.")]),
   escolha(L("Chegou a segunda pessoa na equipe, e os PRs viraram discussão de aspas, vírgula e recuo. O que a Koala propõe?", "A second person joined the team, and pull requests turned into arguments over quotes, commas and indentation. What does Koala propose?"),
     [(L("analysis_options.yaml com flutter_lints, e o CI rodando flutter analyze e dart format", "analysis_options.yaml with flutter_lints, and CI running flutter analyze and dart format"), True, L("Isso: a máquina decide o estilo e a revisão fala do que importa.", "Yes: the machine settles style and review talks about what matters.")),
      (L("Um documento de estilo na wiki do projeto, revisado com cuidado em cada pull request", "A style document on the project wiki, carefully reviewed in every pull request"), False, L("Documento sem verificação automática vira a mesma discussão, só que com link.", "A document with no automatic check becomes the same argument, just with a link.")),
      (L("Desligar as mensagens do analisador no editor, para cada pessoa usar o próprio estilo", "Turn off the analyser messages in the editor, so each person can use their own style"), False, L("Os avisos do analisador pegam bugs também, não só estilo.", "The analyser's warnings catch bugs too, not just style."))],
     L("`include: package:flutter_lints/flutter.yaml` liga as regras recomendadas; `flutter analyze` confere; `dart format --output=none --set-exit-if-changed .` faz o CI falhar se alguém não formatou. Estilo vira assunto resolvido, e o analisador ainda pega erro de verdade (await esquecido, variável não usada, BuildContext depois de await).",
       "`include: package:flutter_lints/flutter.yaml` turns on the recommended rules; `flutter analyze` checks; `dart format --output=none --set-exit-if-changed .` makes CI fail if someone didn't format. Style becomes a settled matter, and the analyser still catches real bugs (a forgotten await, an unused variable, BuildContext after an await)."),
     [L("O que resolve a discussão sem depender de ninguém lembrar?", "What settles the argument without depending on anyone remembering?"),
      L("Formatação e regras conferidas por uma ferramenta, no CI.", "Formatting and rules checked by a tool, in CI.")])],
  escolha(L("Caso novo: o app da farmácia tem os flavors dev e prod. A farmacêutica instalou os dois no mesmo celular, e um sempre substitui o outro. Por quê?", "New case: the pharmacy app has dev and prod flavors. The pharmacist installed both on the same phone, and one always replaces the other. Why?"),
     [(L("Os dois flavors têm o mesmo applicationId; o dev precisa de um sufixo, como .dev", "Both flavors share the same applicationId; dev needs a suffix, like .dev"), True, L("Isso: `applicationIdSuffix \".dev\"` no Android e um bundle id próprio no iOS.", "Yes: `applicationIdSuffix \".dev\"` on Android and a bundle id of its own on iOS.")),
      (L("O Android só deixa um app de cada desenvolvedor instalado quando ele vem de fora da loja", "Android only allows one app per developer to be installed when it comes from outside the store"), False, L("Não existe esse limite; o sistema compara o id do app.", "There's no such limit; the system compares the app id.")),
      (L("Os dois usam o mesmo nome embaixo do ícone, e o sistema pensa que são o mesmo app", "Both use the same name under the icon, and the system thinks they're the same app"), False, L("O nome visível não identifica o app; dá até para ter dois com o mesmo nome.", "The visible name doesn't identify the app; you can even have two with the same name."))],
     L("Para o sistema, app é o **id**. Flavor que deve conviver no mesmo aparelho precisa de id próprio (`br.gov.kora.farmacia.dev`), e de preferência ícone e nome diferentes, para ninguém testar em produção sem querer.",
       "To the system, an app is its **id**. A flavor meant to coexist on the same device needs its own id (`br.gov.kora.farmacia.dev`), and preferably a different icon and name, so nobody tests in production by mistake."),
     [L("Como o Android decide que um app novo é atualização de um antigo?", "How does Android decide that a new app is an update to an old one?"),
      L("Compare os ids dos dois flavors.", "Compare the two flavors' ids.")]),
  L("A bancada vem antes da tela: **id definitivo** no create, pubspec com assets na seção certa, **flavors** com id próprio, configuração por `--dart-define-from-file` sem **nenhum segredo**, lints e formatação no CI, e o app rodando num aparelho de verdade.", "The workbench comes before the screen: a **final id** at create time, pubspec with assets in the right section, **flavors** with their own id, configuration through `--dart-define-from-file` with **no secrets**, lints and formatting in CI, and the app running on a real device."),
  [escolha(L("O Pipo pôs a chave do serviço de pagamentos em config/prod.json, passada por --dart-define-from-file, e diz que está seguro porque o arquivo não vai para o git. O que a Koala responde?", "Pipo put the payment service key in config/prod.json, passed through --dart-define-from-file, and says it's safe because the file isn't in git. What does Koala reply?"),
     [(L("A chave vai compilada dentro do app, e quem instalar consegue extrair; ela mora no servidor", "The key is compiled into the app, and anyone who installs it can extract it; it lives on the server"), True, L("Isso: fora do git não é fora do app.", "Yes: out of git isn't out of the app.")),
      (L("Está seguro desde que o build de release use --obfuscate, que impede ler os valores", "It's safe as long as the release build uses --obfuscate, which stops the values being read"), False, L("Ofuscar troca nomes de classes e funções; os textos continuam no binário.", "Obfuscation renames classes and functions; the strings stay in the binary.")),
      (L("Está seguro, porque o --dart-define cifra os valores com a chave de assinatura do app", "It's safe, because --dart-define encrypts the values with the app's signing key"), False, L("O dart-define não cifra nada; os valores viram constantes comuns no código.", "dart-define encrypts nothing; the values become plain constants in the code."))],
     L("Tirar do git protege o repositório, não o app: o valor é compilado no binário e sai com um extrator de strings.", "Keeping it out of git protects the repository, not the app: the value is compiled into the binary and comes out with a string extractor."),
     [L("Onde o valor do dart-define está quando o app chega no celular?", "Where is the dart-define value once the app reaches the phone?"), L("Ofuscar nomes não esconde textos.", "Renaming symbols doesn't hide strings.")]),
   linha(L("Depois que a equipe ligou os lints, o flutter analyze nunca mais acusou nada, nem um await esquecido. Qual linha do analysis_options.yaml explica isso?", "After the team turned on lints, flutter analyze never flagged anything again, not even a forgotten await. Which analysis_options.yaml line explains it?"),
     "include: package:flutter_lints/flutter.yaml\n\nanalyzer:\n  exclude:\n    - lib/**\n    - build/**\n\nlinter:\n  rules:\n    unawaited_futures: true",
     5,
     L("`lib/**` em `exclude` tira **todo o código do app** da análise: o analyze passa porque não olha nada. Excluir `build/**` e arquivos gerados (`**/*.g.dart`) é normal; o código da `lib` nunca.",
       "`lib/**` under `exclude` removes **all of the app's code** from analysis: analyze passes because it looks at nothing. Excluding `build/**` and generated files (`**/*.g.dart`) is normal; the `lib` code, never."),
     [L("O que o analisador está deixando de olhar?", "What is the analyser skipping?"), L("Onde mora o código do app? Confira se essa pasta está entre as que o analisador lê.", "Where does the app's code live? Check whether that folder is among the ones the analyzer reads.")],
     porques={6: L("Excluir build/ está certo: é tudo gerado.", "Excluding build/ is right: it's all generated."),
              1: L("Incluir as regras do flutter_lints é o começo certo.", "Including the flutter_lints rules is the right start.")})],
  resumo=L("O projeto nasceu como com.example.app, e esse nome iria para a loja para sempre.", "The project was born as com.example.app, and that name would go to the store forever.")))

# ======================= Mundo 2 · Screens =======================
LINHA_INI = r"""import 'package:material_ui/material_ui.dart';

class LinhaPao extends StatelessWidget {
  const LinhaPao({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Pães do dia')),
      body: Column(
        children: [
          Row(
            children: [
              const CircleAvatar(radius: 20, child: Icon(Icons.bakery_dining)),
              const Text('Pão de fermentação natural com castanha-do-pará, 500 g'),
              IconButton(icon: const Icon(Icons.add), onPressed: () {}),
            ],
          ),
        ],
      ),
    );
  }
}
"""
LINHA_SOL = r"""import 'package:material_ui/material_ui.dart';

class LinhaPao extends StatelessWidget {
  const LinhaPao({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Pães do dia')),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
            child: Row(
              children: [
                const CircleAvatar(radius: 20, child: Icon(Icons.bakery_dining)),
                const SizedBox(width: 12),
                const Expanded(
                  child: Text(
                    'Pão de fermentação natural com castanha-do-pará, 500 g',
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis,
                  ),
                ),
                IconButton(
                  icon: const Icon(Icons.add),
                  tooltip: 'Adicionar ao carrinho',
                  onPressed: () {},
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
"""
LISTA_INI = r"""import 'package:material_ui/material_ui.dart';

class ListaDoDia extends StatelessWidget {
  const ListaDoDia({super.key});

  static const paes = ['Pão francês', 'Pão de queijo', 'Broa de milho', 'Sonho', 'Pão de forma', 'Rosca de coco'];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Encomendas de hoje')),
      body: Column(
        children: [
          const Padding(
            padding: EdgeInsets.all(16),
            child: Text('312 encomendas para retirar até as 18h'),
          ),
          ListView(
            children: [
              for (var i = 0; i < 312; i++)
                ListTile(
                  title: Text('Encomenda ${i + 1}'),
                  subtitle: Text(paes[i % paes.length]),
                ),
            ],
          ),
        ],
      ),
    );
  }
}
"""
LISTA_SOL = r"""import 'package:material_ui/material_ui.dart';

class ListaDoDia extends StatelessWidget {
  const ListaDoDia({super.key});

  static const paes = ['Pão francês', 'Pão de queijo', 'Broa de milho', 'Sonho', 'Pão de forma', 'Rosca de coco'];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Encomendas de hoje')),
      body: Column(
        children: [
          const Padding(
            padding: EdgeInsets.all(16),
            child: Text('312 encomendas para retirar até as 18h'),
          ),
          Expanded(
            child: ListView.builder(
              itemCount: 312,
              itemBuilder: (context, i) => ListTile(
                title: Text('Encomenda ${i + 1}'),
                subtitle: Text(paes[i % paes.length]),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
"""

M.append(missao("m02a", 2, L("A linha que estoura", "The row that overflows"), "lurdes",
  L("A Dona Lurdes abriu o protótipo da padaria no celular dela e chamou a Koala: “Tem uma faixa amarela e preta do lado do pão. E o botão de mais sumiu.” Depois abriu a lista de encomendas e a tela ficou branca. Dois dos erros mais famosos do Flutter numa manhã só: **RenderFlex overflowed** e **unbounded height**.",
    "Dona Lurdes opened the bakery prototype on her phone and called Koala: “There's a yellow and black stripe next to the bread. And the plus button is gone.” Then she opened the orders list and the screen went blank. Two of Flutter's most famous errors in a single morning: **RenderFlex overflowed** and **unbounded height**."),
  L("O layout do Flutter segue uma regra: **as restrições descem, os tamanhos sobem, e o pai decide a posição**. Cada widget recebe do pai um mínimo e um máximo de largura e altura, escolhe o próprio tamanho dentro disso e avisa o pai. A **Row** dá aos filhos largura **sem limite** no eixo dela, e a **Column** dá altura sem limite. Se a soma passar da tela, estoura; se um filho quer “ocupar tudo” (como um ListView) e tudo é infinito, dá erro. **Expanded** e **Flexible** entregam ao filho só o espaço que sobrou.",
    "Flutter layout follows one rule: **constraints go down, sizes go up, and the parent sets the position**. Each widget gets a minimum and maximum width and height from its parent, picks its own size within that and tells the parent. A **Row** gives its children **unbounded** width along its axis, and a **Column** gives unbounded height. If the total exceeds the screen, it overflows; if a child wants to “fill everything” (like a ListView) and everything is infinite, it errors. **Expanded** and **Flexible** give the child only the space left over."),
  [termo(L("Restrições", "Constraints"), L("Mínimo e máximo de largura e altura que o pai passa ao filho.", "The minimum and maximum width and height a parent passes to its child.")),
   termo(L("Expanded", "Expanded"), L("Faz o filho de uma Row ou Column ocupar todo o espaço que sobra (é um Flexible com fit: FlexFit.tight).", "Makes a Row or Column child take all the remaining space (it's a Flexible with fit: FlexFit.tight).")),
   termo(L("ListView.builder", "ListView.builder"), L("Lista preguiçosa: só constrói os itens que aparecem na tela, mais uma pequena margem.", "A lazy list: it only builds the items on screen, plus a small margin."))],
  [ordenar(L("Ponha em ordem o que acontece quando o Flutter monta esta Row.", "Put in order what happens when Flutter lays out this Row."),
     [L("A tela passa à Row: largura máxima de 360 px", "The screen tells the Row: maximum width 360 px"),
      L("A Row mede primeiro os filhos sem Expanded (avatar e botão)", "The Row first measures the children without Expanded (avatar and button)"),
      L("A Row entrega ao filho com Expanded a largura que sobrou", "The Row gives the Expanded child the remaining width"),
      L("Cada filho devolve o tamanho que escolheu dentro do limite", "Each child returns the size it chose within the limit"),
      L("A Row posiciona os filhos lado a lado e informa o próprio tamanho", "The Row positions the children side by side and reports its own size")],
     L("Restrição desce (360 px), os filhos fixos são medidos, o Expanded recebe a sobra, os tamanhos sobem e o pai posiciona. É sempre esse caminho, em todo widget.",
       "The constraint goes down (360 px), fixed children are measured, Expanded gets what's left, sizes go up and the parent positions. It's always this path, for every widget."),
     [L("Começa pelo limite que vem de cima.", "It starts with the limit coming from above."),
      L("O Expanded só pode receber a sobra depois que os outros foram medidos.", "Expanded can only get what's left after the others are measured.")]),
   linha(L("Qual linha causa a faixa amarela na tela da Dona Lurdes?", "Which line causes the yellow stripe on Dona Lurdes's screen?"),
     "Row(\n  children: [\n    const CircleAvatar(radius: 20),\n    const SizedBox(width: 12),\n    Text(produto.nome),\n    const SizedBox(width: 12),\n    IconButton(onPressed: adicionar, icon: const Icon(Icons.add)),\n  ],\n)",
     5,
     L("Na Row, o **Text** recebe largura sem limite e mede o nome inteiro numa linha só (uns 460 px). Somado ao avatar e ao botão, passa da tela. O texto não quebra porque ninguém disse a ele qual é a largura máxima.",
       "In a Row, the **Text** gets unbounded width and measures the whole name on one line (about 460 px). Added to the avatar and button, it exceeds the screen. The text doesn't wrap because nobody told it the maximum width."),
     [L("Qual filho tem tamanho que depende do conteúdo?", "Which child's size depends on its content?"),
      L("Dentro de uma Row, que largura chega a cada filho que não tem Expanded?", "Inside a Row, what width reaches each child without an Expanded?")],
     porques={7: L("O botão tem 48 px fixos; ele só é empurrado para fora.", "The button is a fixed 48 px; it just gets pushed out."),
              1: L("A Row está certa; ela só não limita a largura dos filhos.", "The Row is fine; it just doesn't limit its children's width.")}),
   lab(L("Conserte a linha: nenhuma largura pode estourar, e o nome do pão precisa caber numa linha só.", "Fix the row: no width may overflow, and the loaf's name must fit on a single line."),
     "linha", ["envolver", "corte"], {"envolver": "nada", "corte": "nenhum"}, ["sem_estouro", "uma_linha"], {"envolver": "Expanded", "corte": "ellipsis"},
     L("**Expanded** entrega ao Text só a largura que sobra; com **maxLines: 1** e **TextOverflow.ellipsis**, o nome que não cabe termina em reticências. Sem Expanded, a reticência não tem limite para cortar; com SizedBox fixo, 320 px ainda estoura.",
       "**Expanded** gives the Text only the remaining width; with **maxLines: 1** and **TextOverflow.ellipsis**, a name that doesn't fit ends in an ellipsis. Without Expanded, the ellipsis has no limit to cut at; with a fixed SizedBox, 320 px still overflows."),
     [L("Primeiro limite a largura do texto; depois decida o que fazer com o que não cabe.", "First limit the text's width; then decide what to do with what doesn't fit."),
      L("Expanded mais reticências.", "Expanded plus ellipsis.")]),
   tela(L("Agora escreva você. Conserte a **LinhaPao** de verdade: nada pode estourar em 320 e 412 px, nem com a letra do sistema em 200%. O nome pode ocupar até 2 linhas e terminar em reticências, e o botão de mais precisa dizer ao leitor de tela o que faz (hoje o TalkBack lê só “botão”).",
          "Now you write it. Fix **LinhaPao** for real: nothing may overflow at 320 and 412 px, not even with system text at 200%. The name may take up to 2 lines and end in an ellipsis, and the plus button must tell the screen reader what it does (today TalkBack just reads “button”)."),
     LINHA_INI, "LinhaPao",
     [{"tipo": "sem_estouro", "larguras": [320, 412]},
      {"tipo": "sem_estouro", "larguras": [320], "escala": 2},
      {"tipo": "existe", "filtro": {"w": "Expanded"}, "rotulo": L("O nome recebe só a largura que sobra (Expanded).", "The name only gets the remaining width (Expanded).")},
      {"tipo": "existe", "filtro": {"w": "Text", "overflow": "ellipsis"}, "rotulo": L("O nome que não cabe termina em reticências.", "A name that doesn't fit ends in an ellipsis.")},
      {"tipo": "existe", "filtro": {"w": "Text", "maxLines": 2}, "rotulo": L("O nome ocupa no máximo 2 linhas.", "The name takes at most 2 lines.")},
      {"tipo": "rotulos"}],
     LINHA_SOL,
     L("**Expanded** em volta do Text transforma “largura sem limite” em “a largura que sobra”, e aí **maxLines: 2** com **TextOverflow.ellipsis** tem onde cortar. O **tooltip** do IconButton vira o rótulo que o leitor de tela fala (“Adicionar ao carrinho, botão”) e aparece num toque longo. O Padding e o SizedBox de 12 px não consertam nada sozinhos, mas tiram o conteúdo da borda e separam o avatar do texto.",
       "**Expanded** around the Text turns “unbounded width” into “the remaining width”, and then **maxLines: 2** with **TextOverflow.ellipsis** has somewhere to cut. The IconButton's **tooltip** becomes the label the screen reader speaks (“Add to cart, button”) and shows on a long press. The Padding and the 12 px SizedBox don't fix anything on their own, but they keep content off the edge and separate the avatar from the text."),
     [L("O Text precisa de um limite de largura; quem dá esse limite dentro de uma Row?", "The Text needs a width limit; what gives that limit inside a Row?"),
      L("São três pedidos diferentes: um limite de largura, um jeito de cortar o que sobra e um texto para o leitor de tela. Na oficina você já viu os dois primeiros; o terceiro é um parâmetro do próprio IconButton.", "There are three separate asks: a width limit, a way to cut what's left over and a text for the screen reader. You saw the first two in the workshop; the third is a parameter of the IconButton itself.")],
     contexto=nota(L("Desde o Flutter 3.50, os widgets do Material moram no pacote **material_ui**: no app, `flutter pub add material_ui` põe a dependência no pubspec e o import vira `package:material_ui/material_ui.dart`. O antigo `package:flutter/material.dart` ainda funciona, mas está obsoleto, e quase todo tutorial e resposta antiga ainda o usa: `dart fix --apply --code=migrate_design_widgets` troca os imports de um projeto inteiro. Os nomes dos widgets não mudaram.",
                     "Since Flutter 3.50, the Material widgets live in the **material_ui** package: in the app, `flutter pub add material_ui` adds the dependency to pubspec and the import becomes `package:material_ui/material_ui.dart`. The old `package:flutter/material.dart` still works but is deprecated, and almost every tutorial and older answer still uses it: `dart fix --apply --code=migrate_design_widgets` switches the imports across a whole project. The widget names didn't change."),
                   L("De onde vem o import", "Where the import comes from"))),
   escolha(L("Numa Column dentro de um Scaffold, o Pipo pôs um ListView. Na tela aparece: “Vertical viewport was given unbounded height”. Por quê?", "In a Column inside a Scaffold, Pipo put a ListView. The screen shows: “Vertical viewport was given unbounded height”. Why?"),
     [(L("A Column dá altura sem limite ao ListView, que quer ocupar o espaço todo e não sabe quanto é", "The Column gives the ListView unbounded height, and the list wants to fill all of it"), True, L("Isso: a lista precisa de um limite; Expanded em volta dela resolve.", "Yes: the list needs a limit; wrapping it in Expanded fixes it.")),
      (L("O ListView precisa de shrinkWrap: true quando fica dentro de uma Column com outros filhos", "A ListView needs shrinkWrap: true when it sits inside a Column with other children"), False, L("shrinkWrap faz o erro sumir, mas obriga a lista a medir todos os itens: com 300 encomendas, trava.", "shrinkWrap makes the error go away, but forces the list to measure every item: with 300 orders, it janks.")),
      (L("O Scaffold não aceita uma Column no body quando um dos filhos dela também sabe rolar", "Scaffold doesn't accept a Column as its body when one of the children can also scroll"), False, L("Aceita; o problema é a altura que a Column passa ao filho.", "It does; the problem is the height the Column passes to the child."))],
     L("É a mesma regra da Row, no outro eixo: a **Column não limita a altura** dos filhos. Um ListView quer ser tão alto quanto o espaço, e “sem limite” não é um número. **Expanded(child: ListView(...))** entrega a ele a altura que sobra. `shrinkWrap: true` é a armadilha clássica: compila, mas mede a lista inteira.",
       "It's the same rule as the Row, on the other axis: a **Column doesn't limit its children's height**. A ListView wants to be as tall as the space, and “unbounded” isn't a number. **Expanded(child: ListView(...))** gives it the remaining height. `shrinkWrap: true` is the classic trap: it compiles, but measures the whole list."),
     [L("O que a Column passa como altura máxima aos filhos?", "What does a Column pass as maximum height to its children?"),
      L("Infinito não é um tamanho que a lista consiga ocupar.", "Infinity isn't a size the list can fill.")]),
   tela(L("A lista de encomendas da Dona Lurdes tem 312 itens e deixa a tela branca. Conserte a **ListaDoDia**: a lista precisa ter altura definida e rolar abaixo do aviso, e não pode construir as 312 linhas de uma vez (no Moto E da padaria isso trava a abertura).",
          "Dona Lurdes's orders list has 312 items and leaves the screen blank. Fix **ListaDoDia**: the list must have a defined height and scroll below the notice, and it must not build all 312 rows at once (on the bakery's Moto E that freezes the launch)."),
     LISTA_INI, "ListaDoDia",
     [{"tipo": "rola"},
      {"tipo": "existe", "filtro": {"w": "ListView", "builder": True}, "rotulo": L("A lista usa ListView.builder.", "The list uses ListView.builder.")},
      {"tipo": "construidos_max", "max": 30},
      {"tipo": "textos", "textos": ["312 encomendas", "Encomenda 1"]},
      {"tipo": "sem_estouro", "larguras": [320, 412]}],
     LISTA_SOL,
     L("Dois consertos diferentes. **Expanded** dá ao ListView a altura que sobra embaixo do aviso: sem isso, a Column passa altura infinita e o Flutter recusa. **ListView.builder** com **itemCount** e **itemBuilder** só chama o builder para as linhas visíveis (mais uma margem pequena) e vai construindo enquanto a pessoa rola; o `ListView(children: [...])` cria os 312 ListTile antes de desenhar o primeiro quadro.",
       "Two different fixes. **Expanded** gives the ListView the height left below the notice: without it, the Column passes infinite height and Flutter refuses. **ListView.builder** with **itemCount** and **itemBuilder** only calls the builder for visible rows (plus a small margin) and keeps building as the person scrolls; `ListView(children: [...])` creates all 312 ListTiles before drawing the first frame."),
     [L("Dentro de uma Column, quanta altura a lista recebe? E quantas linhas ela monta no momento em que abre?", "Inside a Column, how much height does the list get? And how many rows does it build the moment it opens?"),
      L("A altura vem do mesmo widget que dividiu a sobra na Row, agora no eixo vertical. Para construir sob demanda, a lista precisa saber quantos itens existem e receber uma função que monta o item de número i.", "The height comes from the same widget that split the leftover in the Row, now on the vertical axis. To build on demand, the list needs to know how many items exist and get a function that builds item number i.")],
     proibe=[regra_codigo(r"shrinkWrap", "Sem shrinkWrap: ele faz a lista medir as 312 linhas.", "No shrinkWrap: it makes the list measure all 312 rows.")]),
   escolha(L("Na linha do pão, o nome às vezes é curto (“Sonho”). A Dona Lurdes quer o botão de mais **logo depois do nome**, e não lá na borda. O que trocar?", "In the bread row, the name is sometimes short (“Sonho”). Dona Lurdes wants the plus button **right after the name**, not out at the edge. What do you change?"),
     [(L("Expanded por Flexible: o texto pode ficar menor que a sobra, e o botão encosta nele", "Swap Expanded for Flexible: the text can stay smaller, and the button sits next to it"), True, L("Isso: Flexible usa FlexFit.loose, ocupa até a sobra mas não é obrigado.", "Yes: Flexible uses FlexFit.loose, taking up to the leftover but not forced to.")),
      (L("Tirar o Expanded e deixar o Text solto na Row, já que o nome curto cabe na tela", "Remove Expanded and leave the Text loose in the Row, since the short name fits on screen"), False, L("Funciona com “Sonho” e volta a estourar com o pão de castanha.", "It works with “Sonho” and overflows again with the nut loaf.")),
      (L("Pôr mainAxisAlignment: MainAxisAlignment.start na Row para juntar todos os filhos à esquerda", "Set mainAxisAlignment: MainAxisAlignment.start on the Row to pack all children to the left"), False, L("Start já é o padrão; com Expanded não sobra espaço para alinhar.", "Start is already the default; with Expanded there's no space left to align."))],
     L("**Expanded = Flexible(fit: FlexFit.tight)**: o filho fica exatamente com a sobra e empurra o botão para a borda. **Flexible** usa **FlexFit.loose**: o filho pode ocupar até a sobra, mas fica do tamanho do conteúdo se ele for menor. Nome curto, botão encostado; nome longo, ainda corta com reticências.",
       "**Expanded = Flexible(fit: FlexFit.tight)**: the child gets exactly the leftover and pushes the button to the edge. **Flexible** uses **FlexFit.loose**: the child may take up to the leftover, but stays content-sized if that's smaller. Short name, button alongside; long name, still cut with an ellipsis."),
     [L("Pense no nome curto: quem ocupa o espaço vazio entre o texto e o botão?", "Think of the short name: what fills the empty space between text and button?"),
      L("Um é tight, o outro é loose.", "One is tight, the other is loose.")])],
  linha(L("Caso novo: na farmácia, o cartão do remédio estoura em telas pequenas. Qual linha precisa mudar?", "New case: at the pharmacy, the medicine card overflows on small screens. Which line needs to change?"),
     "Row(\n  children: [\n    Image.asset('img/remedio.png', width: 64),\n    const SizedBox(width: 16),\n    Column(\n      crossAxisAlignment: CrossAxisAlignment.start,\n      children: [\n        Text(remedio.nome),\n        Text(remedio.posologia),\n      ],\n    ),\n  ],\n)",
     5,
     L("A **Column** dentro da Row recebe largura sem limite, e os textos dela medem a frase inteira. Envolver a Column em **Expanded** dá a ela a largura que sobra, e aí os Text quebram linha dentro desse limite.",
       "The **Column** inside the Row gets unbounded width, and its texts measure the whole sentence. Wrapping the Column in **Expanded** gives it the remaining width, and then the Text widgets wrap within that limit."),
     [L("Os Text estão dentro de quem? E esse alguém recebe que largura?", "The Text widgets are inside what? And what width does that get?"),
      L("O Expanded só funciona como filho direto de uma Row ou Column. Qual widget ocupa esse lugar aqui?", "Expanded only works as a direct child of a Row or Column. Which widget sits in that spot here?")],
     porques={8: L("O Text herda o limite da Column; o problema é a Column não ter limite.", "The Text inherits the Column's limit; the problem is the Column having none."),
              3: L("A imagem tem 64 px fixos e não cresce.", "The image is a fixed 64 px and doesn't grow.")}),
  L("**Restrições descem, tamanhos sobem, o pai posiciona.** Row e Column não limitam o eixo principal: Expanded ou Flexible dão o limite. Lista longa é **ListView.builder** dentro de algo com altura.", "**Constraints go down, sizes go up, the parent positions.** Row and Column don't limit their main axis: Expanded or Flexible provide the limit. A long list is a **ListView.builder** inside something with a height."),
  [escolha(L("No iPhone do Pipo, o título da padaria fica escondido atrás do relógio e da câmera. O Scaffold não tem AppBar. O que resolve?", "On Pipo's iPhone, the bakery title hides behind the clock and camera. The Scaffold has no AppBar. What fixes it?"),
     [(L("Envolver o corpo em SafeArea, que recua o conteúdo da barra de status e do recorte", "Wrapping the body in SafeArea, which insets all content away from the status bar and notch"), True, L("Isso: SafeArea lê MediaQuery.paddingOf e recua o conteúdo.", "Yes: SafeArea reads MediaQuery.paddingOf and insets the content.")),
      (L("Somar um Padding de 44 px no topo, que é exatamente a altura da barra de status do iPhone", "Adding 44 px of top Padding, which is exactly the height of the status bar on his iPhone"), False, L("Cada aparelho tem uma altura (com ilha, sem ilha, Android); número fixo erra em quase todos.", "Every device has a different height (with island, without, Android); a fixed number is wrong on most.")),
      (L("Trocar a Column por um Stack para o título ficar numa camada acima do relógio", "Swapping the Column for a Stack so the title sits on a layer above the clock"), False, L("O relógio é do sistema; nenhuma camada do app passa por cima dele.", "The clock belongs to the system; no app layer goes above it."))],
     L("Sem AppBar, o conteúdo começa no pixel zero; SafeArea recua das áreas do sistema.", "Without an AppBar, content starts at pixel zero; SafeArea insets from the system areas."),
     [L("Existe um widget que lê as áreas ocupadas pelo sistema.", "There's a widget that reads the areas the system occupies."), L("Número fixo não serve para todos os aparelhos.", "A fixed number doesn't suit every device.")]),
   escolha(L("O mesmo nome comprido quebra linha sozinho na tela de detalhe (uma Column) e estoura na lista (uma Row). Por quê?", "The same long name wraps on its own on the detail screen (a Column) and overflows in the list (a Row). Why?"),
     [(L("Na Column, a largura máxima que chega ao Text é a da tela; na Row, a largura é sem limite", "In a Column, the maximum width reaching the Text is the screen's; in a Row, the width is unbounded"), True, L("Isso: quebrar linha exige uma largura máxima.", "Yes: wrapping needs a maximum width.")),
      (L("Na tela de detalhe o Text tem softWrap ligado, e na lista ele vem desligado por padrão do Flutter", "On the detail screen the Text has softWrap switched on, and in the list it comes switched off by default"), False, L("softWrap é true nos dois; o que muda é a restrição que o Text recebe.", "softWrap is true in both; what changes is the constraint the Text receives.")),
      (L("A Row desenha os filhos numa linha só e, por isso, não deixa um texto ocupar duas linhas", "A Row draws its children on one line and so doesn't let a text take two lines"), False, L("Deixa, se o Text estiver num Expanded: a Row é uma linha de filhos, não de texto.", "It does if the Text is in an Expanded: a Row is a line of children, not of text."))],
     L("Quebra de linha depende do limite recebido, não do widget Text.", "Wrapping depends on the limit received, not on the Text widget."),
     [L("Qual eixo a Column deixa sem limite?", "Which axis does a Column leave unbounded?"), L("O vertical, não o horizontal.", "The vertical one, not the horizontal.")]),
   linha(L("A tela de avisos do posto mostra “Vertical viewport was given unbounded height”. Qual linha precisa de um Expanded em volta?", "The health centre's notices screen shows “Vertical viewport was given unbounded height”. Which line needs an Expanded around it?"),
     "Column(\n  children: [\n    const Text('Avisos do posto'),\n    const SizedBox(height: 8),\n    ListView.builder(\n      itemCount: avisos.length,\n      itemBuilder: (context, i) => Text(avisos[i]),\n    ),\n  ],\n)",
     5,
     L("O **ListView** é filho direto da Column e recebe altura sem limite. `Expanded(child: ListView.builder(...))` entrega a ele a altura que sobra embaixo do título.",
       "The **ListView** is the Column's direct child and gets unbounded height. `Expanded(child: ListView.builder(...))` gives it the height left under the title."),
     [L("Quem quer ocupar toda a altura?", "What wants to fill all the height?"), L("O filho que rola.", "The child that scrolls.")],
     porques={7: L("O item é um Text simples; o problema é a lista em volta dele.", "The item is a plain Text; the problem is the list around it."),
              4: L("Um SizedBox de 8 px tem altura fixa e não incomoda ninguém.", "An 8 px SizedBox has a fixed height and bothers no one.")})],
  resumo=L("O nome comprido do pão faz a linha estourar no celular da Dona Lurdes.", "The loaf's long name makes the row overflow on Dona Lurdes's phone.")))

ADAPT_PRE = r"""// Testes da Koala (você não precisa mexer aqui): monta o AvisoLembrete numa plataforma e diz quais peças apareceram.
Future<String> pecas(TargetPlatform p, {bool carregando = false}) async {
  _desmontarTudo();
  debugDefaultTargetPlatformOverride = p;
  try {
    final t = WidgetTester();
    await t.pumpWidget(AvisoLembrete(ligado: true, carregando: carregando, aoMudar: (v) {}));
    final achadas = <String>[];
    for (final w in ['Switch', 'CupertinoSwitch', 'CircularProgressIndicator', 'CupertinoActivityIndicator']) {
      if (Finder('type', w, w).contar(_arvoreAtual) > 0) achadas.add(w);
    }
    if (find.text('Lembrar da consulta').contar(_arvoreAtual) == 0) achadas.add('sem texto');
    return achadas.join(', ');
  } finally {
    debugDefaultTargetPlatformOverride = null;
  }
}
"""
ADAPT_INI = r"""import 'package:material_ui/material_ui.dart';

/// Linha "Lembrar da consulta" do posto. No iPhone, as pessoas esperam o interruptor
/// e o indicador de carregando do iOS; no Android, os do Material.
/// Enquanto o servidor confirma a mudança (carregando), o indicador aparece no lugar do interruptor.
class AvisoLembrete extends StatelessWidget {
  final bool ligado;
  final bool carregando;
  final void Function(bool) aoMudar;
  const AvisoLembrete({super.key, required this.ligado, required this.carregando, required this.aoMudar});

  @override
  Widget build(BuildContext context) {
    return Row(children: [
      const Expanded(child: Text('Lembrar da consulta')),
      carregando ? const CircularProgressIndicator() : Switch(value: ligado, onChanged: aoMudar),
    ]);
  }
}
"""
ADAPT_SOL = r"""import 'package:material_ui/material_ui.dart';

/// Linha "Lembrar da consulta" do posto. No iPhone, as pessoas esperam o interruptor
/// e o indicador de carregando do iOS; no Android, os do Material.
/// Enquanto o servidor confirma a mudança (carregando), o indicador aparece no lugar do interruptor.
class AvisoLembrete extends StatelessWidget {
  final bool ligado;
  final bool carregando;
  final void Function(bool) aoMudar;
  const AvisoLembrete({super.key, required this.ligado, required this.carregando, required this.aoMudar});

  @override
  Widget build(BuildContext context) {
    final ios = defaultTargetPlatform == TargetPlatform.iOS;
    final Widget controle;
    if (carregando) {
      controle = ios ? const CupertinoActivityIndicator() : const CircularProgressIndicator();
    } else {
      controle = ios ? CupertinoSwitch(value: ligado, onChanged: aoMudar) : Switch(value: ligado, onChanged: aoMudar);
    }
    return Row(children: [const Expanded(child: Text('Lembrar da consulta')), controle]);
  }
}
"""

JANELA_INI = r"""/// Classes de janela do Material 3, pela LARGURA da janela (dp).
/// O enum ClasseJanela { compacta, media, expandida, grande, extraGrande } está no código fixo.

ClasseJanela classeDe(double largura) {
  if (largura < 600) return ClasseJanela.compacta;
  if (largura < 840) return ClasseJanela.media;
  return ClasseJanela.expandida;
}

/// Quantas colunas cabem na vitrine sem nenhum cartão ficar abaixo de minCartao.
/// Entre dois cartões vizinhos há um espaço de [espaco]; nunca menos de 1 nem mais de [maximo].
int colunas(double larguraConteudo, {double minCartao = 240, double espaco = 16, int maximo = 4}) {
  return (larguraConteudo / minCartao).floor();
}
"""
JANELA_PRE = r"""// Pronto para usar (código fixo):
enum ClasseJanela { compacta, media, expandida, grande, extraGrande }
"""
JANELA_SOL = r"""/// Classes de janela do Material 3, pela LARGURA da janela (dp).
/// O enum ClasseJanela { compacta, media, expandida, grande, extraGrande } está no código fixo.

ClasseJanela classeDe(double largura) {
  if (largura < 600) return ClasseJanela.compacta;
  if (largura < 840) return ClasseJanela.media;
  if (largura < 1200) return ClasseJanela.expandida;
  if (largura < 1600) return ClasseJanela.grande;
  return ClasseJanela.extraGrande;
}

/// Quantas colunas cabem na vitrine sem nenhum cartão ficar abaixo de minCartao.
/// Entre dois cartões vizinhos há um espaço de [espaco]; nunca menos de 1 nem mais de [maximo].
int colunas(double larguraConteudo, {double minCartao = 240, double espaco = 16, int maximo = 4}) {
  // n cartões ocupam n * minCartao + (n - 1) * espaco  <=  largura
  final n = ((larguraConteudo + espaco) / (minCartao + espaco)).floor();
  if (n < 1) return 1;
  if (n > maximo) return maximo;
  return n;
}
"""
VITRINE_INI = r"""import 'package:material_ui/material_ui.dart';

class Produto {
  final String nome;
  final int precoCentavos;
  const Produto(this.nome, this.precoCentavos);
}

String reais(int centavos) => 'R\$ ${centavos ~/ 100},${(centavos % 100).toString().padLeft(2, '0')}';

class Vitrine extends StatelessWidget {
  const Vitrine({super.key});

  static const produtos = [
    Produto('Pão francês', 90),
    Produto('Pão de queijo mineiro, porção com 10', 1200),
    Produto('Broa de milho', 650),
    Produto('Sonho de doce de leite', 750),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Vitrine')),
      body: Row(
        children: [
          for (final p in produtos)
            SizedBox(
              width: 150,
              child: Card(
                child: Column(
                  children: [
                    Text(p.nome),
                    Text(reais(p.precoCentavos)),
                    IconButton(icon: const Icon(Icons.add), onPressed: () {}),
                  ],
                ),
              ),
            ),
        ],
      ),
    );
  }
}
"""
VITRINE_SOL = r"""import 'package:material_ui/material_ui.dart';

class Produto {
  final String nome;
  final int precoCentavos;
  const Produto(this.nome, this.precoCentavos);
}

String reais(int centavos) => 'R\$ ${centavos ~/ 100},${(centavos % 100).toString().padLeft(2, '0')}';

class Vitrine extends StatelessWidget {
  const Vitrine({super.key});

  static const produtos = [
    Produto('Pão francês', 90),
    Produto('Pão de queijo mineiro, porção com 10', 1200),
    Produto('Broa de milho', 650),
    Produto('Sonho de doce de leite', 750),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Vitrine')),
      body: Padding(
        padding: const EdgeInsets.all(12),
        child: GridView.count(
          crossAxisCount: 2,
          crossAxisSpacing: 12,
          mainAxisSpacing: 12,
          children: [
            for (final p in produtos)
              Card(
                child: Padding(
                  padding: const EdgeInsets.all(12),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(p.nome, maxLines: 2, overflow: TextOverflow.ellipsis),
                      Text(reais(p.precoCentavos), style: const TextStyle(fontWeight: FontWeight.bold)),
                      IconButton(
                        icon: const Icon(Icons.add),
                        tooltip: 'Adicionar ${p.nome}',
                        onPressed: () {},
                      ),
                    ],
                  ),
                ),
              ),
          ],
        ),
      ),
    );
  }
}
"""

M.append(missao("m02b", 2, L("A vitrine em cinco larguras", "The shop window at five widths"), "koala",
  L("A padaria vai ter um tablet no balcão, além dos celulares, e o sobrinho da Dona Lurdes usa um dobrável. O Pipo fez a vitrine com **quatro colunas** em tudo que passa de 840 px. No celular ficou bom. No tablet com menu lateral, os cartões ficaram tão estreitos que o preço sumiu.",
    "The bakery will have a tablet on the counter, besides the phones, and Dona Lurdes's nephew uses a foldable. Pipo built the shop window with **four columns** for anything over 840 px. On the phone it looks fine. On the tablet with a side menu, the cards got so narrow the price disappeared."),
  L("O Material 3 divide a largura da janela em cinco **classes**: **compacta** (abaixo de 600), **média** (600 a 839), **expandida** (840 a 1199), **grande** (1200 a 1599) e **extragrande** (1600 ou mais). A classe escolhe a forma da tela: barra inferior ou menu lateral, um painel ou dois (lista e detalhe lado a lado a partir de 840). Dentro de cada painel, quem decide as colunas é o **espaço do componente**: **MediaQuery.sizeOf(context)** dá a janela; **LayoutBuilder** dá as restrições que aquele widget recebeu.",
    "Material 3 splits window width into five **classes**: **compact** (below 600), **medium** (600 to 839), **expanded** (840 to 1199), **large** (1200 to 1599) and **extra-large** (1600 or more). The class picks the screen's shape: bottom bar or side rail, one pane or two (list and detail side by side from 840). Inside each pane, the columns are decided by the **component's space**: **MediaQuery.sizeOf(context)** gives the window; **LayoutBuilder** gives the constraints that widget received."),
  [termo(L("Classe de janela", "Window size class"), L("Faixa de largura (compacta, média, expandida, grande, extragrande) que escolhe a forma da tela.", "A width band (compact, medium, expanded, large, extra-large) that picks the screen's shape.")),
   termo(L("LayoutBuilder", "LayoutBuilder"), L("Widget que entrega as restrições recebidas e deixa montar o filho conforme elas.", "A widget that hands you the constraints received and lets you build the child accordingly.")),
   termo(L("Lista e detalhe", "List-detail"), L("Layout canônico do Material 3: um painel na compacta e na média, dois lado a lado da expandida para cima.", "A Material 3 canonical layout: one pane at compact and medium, two side by side from expanded up."))],
  [classificar(L("Em que classe de janela cada caso cai, pela largura?", "Which window size class does each case fall into, by width?"),
     [("comp", L("Compacta", "Compact")), ("media", L("Média", "Medium")), ("exp", L("Expandida", "Expanded")), ("grande", L("Grande ou extragrande", "Large or extra-large"))],
     [(L("Celular em pé, 390 px", "Phone upright, 390 px"), "comp"),
      (L("Dobrável aberto, 700 px", "Unfolded foldable, 700 px"), "media"),
      (L("Tablet deitado, 1024 px", "Tablet in landscape, 1024 px"), "exp"),
      (L("Celular deitado, 844 px", "Phone in landscape, 844 px"), "exp"),
      (L("App em tela dividida num tablet, 512 px", "App in split screen on a tablet, 512 px"), "comp"),
      (L("Monitor do caixa com a janela cheia, 1920 px", "The till's monitor with the window maximised, 1920 px"), "grande")],
     L("A classe depende da **largura da janela**, não do tipo de aparelho: celular deitado vira expandido, e tablet em tela dividida vira compacto. Por isso não se decide layout perguntando “é tablet?”.",
       "The class depends on the **window width**, not the device type: a phone in landscape becomes expanded, and a tablet in split screen becomes compact. That's why you don't decide layout by asking “is it a tablet?”."),
     [L("Compare cada número com 600, 840 e 1200.", "Compare each number with 600, 840 and 1200."),
      L("Tela dividida reduz a janela.", "Split screen shrinks the window.")]),
   lab(L("Ajuste a vitrine: uma coluna no celular, mais de uma no tablet, e nenhum cartão abaixo de 240 px em aparelho nenhum.", "Adjust the shop window: one column on the phone, more than one on the tablet, and no card under 240 px on any device."),
     "responsivo", ["ponto", "colunas", "medida"], {"ponto": 840, "colunas": 4, "medida": "MediaQuery"}, ["celular_uma", "aproveita", "legivel"], {"ponto": 600, "colunas": 2, "medida": "LayoutBuilder"},
     L("Com quebra em **600** e **2 colunas**, o celular fica com uma, o dobrável e o tablet com duas, e o cartão mais estreito passa de 240 px. Quatro colunas no tablet com menu lateral deixam cada cartão com uns 219 px: o preço não cabe. Medir com **LayoutBuilder** usa a área real do conteúdo (sem o menu lateral), que é o que os cartões dividem.",
       "With a break at **600** and **2 columns**, the phone gets one, the foldable and tablet get two, and the narrowest card is over 240 px. Four columns on a tablet with a side menu leave each card about 219 px: the price doesn't fit. Measuring with **LayoutBuilder** uses the content's real area (without the side menu), which is what the cards share."),
     [L("Olhe a largura do cartão mais estreito no relatório.", "Look at the narrowest card's width in the report."),
      L("Menos colunas e quebra na classe média.", "Fewer columns and a break at the medium class.")]),
   dart(L("Tire a regra da oficina e ponha em código que dá para testar. Complete **classeDe** com as cinco classes do Material 3 e conserte **colunas**: ela esquece o espaço de 16 px entre os cartões e não respeita o mínimo de 1 nem o máximo de 4.",
          "Take the workshop's rule out and put it into testable code. Complete **classeDe** with Material 3's five classes and fix **colunas**: it forgets the 16 px gap between cards and doesn't respect the minimum of 1 or the maximum of 4."),
     JANELA_INI,
     [teste(L("599,9 ainda é compacta", "599.9 is still compact"), "classeDe(599.9).name", "compacta"),
      teste(L("840 já é expandida", "840 is already expanded"), "classeDe(840).name", "expandida"),
      teste(L("1200 é grande", "1200 is large"), "classeDe(1200).name", "grande"),
      teste(L("1600 é extragrande", "1600 is extra-large"), "classeDe(1600).name", "extraGrande"),
      teste(L("480 px: dois cartões de 232 px não servem", "480 px: two 232 px cards won't do"), "colunas(480)", "1"),
      teste(L("tablet 1024 menos menu de 80: três colunas", "1024 tablet minus an 80 rail: three columns"), "colunas(944)", "3"),
      teste(L("200 px: pelo menos uma coluna", "200 px: at least one column"), "colunas(200)", "1"),
      teste(L("monitor de 1920: no máximo quatro", "1920 monitor: at most four"), "colunas(1920)", "4")],
     JANELA_SOL,
     L("As fronteiras são **inclusivas embaixo**: 600 já é média, 840 já é expandida, 1200 grande, 1600 extragrande. Nas colunas, `n` cartões e `n - 1` espaços precisam caber: `n * 240 + (n - 1) * 16 <= largura`, que dá `n = floor((largura + 16) / (240 + 16))`. Com 480 px, a conta ingênua (480 / 240 = 2) entrega dois cartões de 232 px: abaixo do mínimo. E toda regra de layout precisa de piso e teto: 0 colunas quebra o GridView, e 8 colunas num monitor viram tiras ilegíveis.",
       "The boundaries are **inclusive at the bottom**: 600 is already medium, 840 already expanded, 1200 large, 1600 extra-large. For columns, `n` cards and `n - 1` gaps must fit: `n * 240 + (n - 1) * 16 <= width`, which gives `n = floor((width + 16) / (240 + 16))`. At 480 px, the naive sum (480 / 240 = 2) yields two 232 px cards: below the minimum. And every layout rule needs a floor and a ceiling: 0 columns breaks the GridView, and 8 columns on a monitor become unreadable strips."),
     [L("Quanto espaço ocupam n cartões lado a lado, contando os vãos entre eles? Quantos vãos existem entre n cartões?", "How much space do n cards side by side take, counting the gaps between them? How many gaps are there between n cards?"),
      L("Some um espaço dos dois lados da desigualdade e ela vira n vezes (cartão + espaço). Depois do arredondamento para baixo, ainda faltam o piso e o teto que o enunciado pede.", "Add one gap to both sides of the inequality and it becomes n times (card + gap). After rounding down, the floor and ceiling the task asks for are still missing.")],
     contexto=nota(L("`enum` é uma lista fechada de valores (`ClasseJanela.media`), e `.name` dá o nome como texto. `/` entre números dá `double`; `.floor()` arredonda para baixo e devolve `int`. Um `if` com `return` sai da função na hora.", "An `enum` is a closed list of values (`ClasseJanela.media`), and `.name` gives the name as text. `/` between numbers gives a `double`; `.floor()` rounds down and returns an `int`. An `if` with `return` leaves the function right away."),
                   L("Dart que este exercício usa", "Dart this exercise uses")), preludio=JANELA_PRE),
   escolha(L("Por que o LayoutBuilder é mais confiável que o MediaQuery para decidir as colunas da vitrine?", "Why is LayoutBuilder more reliable than MediaQuery for deciding the shop window's columns?"),
     [(L("Porque mede o espaço que a vitrine recebeu, já descontando menu lateral e painéis vizinhos", "Because it measures the space the display received, already minus side rails and neighbouring panes"), True, L("Isso: o cartão divide a área dele, não a tela.", "Yes: the card shares its area, not the screen.")),
      (L("Porque o MediaQuery dá a largura em pixels físicos da tela, e o LayoutBuilder em pixels lógicos", "Because MediaQuery gives the width in the screen's physical pixels, and LayoutBuilder in logical pixels"), False, L("Os dois usam pixels lógicos; a diferença é janela inteira contra espaço do widget.", "Both use logical pixels; the difference is the whole window versus the widget's space.")),
      (L("Porque o LayoutBuilder só reconstrói ao girar a tela, e o MediaQuery a cada quadro desenhado", "Because LayoutBuilder only rebuilds on rotation, and MediaQuery on every frame drawn"), False, L("Ele roda de novo sempre que as restrições mudam (girar, abrir o dobrável).", "It runs again whenever the constraints change (rotating, unfolding)."))],
     L("**MediaQuery.sizeOf** responde “qual o tamanho da janela?”; **LayoutBuilder** responde “quanto espaço eu tenho aqui?”. Para um componente reaproveitável (a vitrine pode ir num painel de detalhe), a segunda pergunta é a certa. MediaQuery serve para decisões da tela inteira, como trocar a barra inferior pelo menu lateral.",
       "**MediaQuery.sizeOf** answers “how big is the window?”; **LayoutBuilder** answers “how much space do I have here?”. For a reusable component (the shop window may go in a detail pane), the second question is the right one. MediaQuery suits whole-screen decisions, like swapping the bottom bar for a side rail."),
     [L("O que o menu lateral faz com a área dos cartões?", "What does the side rail do to the cards' area?"),
      L("Janela não é o mesmo que espaço do widget.", "Window isn't the same as the widget's space.")]),
   linha(L("Este código troca a barra inferior por um menu lateral em telas largas. Qual linha faz a tela toda ser reconstruída quando só o teclado abre?", "This code swaps the bottom bar for a side rail on wide screens. Which line makes the whole screen rebuild when only the keyboard opens?"),
     "@override\nWidget build(BuildContext context) {\n  final largura = MediaQuery.of(context).size.width;\n  final largo = largura >= 840;\n  return Scaffold(\n    body: Row(children: [\n      if (largo) const MenuLateral(),\n      const Expanded(child: Vitrine()),\n    ]),\n    bottomNavigationBar: largo ? null : const BarraInferior(),\n  );\n}",
     3,
     L("**MediaQuery.of(context)** faz o widget depender do MediaQuery **inteiro**: quando qualquer coisa nele muda (o recuo do teclado, a escala do texto), o build roda de novo. **MediaQuery.sizeOf(context)** assina só o tamanho, e o build roda só quando a largura ou a altura mudam.",
       "**MediaQuery.of(context)** makes the widget depend on the **whole** MediaQuery: whenever anything in it changes (keyboard insets, text scale), build runs again. **MediaQuery.sizeOf(context)** subscribes only to the size, so build runs only when width or height change."),
     [L("Qual linha lê o MediaQuery?", "Which line reads the MediaQuery?"),
      L("Existe uma forma que assina só o tamanho.", "There's a form that subscribes to the size only.")],
     porques={4: L("Essa linha só compara um número; não assina nada.", "This line only compares a number; it subscribes to nothing."),
              10: L("Escolher a barra não cria dependência nova.", "Choosing the bar creates no new dependency.")}),
   tela(L("Monte a **Vitrine** do celular. Hoje ela é uma Row de cartões de 150 px que estoura em qualquer celular, e o botão de mais não diz o que adiciona. Use uma grade de 2 colunas com espaço entre os cartões; o nome pode ter até 2 linhas, e cada botão precisa de um rótulo que diga **qual** produto ele adiciona.",
          "Build the phone **Vitrine** (shop window). Today it's a Row of 150 px cards that overflows on any phone, and the plus button doesn't say what it adds. Use a 2-column grid with gaps between the cards; the name may take up to 2 lines, and each button needs a label saying **which** product it adds."),
     VITRINE_INI, "Vitrine",
     [{"tipo": "existe", "filtro": {"w": "GridView", "colunas": 2}, "rotulo": L("A vitrine é uma grade de 2 colunas.", "The window is a 2-column grid.")},
      {"tipo": "nao_existe", "filtro": {"w": "SizedBox", "width": 150}, "rotulo": L("Nenhum cartão com largura fixa de 150 px.", "No card with a fixed 150 px width.")},
      {"tipo": "sem_estouro", "larguras": [320, 412]},
      {"tipo": "rotulos"},
      {"tipo": "textos", "textos": ["R$ 0,90", "R$ 12,00"]}],
     VITRINE_SOL,
     L("**GridView.count(crossAxisCount: 2)** divide a largura em duas colunas iguais, seja qual for o celular, e `crossAxisSpacing`/`mainAxisSpacing` põem o respiro entre os cartões. Largura fixa (`SizedBox(width: 150)`) dentro de uma Row é a receita do estouro. O **tooltip com o nome** (“Adicionar Broa de milho”) é o que faz quatro botões iguais deixarem de ser quatro “botão” para o TalkBack. E repare no preço: centavos em `int` e formatação só na hora de mostrar. No app real, as colunas viriam da função **colunas** que você escreveu, dentro de um LayoutBuilder.",
       "**GridView.count(crossAxisCount: 2)** splits the width into two equal columns, whatever the phone, and `crossAxisSpacing`/`mainAxisSpacing` add breathing room between cards. A fixed width (`SizedBox(width: 150)`) inside a Row is the recipe for overflow. The **tooltip with the name** (“Adicionar Broa de milho”) is what turns four identical buttons from four “button”s into something TalkBack can tell apart. And note the price: cents as an `int` and formatting only at display time. In the real app, the columns would come from the **colunas** function you wrote, inside a LayoutBuilder."),
     [L("Uma Row põe os cartões lado a lado sem limite. Que widget divide a largura disponível em colunas iguais, e o que a largura fixa de cada cartão impede?", "A Row lays cards side by side with no limit. Which widget splits the available width into equal columns, and what does each card's fixed width prevent?"),
      L("A grade pede o número de colunas e aceita espaço nos dois eixos. Para o rótulo, quatro botões iguais só ficam diferentes para o TalkBack se o texto de cada um usar o produto daquele cartão.", "The grid asks for the number of columns and takes spacing on both axes. For the label, four identical buttons only become distinct to TalkBack if each one's text uses that card's product.")]),
   dart(L("No iPhone da enfermeira, a linha “Lembrar da consulta” mostra o interruptor do Android, e ela achou que o app estava quebrado. Faça o **AvisoLembrete** se adaptar: no iOS, **CupertinoSwitch** e **CupertinoActivityIndicator**; nos outros, **Switch** e **CircularProgressIndicator**. Enquanto carrega, o indicador fica no lugar do interruptor. Os testes da Koala rodam com `debugDefaultTargetPlatformOverride = TargetPlatform.iOS`.",
          "On the nurse's iPhone, the “Lembrar da consulta” row shows the Android switch, and she thought the app was broken. Make **AvisoLembrete** adapt: on iOS, **CupertinoSwitch** and **CupertinoActivityIndicator**; elsewhere, **Switch** and **CircularProgressIndicator**. While loading, the indicator takes the switch's place. Koala's tests run with `debugDefaultTargetPlatformOverride = TargetPlatform.iOS`."),
     ADAPT_INI,
     [teste(L("Android: interruptor do Material", "Android: Material switch"), "await pecas(TargetPlatform.android)", "Switch"),
      teste(L("iPhone: interruptor do iOS", "iPhone: iOS switch"), "await pecas(TargetPlatform.iOS)", "CupertinoSwitch"),
      teste(L("iPhone carregando: indicador do iOS", "iPhone loading: iOS indicator"), "await pecas(TargetPlatform.iOS, carregando: true)", "CupertinoActivityIndicator"),
      teste(L("Android carregando: indicador do Material", "Android loading: Material indicator"), "await pecas(TargetPlatform.android, carregando: true)", "CircularProgressIndicator")],
     ADAPT_SOL,
     L("O mesmo código roda nas duas plataformas, mas algumas peças **têm cara de sistema** e a pessoa estranha quando vê a do outro: interruptor, indicador de carregando, caixas de diálogo, voltar com gesto. **`defaultTargetPlatform`** diz onde o app está rodando, e no Flutter real os construtores **`.adaptive`** (`Switch.adaptive`, `CircularProgressIndicator.adaptive`, `AlertDialog.adaptive`) fazem essa escolha sozinhos. Não é preciso trocar a tela toda para Cupertino: o resto pode seguir o tema da marca. E para testar, **`debugDefaultTargetPlatformOverride`** finge outra plataforma sem precisar de um iPhone.",
       "The same code runs on both platforms, but some pieces **look like the system** and people find it odd to see the other one's: switch, loading indicator, dialogs, swipe back. **`defaultTargetPlatform`** tells where the app is running, and in real Flutter the **`.adaptive`** constructors (`Switch.adaptive`, `CircularProgressIndicator.adaptive`, `AlertDialog.adaptive`) make that choice on their own. You don't need to switch the whole screen to Cupertino: the rest can follow the brand theme. And to test, **`debugDefaultTargetPlatformOverride`** fakes another platform without needing an iPhone."),
     [L("Como o código descobre em que plataforma está rodando, e quais peças desta linha mudam de cara entre iOS e Android?", "How does the code find out which platform it's running on, and which pieces of this row change look between iOS and Android?"),
      L("São duas decisões independentes: carregando ou não, e iOS ou não. Calcule a plataforma uma vez e escolha a peça em cada caso.", "There are two independent decisions: loading or not, and iOS or not. Work out the platform once and pick the piece in each case.")],
     widgets=True, preludio=ADAPT_PRE,
     exige=[regra_codigo(r"defaultTargetPlatform", "A escolha usa defaultTargetPlatform.", "The choice uses defaultTargetPlatform.")]),
   escolha(L("O app abre num dobrável fechado (390 px) e a pessoa abre o aparelho (700 px) com o carrinho pela metade. O que precisa acontecer?", "The app opens on a folded foldable (390 px) and the person unfolds it (700 px) with the cart half-filled. What must happen?"),
     [(L("A vitrine passa para duas colunas e o carrinho fica igual, porque o estado não mora no layout", "The window moves to two columns and the cart stays put, because state doesn't live in the layout"), True, L("Isso: mudar de tamanho reconstrói o layout, não apaga o estado.", "Yes: changing size rebuilds the layout, it doesn't wipe the state.")),
      (L("O app guarda o carrinho em disco e reabre a tela, porque o Android recria a atividade ao dobrar", "The app saves the cart to disk and reopens the screen, because Android recreates the activity on unfolding"), False, L("O Flutter trata a mudança de tamanho sem recriar a tela; salvar em disco é para quando o sistema mata o app.", "Flutter handles resizing without recreating the screen; saving to disk is for when the system kills the app.")),
      (L("A vitrine segue com uma coluna até a próxima abertura, para não mexer no carrinho no meio", "The window keeps one column until the next launch, so as not to disturb the cart midway"), False, L("Ignorar a nova largura desperdiça a tela e não protege nada: o estado já está fora do layout.", "Ignoring the new width wastes the screen and protects nothing: state is already outside the layout."))],
     L("Mudança de tamanho é rotina (girar, dobrar, tela dividida). O layout deve **reagir** ao novo espaço, e o **estado** (carrinho, rolagem, texto digitado) deve morar fora do layout, para sobreviver ao novo build. Se o carrinho estivesse num `int` local do build, sumiria aqui.",
       "Size changes are routine (rotating, folding, split screen). The layout should **react** to the new space, and **state** (cart, scroll position, typed text) should live outside the layout, to survive the new build. If the cart were a local `int` inside build, it would vanish here."),
     [L("O que é desenho e o que é dado?", "What's drawing and what's data?"),
      L("Novo tamanho, novo layout, mesmos dados.", "New size, new layout, same data.")])],
  escolha(L("Caso novo: o posto quer o painel de consultas com a lista à esquerda e o detalhe à direita. Quando mostrar os dois painéis?", "New case: the health centre wants the appointments panel with the list on the left and details on the right. When should both panes show?"),
     [(L("Da classe expandida (840) para cima; abaixo, só a lista, e o detalhe abre em outra tela", "From the expanded class (840) up; below it, only the list, with details on another screen"), True, L("Isso: é o layout canônico de lista e detalhe do Material 3.", "Yes: it's Material 3's canonical list-detail layout.")),
      (L("A partir de 600 px, assim que a janela sai da classe compacta e entra na média", "From 600 px, as soon as the window leaves the compact class and enters medium"), False, L("Na média, dois painéis ficam com uns 300 px cada: estreitos demais para a lista e o detalhe.", "At medium, two panes get about 300 px each: too narrow for the list and the details.")),
      (L("Só quando o aparelho for um tablet, conferindo o modelo dele na primeira vez que o app abre", "Only when the device is a tablet, checking its model the very first time the app is opened"), False, L("O modelo não diz a largura da janela; quebra em tela dividida e em dobrável.", "The model doesn't tell the window width; it breaks in split screen and on foldables."))],
     L("No Material 3, **lista e detalhe** usa um painel na compacta e na média e dois painéis da **expandida** para cima. Ao passar de dois para um painel (girar, tela dividida), o item aberto vira uma rota de detalhe, sem perder a seleção.",
       "In Material 3, **list-detail** uses one pane at compact and medium and two panes from **expanded** up. When going from two panes to one (rotating, split screen), the open item becomes a detail route, without losing the selection."),
     [L("Divida 700 px em dois painéis e veja quanto sobra para cada um.", "Split 700 px into two panes and see how much each gets."),
      L("A fronteira é a mesma da barra inferior para o menu lateral.", "The boundary is the same as bottom bar to side rail.")]),
  L("A **classe de janela** escolhe a forma da tela (um painel ou dois, barra ou menu); o **espaço do componente** escolhe as colunas. Decide-se por largura, nunca pelo nome do aparelho, e o estado mora fora do layout.", "The **window size class** picks the screen's shape (one pane or two, bar or rail); the **component's space** picks the columns. Decide by width, never by device name, and keep state outside the layout."),
  [escolha(L("A vitrine vai para dentro do painel de detalhe, que no tablet tem 560 px. O Pipo calcula as colunas com MediaQuery.sizeOf e tira 4. O que acontece?", "The shop window moves into the detail pane, which is 560 px on the tablet. Pipo works out the columns with MediaQuery.sizeOf and gets 4. What happens?"),
     [(L("Os quatro cartões dividem 560 px e ficam com uns 128 px: o preço some de novo", "The four cards share 560 px and get about 128 px each: the price disappears again"), True, L("Isso: a janela é larga, mas o painel não; quem decide é o espaço do componente.", "Yes: the window is wide, but the pane isn't; the component's space decides.")),
      (L("O GridView percebe que não cabe e reduz sozinho para duas colunas no painel", "GridView notices it doesn't fit and drops to two columns in the pane on its own"), False, L("GridView.count faz exatamente as colunas pedidas, caiba ou não.", "GridView.count makes exactly the columns asked for, fit or not.")),
      (L("Nada muda, porque o MediaQuery já mede o espaço do painel onde a vitrine está", "Nothing changes, because MediaQuery already measures the pane the window sits in"), False, L("MediaQuery mede a janela inteira; o painel é menor.", "MediaQuery measures the whole window; the pane is smaller."))],
     L("Componente reaproveitável mede o próprio espaço (LayoutBuilder).", "A reusable component measures its own space (LayoutBuilder)."),
     [L("Quanto do tablet é do painel de detalhe?", "How much of the tablet belongs to the detail pane?"), L("560 dividido por 4.", "560 divided by 4.")]),
   escolha(L("O monitor do caixa tem 1920 px, e a vitrine aparece com 7 colunas de cartões largos e esticados. Qual regra faltou?", "The till's monitor is 1920 px, and the window shows 7 columns of wide, stretched cards. Which rule was missing?"),
     [(L("Um teto de colunas e uma largura máxima de conteúdo, centralizando a grade na tela", "A column ceiling and a maximum content width, centring the grid on the screen"), True, L("Isso: telas extragrandes pedem limite, não mais colunas sem fim.", "Yes: extra-large screens need a limit, not endless columns.")),
      (L("Uma quebra extra em 1600 px que volta a mostrar uma coluna só, igual à vitrine do celular", "An extra break at 1600 px that goes back to a single column, like on the phone"), False, L("Uma coluna em 1920 px desperdiça a tela e estica as linhas de texto.", "One column at 1920 px wastes the screen and stretches lines of text.")),
      (L("Trocar GridView por ListView, porque grade não serve para telas tão largas", "Swapping GridView for ListView, because grids don't suit such wide screens"), False, L("Grade serve; o que falta é limitar quantas colunas e quão largo.", "Grids suit them; what's missing is limiting how many columns and how wide."))],
     L("Toda regra de layout responsivo precisa de piso e teto.", "Every responsive layout rule needs a floor and a ceiling."),
     [L("O que a função colunas faz com 1920?", "What does the colunas function do with 1920?"), L("Máximo de 4 e conteúdo centralizado.", "A maximum of 4 and centred content.")]),
   dart(L("O painel do posto precisa decidir se mostra lista e detalhe lado a lado. Escreva **doisPaineis(largura)** com a regra do Material 3.", "The health centre's panel must decide whether to show list and detail side by side. Write **doisPaineis(largura)** with the Material 3 rule."),
     "/// true quando lista e detalhe cabem lado a lado (largura da janela em dp).\nbool doisPaineis(double largura) {\n  return largura > 600;\n}\n",
     [teste(L("celular em pé, 412: um painel", "phone upright, 412: one pane"), "doisPaineis(412)", "false"),
      teste(L("dobrável aberto, 700: ainda um", "unfolded foldable, 700: still one"), "doisPaineis(700)", "false"),
      teste(L("exatamente 840: dois", "exactly 840: two"), "doisPaineis(840)", "true"),
      teste(L("monitor, 1920: dois", "monitor, 1920: two"), "doisPaineis(1920)", "true")],
     "/// true quando lista e detalhe cabem lado a lado (largura da janela em dp).\nbool doisPaineis(double largura) {\n  return largura >= 840;\n}\n",
     L("Dois painéis começam na classe **expandida**, e a fronteira é inclusiva: **840 já conta**. Na média (600 a 839), cada painel ficaria com uns 300 px.",
       "Two panes start at the **expanded** class, and the boundary is inclusive: **840 already counts**. At medium (600 to 839), each pane would get about 300 px."),
     [L("Em que classe começa a lista e detalhe lado a lado?", "Which class does side-by-side list-detail start at?"), L("A fronteira entra ou fica de fora?", "Is the boundary in or out?")])],
  resumo=L("Quatro colunas no tablet com menu lateral deixam o preço de fora.", "Four columns on a tablet with a side rail leave the price out.")))

LOTACAO_PRE = r"""// Testes da Koala para a barra de lotação (você não precisa mexer aqui).
Map? _pintura(Object? n) {
  if (n is Map) {
    if (n['w'] == 'CustomPaint') return n;
    for (final v in n.values) { final r = _pintura(v); if (r != null) return r; }
  } else if (n is List) {
    for (final v in n) { final r = _pintura(v); if (r != null) return r; }
  }
  return null;
}
Map? _preenchimento() { final p = _pintura(_arvoreAtual); final ops = p == null ? null : p['ops']; return ops is List && ops.length > 1 ? ops[1] as Map : null; }
// largura da parte pintada depois de [ms] milissegundos de animação
Future<String> larguraDepois(int ocupados, int lugares, int ms) async {
  _desmontarTudo(); _controllers.clear();
  final t = WidgetTester();
  await t.pumpWidget(Lotacao(ocupados: ocupados, lugares: lugares));
  if (ms > 0) await t.pump(Duration(milliseconds: ms));
  final f = _preenchimento();
  return f == null ? 'sem barra' : '${(f['w'] as num).round()}';
}
Future<String> corLotado(int ocupados, int lugares) async {
  _desmontarTudo(); _controllers.clear();
  final t = WidgetTester();
  await t.pumpWidget(Lotacao(ocupados: ocupados, lugares: lugares));
  await t.pump(const Duration(milliseconds: 400));
  final f = _preenchimento();
  return f == null ? 'sem barra' : '${f['cor']}';
}
Future<String> rotuloDaBarra(int ocupados, int lugares) async {
  _desmontarTudo(); _controllers.clear();
  final t = WidgetTester();
  await t.pumpWidget(Lotacao(ocupados: ocupados, lugares: lugares));
  return '${find.bySemanticsLabel('Ônibus 110: $ocupados de $lugares lugares ocupados').contar(_arvoreAtual)}';
}
Future<String> controllersDepoisDeSair() async {
  _desmontarTudo(); _controllers.clear();
  final t = WidgetTester();
  await t.pumpWidget(const Lotacao(ocupados: 30, lugares: 40));
  await t.pump(const Duration(milliseconds: 100));
  await t.pumpWidget(const Text('outra tela'));
  return '${controllersVivos()}';
}
"""
LOTACAO_INI = r"""import 'package:material_ui/material_ui.dart';

/// Pinta a barra: fundo cinza e, por cima, a parte ocupada (0 a 1).
/// Acima de 90% ocupado, a parte pintada fica coral escuro (#A8391F); abaixo, azul (#2D4F8F).
class BarraLotacao extends CustomPainter {
  final double fracao;
  BarraLotacao(this.fracao);

  @override
  void paint(Canvas canvas, Size size) {
    canvas.drawRect(Rect.fromLTWH(0, 0, size.width, size.height), Paint()..color = const Color(0xFFE8E1D6));
    canvas.drawRect(Rect.fromLTWH(0, 0, size.width * fracao, size.height),
        Paint()..color = fracao >= 0.9 ? const Color(0xFFA8391F) : const Color(0xFF2D4F8F));
  }

  @override
  bool shouldRepaint(covariant BarraLotacao oldDelegate) => oldDelegate.fracao != fracao;
}

/// Lotação do ônibus 110: a barra cresce de 0 até a fração ocupada em 400 ms.
class Lotacao extends StatefulWidget {
  final int ocupados;
  final int lugares;
  const Lotacao({super.key, required this.ocupados, required this.lugares});
  @override
  State<Lotacao> createState() => _LotacaoState();
}

class _LotacaoState extends State<Lotacao> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(duration: const Duration(milliseconds: 400), vsync: this);

  @override
  void initState() {
    super.initState();
    _c.forward();
  }

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: _c,
      builder: (context, _) => CustomPaint(
        painter: BarraLotacao(_c.value * (widget.ocupados ~/ widget.lugares)),
        size: const Size(200, 16),
      ),
    );
  }
}
"""
LOTACAO_SOL = r"""import 'package:material_ui/material_ui.dart';

/// Pinta a barra: fundo cinza e, por cima, a parte ocupada (0 a 1).
/// Acima de 90% ocupado, a parte pintada fica coral escuro (#A8391F); abaixo, azul (#2D4F8F).
class BarraLotacao extends CustomPainter {
  final double fracao;
  BarraLotacao(this.fracao);

  @override
  void paint(Canvas canvas, Size size) {
    canvas.drawRect(Rect.fromLTWH(0, 0, size.width, size.height), Paint()..color = const Color(0xFFE8E1D6));
    canvas.drawRect(Rect.fromLTWH(0, 0, size.width * fracao, size.height),
        Paint()..color = fracao >= 0.9 ? const Color(0xFFA8391F) : const Color(0xFF2D4F8F));
  }

  @override
  bool shouldRepaint(covariant BarraLotacao oldDelegate) => oldDelegate.fracao != fracao;
}

/// Lotação do ônibus 110: a barra cresce de 0 até a fração ocupada em 400 ms.
class Lotacao extends StatefulWidget {
  final int ocupados;
  final int lugares;
  const Lotacao({super.key, required this.ocupados, required this.lugares});
  @override
  State<Lotacao> createState() => _LotacaoState();
}

class _LotacaoState extends State<Lotacao> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(duration: const Duration(milliseconds: 400), vsync: this);

  @override
  void initState() {
    super.initState();
    _c.forward();
  }

  @override
  void dispose() {
    _c.dispose(); // sem isto, o controller continua vivo depois que a tela sai
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final ocupada = widget.ocupados / widget.lugares; // divisão com casas: 30 / 40 = 0.75
    return Semantics(
      label: 'Ônibus 110: ${widget.ocupados} de ${widget.lugares} lugares ocupados',
      child: AnimatedBuilder(
        animation: _c,
        builder: (context, _) => CustomPaint(painter: BarraLotacao(_c.value * ocupada), size: const Size(200, 16)),
      ),
    );
  }
}
"""
SLIVER_INI = r"""import 'package:material_ui/material_ui.dart';

/// Página da padaria: cabeçalho, aviso do dia e os 400 produtos, tudo numa rolagem só.
class PaginaPadaria extends StatelessWidget {
  const PaginaPadaria({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SingleChildScrollView(
        child: Column(
          children: [
            AppBar(title: const Text('Padaria da Dona Lurdes')),
            const Padding(padding: EdgeInsets.all(16), child: Text('Pão de queijo saindo às 16h')),
            ListView(children: [for (var i = 1; i <= 400; i++) ListTile(title: Text('Produto $i'))]),
          ],
        ),
      ),
    );
  }
}
"""
SLIVER_SOL = r"""import 'package:material_ui/material_ui.dart';

/// Página da padaria: cabeçalho, aviso do dia e os 400 produtos, tudo numa rolagem só.
class PaginaPadaria extends StatelessWidget {
  const PaginaPadaria({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: CustomScrollView(
        slivers: [
          const SliverAppBar(title: Text('Padaria da Dona Lurdes'), pinned: true),
          const SliverToBoxAdapter(child: Padding(padding: EdgeInsets.all(16), child: Text('Pão de queijo saindo às 16h'))),
          SliverList.builder(itemCount: 400, itemBuilder: (context, i) => ListTile(title: Text('Produto ${i + 1}'))),
        ],
      ),
    );
  }
}
"""

CORES_INI = r"""/// As cores da marca da padaria que o ColorScheme não tem: o coral do pão e o vermelho do selo.
/// No Flutter, isto é um ThemeExtension<CoresKora>: precisa de copyWith e de lerp,
/// que o tema usa para animar a troca entre claro e escuro.
/// Cores em ARGB: 0xAARRGGBB (alfa, vermelho, verde, azul), um byte para cada canal.

/// canal, encaixar e hex já estão prontas no código fixo, acima do editor.

class CoresKora {
  final int pao;
  final int selo;
  const CoresKora({required this.pao, required this.selo});

  CoresKora copyWith({int? pao, int? selo}) => CoresKora(pao: pao ?? this.pao, selo: selo ?? this.selo);

  CoresKora lerp(CoresKora? outra, double t) {
    return CoresKora(
      pao: (pao + (outra!.pao - pao) * t).round(),
      selo: (selo + (outra.selo - selo) * t).round(),
    );
  }
}
"""
CORES_PRE = r"""// Pronto para usar (código fixo):
/// Pronto para usar: o canal que começa no bit [desloc] (24 alfa, 16 vermelho, 8 verde, 0 azul), de 0 a 255.
int canal(int cor, int desloc) => (cor >> desloc) & 0xFF;

/// Pronto para usar: põe o valor [c] (0 a 255) no lugar do canal [desloc].
int encaixar(int c, int desloc) => c << desloc;

String hex(int cor) => cor.toRadixString(16);
"""
CORES_SOL = r"""/// As cores da marca da padaria que o ColorScheme não tem: o coral do pão e o vermelho do selo.
/// No Flutter, isto é um ThemeExtension<CoresKora>: precisa de copyWith e de lerp,
/// que o tema usa para animar a troca entre claro e escuro.
/// Cores em ARGB: 0xAARRGGBB (alfa, vermelho, verde, azul), um byte para cada canal.

/// canal, encaixar e hex já estão prontas no código fixo, acima do editor.

class CoresKora {
  final int pao;
  final int selo;
  const CoresKora({required this.pao, required this.selo});

  CoresKora copyWith({int? pao, int? selo}) => CoresKora(pao: pao ?? this.pao, selo: selo ?? this.selo);

  CoresKora lerp(CoresKora? outra, double t) {
    if (outra == null) return this;
    return CoresKora(pao: _misturar(pao, outra.pao, t), selo: _misturar(selo, outra.selo, t));
  }
}

/// Mistura canal por canal: cada byte vai do valor de a ao de b separadamente.
int _misturar(int a, int b, double t) {
  var cor = 0;
  for (final desloc in [24, 16, 8, 0]) {
    final ca = canal(a, desloc);
    final cb = canal(b, desloc);
    cor = cor | encaixar((ca + (cb - ca) * t).round(), desloc);
  }
  return cor;
}
"""
PROMO_INI = r"""import 'package:material_ui/material_ui.dart';

class FaixaPromo extends StatelessWidget {
  const FaixaPromo({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Padaria da Dona Lurdes')),
      body: Column(
        children: [
          SizedBox(
            height: 48,
            child: Row(
              children: [
                const Icon(Icons.bakery_dining),
                const Text('Pão de queijo: 10 por R\$ 12,00 até as 18h'),
                TextButton(onPressed: () {}, child: const Text('Quero')),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
"""
PROMO_SOL = r"""import 'package:material_ui/material_ui.dart';

class FaixaPromo extends StatelessWidget {
  const FaixaPromo({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Padaria da Dona Lurdes')),
      body: Column(
        children: [
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
            child: Row(
              children: [
                const ExcludeSemantics(child: Icon(Icons.bakery_dining)),
                const SizedBox(width: 12),
                const Expanded(
                  child: Text('Pão de queijo: 10 por R\$ 12,00 até as 18h'),
                ),
                TextButton(onPressed: () {}, child: const Text('Quero')),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
"""

M.append(missao("m02c", 2, L("Camadas, tema e movimento", "Layers, theme and motion"), "pipo",
  L("O Pipo quer a padaria “com cara de app de verdade”: selo de **Esgotado** em cima da foto, cabeçalho que encolhe ao rolar, cores da marca no modo escuro e o número do carrinho pulando quando muda. A Koala topa, com uma condição: tudo isso rodando liso no Moto E da padaria e legível com a letra da Dona Lurdes em 200%.",
    "Pipo wants the bakery to “look like a real app”: a **Sold out** badge over the photo, a header that shrinks as you scroll, brand colours in dark mode and the cart number bouncing when it changes. Koala agrees, on one condition: all of it running smoothly on the bakery's Moto E and readable with Dona Lurdes's text at 200%."),
  L("**Stack** empilha filhos em camadas, e **Positioned** prende um filho a uma borda do Stack (só funciona como filho direto dele). **CustomScrollView** junta pedaços roláveis preguiçosos (**slivers**: SliverAppBar, SliverList, SliverGrid) numa rolagem só. O tema do Material 3 nasce de uma cor: **ColorScheme.fromSeed** gera os papéis (primary, surface, onSurface...) para claro e escuro; cor da marca que não cabe nesses papéis vai num **ThemeExtension**. **Animações implícitas** (AnimatedContainer, AnimatedSwitcher) animam sozinhas quando um valor muda. E desempenho se mede em quadros: 16 ms por quadro a 60 Hz.",
    "**Stack** piles children in layers, and **Positioned** pins a child to an edge of the Stack (it only works as its direct child). **CustomScrollView** joins lazy scrollable pieces (**slivers**: SliverAppBar, SliverList, SliverGrid) into a single scroll. A Material 3 theme grows from one colour: **ColorScheme.fromSeed** generates the roles (primary, surface, onSurface...) for light and dark; a brand colour that doesn't fit those roles goes in a **ThemeExtension**. **Implicit animations** (AnimatedContainer, AnimatedSwitcher) animate on their own when a value changes. And performance is measured in frames: 16 ms per frame at 60 Hz."),
  [termo(L("Sliver", "Sliver"), L("Pedaço de uma área rolável que se constrói sob demanda; vários slivers formam uma rolagem só.", "A piece of a scrollable area built on demand; several slivers form a single scroll.")),
   termo(L("ColorScheme.fromSeed", "ColorScheme.fromSeed"), L("Gera todos os papéis de cor do Material 3, claro ou escuro, a partir de uma cor-semente.", "Generates all Material 3 colour roles, light or dark, from one seed colour.")),
   termo(L("Animação implícita", "Implicit animation"), L("Widget que anima sozinho entre o valor antigo e o novo, sem AnimationController.", "A widget that animates by itself between the old and new value, with no AnimationController."))],
  [linha(L("O selo “Esgotado” deveria ficar no canto da foto do sonho, mas o Flutter mostra “Incorrect use of ParentDataWidget”. Qual linha está no lugar errado?", "The “Sold out” badge should sit in the corner of the doughnut photo, but Flutter shows “Incorrect use of ParentDataWidget”. Which line is in the wrong place?"),
     "Stack(\n  children: [\n    Image.asset('img/sonho.webp'),\n    Column(\n      children: [\n        Positioned(\n          top: 8,\n          right: 8,\n          child: const SeloEsgotado(),\n        ),\n      ],\n    ),\n  ],\n)",
     6,
     L("**Positioned** precisa ser **filho direto do Stack**: é o Stack que lê o top e o right dele para posicionar a camada. Dentro de uma Column, ninguém sabe o que fazer com esses dados, e o Flutter acusa o uso errado. Tire a Column: `Stack(children: [Image..., Positioned(top: 8, right: 8, child: SeloEsgotado())])`.",
       "**Positioned** must be a **direct child of the Stack**: it's the Stack that reads its top and right to position the layer. Inside a Column, nobody knows what to do with that data, and Flutter flags the misuse. Remove the Column: `Stack(children: [Image..., Positioned(top: 8, right: 8, child: SeloEsgotado())])`."),
     [L("Quem lê o top e o right do Positioned?", "Who reads the Positioned's top and right?"),
      L("Positioned só faz sentido debaixo de um pai específico. Quem é o pai direto dele neste código?", "Positioned only makes sense under one specific parent. Who is its direct parent in this code?")],
     porques={4: L("A Column é o problema por estar no meio, mas a linha que o Flutter acusa é a do widget que ficou longe do Stack.", "The Column is the problem by being in between, but the line Flutter flags is the widget that ended up away from the Stack."),
              3: L("A imagem como primeira camada está certa: é o fundo.", "The image as the first layer is right: it's the background.")}),
   tela(L("A página da padaria tem cabeçalho, o aviso do dia e os 400 produtos, tudo numa rolagem só, e no Moto E da Dona Lurdes a abertura trava. Reescreva a **PaginaPadaria** com **slivers**: uma rolagem só (CustomScrollView), o cabeçalho preso no topo ao rolar (SliverAppBar fixa), o aviso como um pedaço comum e a lista construída sob demanda.",
          "The bakery page has a header, the notice of the day and 400 products, all in a single scroll, and on Dona Lurdes's Moto E opening it freezes. Rewrite **PaginaPadaria** with **slivers**: a single scroll (CustomScrollView), the header stuck to the top while scrolling (pinned SliverAppBar), the notice as a plain piece and the list built on demand."),
     SLIVER_INI, "PaginaPadaria",
     [{"tipo": "existe", "filtro": {"w": "CustomScrollView"}, "rotulo": L("Uma rolagem só: CustomScrollView.", "A single scroll: CustomScrollView.")},
      {"tipo": "existe", "filtro": {"w": "SliverAppBar", "pinned": True}, "rotulo": L("O cabeçalho fica preso no topo (SliverAppBar com pinned).", "The header stays stuck to the top (SliverAppBar with pinned).")},
      {"tipo": "nao_existe", "filtro": {"w": "SingleChildScrollView"}, "rotulo": L("Sem SingleChildScrollView em volta de lista.", "No SingleChildScrollView wrapped around a list.")},
      {"tipo": "construidos_max", "max": 30},
      {"tipo": "rola"},
      {"tipo": "textos", "textos": ["Padaria da Dona Lurdes", "Pão de queijo saindo às 16h", "Produto 1"]}],
     SLIVER_SOL,
     L("Lista dentro de SingleChildScrollView não tem altura para ser preguiçosa: ou dá erro de altura sem limite, ou (com **shrinkWrap: true**) mede e constrói os 400 itens para saber a própria altura. **CustomScrollView** junta pedaços que rolam juntos, e cada pedaço constrói só o que aparece: **SliverAppBar(pinned: true)** gruda no topo, **SliverToBoxAdapter** põe um widget comum no meio, e **SliverList.builder** monta os produtos sob demanda. Para uma grade de destaques, o pedaço é **SliverGrid**.",
       "A list inside SingleChildScrollView has no height to be lazy with: either you get the unbounded height error, or (with **shrinkWrap: true**) it measures and builds all 400 items to know its own height. **CustomScrollView** joins pieces that scroll together, and each piece builds only what shows: **SliverAppBar(pinned: true)** sticks to the top, **SliverToBoxAdapter** puts a plain widget in the middle, and **SliverList.builder** builds the products on demand. For a grid of highlights, the piece is **SliverGrid**."),
     [L("Para ser preguiçosa, uma lista precisa saber quanto espaço tem. Quanto espaço uma lista dentro de SingleChildScrollView recebe na vertical?", "To be lazy, a list needs to know how much space it has. How much vertical space does a list inside a SingleChildScrollView get?"),
      L("Pense em pedaços que rolam juntos: cada parte da página (cabeçalho, aviso, produtos) vira um pedaço próprio de uma rolagem só, e o widget comum precisa de um adaptador para entrar ali.", "Think of pieces that scroll together: each part of the page (header, notice, products) becomes its own piece of a single scroll, and a plain widget needs an adapter to fit in.")]),
   escolha(L("No modo escuro, o cartão do produto ficou com texto claro sobre fundo branco. O que está errado no código?", "In dark mode, the product card ended up with light text on a white background. What's wrong in the code?"),
     [(L("O fundo é uma cor fixa, mas o texto segue o tema; use colorScheme.surfaceContainer no fundo", "The background is fixed but the text follows the theme; use colorScheme.surfaceContainer"), True, L("Isso: fundo e texto precisam vir do mesmo esquema, que troca junto.", "Yes: background and text must come from the same scheme, which switches together.")),
      (L("Falta passar brightness: Brightness.dark para o Card, porque ele não segue o tema sozinho", "It's missing brightness: Brightness.dark on the Card, because it doesn't follow the theme by itself"), False, L("Card não tem esse parâmetro; o problema é a cor fixa do Container.", "Card has no such parameter; the problem is the Container's fixed colour.")),
      (L("O seedColor coral gera um esquema escuro com pouco contraste; troque por uma cor mais escura", "The coral seedColor generates a low-contrast dark scheme; swap it for a darker colour"), False, L("O esquema gerado garante contraste entre os pares de papéis; a cor fixa é que fura o par.", "The generated scheme ensures contrast between role pairs; the fixed colour is what breaks the pair."))],
     L("O **ColorScheme** vem em pares que mantêm contraste: **surface/onSurface**, **primary/onPrimary**. Ao misturar uma cor fixa (`Color(0xFFFFFFFF)`) com uma cor do tema, um lado troca no modo escuro e o outro não. Regra: em widget, cor vem de `Theme.of(context).colorScheme` (ou de um ThemeExtension), nunca de um número solto.",
       "The **ColorScheme** comes in pairs that keep contrast: **surface/onSurface**, **primary/onPrimary**. Mixing a fixed colour (`Color(0xFFFFFFFF)`) with a theme colour means one side switches in dark mode and the other doesn't. Rule: in a widget, colour comes from `Theme.of(context).colorScheme` (or a ThemeExtension), never from a loose number."),
     [L("Qual cor muda no modo escuro e qual fica igual?", "Which colour changes in dark mode and which stays the same?"),
      L("Procure o número fixo no código.", "Look for the fixed number in the code.")],
     contexto=codigo("final cores = Theme.of(context).colorScheme;\n\nreturn Container(\n  color: const Color(0xFFFFFFFF),\n  padding: const EdgeInsets.all(12),\n  child: Text(\n    produto.nome,\n    style: TextStyle(color: cores.onSurface),\n  ),\n);", arquivo="lib/cartao_produto.dart")),
   dart(L("A cor coral do pão e o vermelho do selo não são papéis do ColorScheme: vão num **ThemeExtension**. Ao trocar de claro para escuro, o tema anima chamando **lerp** com t de 0 a 1. O lerp do Pipo trata a cor ARGB como um número só e, no meio da animação, aparecem cores que não estão nem numa ponta nem na outra; e quebra quando o outro tema não tem a extensão (outra == null). Conserte **lerp** misturando **canal por canal**: as funções **canal** e **encaixar** já estão prontas.",
          "The bread's coral and the badge's red aren't ColorScheme roles: they go in a **ThemeExtension**. When switching from light to dark, the theme animates by calling **lerp** with t from 0 to 1. Pipo's lerp treats the ARGB colour as a single number and, midway through the animation, colours appear that are at neither end; and it crashes when the other theme lacks the extension (outra == null). Fix **lerp** by mixing **channel by channel**: the **canal** and **encaixar** functions are ready."),
     CORES_INI,
     [teste(L("de preto a verde, o meio não ganha azul", "from black to green, the midpoint gains no blue"), "hex(const CoresKora(pao: 0xFF000000, selo: 0xFF000000).lerp(const CoresKora(pao: 0xFF00FF00, selo: 0xFF000000), 0.5).pao)", "ff008000"),
      teste(L("no meio, cada canal fica no meio", "halfway, each channel is halfway"), "hex(const CoresKora(pao: 0xFF00C800, selo: 0xFF000000).lerp(const CoresKora(pao: 0xFFC80000, selo: 0xFF000000), 0.5).pao)", "ff646400"),
      teste(L("um quarto do caminho", "a quarter of the way"), "hex(const CoresKora(pao: 0xFF00C800, selo: 0xFF000000).lerp(const CoresKora(pao: 0xFFC80000, selo: 0xFF000000), 0.25).pao)", "ff329600"),
      teste(L("o alfa também anima", "alpha animates too"), "hex(const CoresKora(pao: 0x00000000, selo: 0xFF000000).lerp(const CoresKora(pao: 0xC8000000, selo: 0xFF000000), 0.5).pao)", "64000000"),
      teste(L("t = 1 chega na outra cor", "t = 1 reaches the other colour"), "hex(const CoresKora(pao: 0xFFE07A5F, selo: 0xFFB3261E).lerp(const CoresKora(pao: 0xFFFFB4A0, selo: 0xFFF2B8B5), 1).selo)", "fff2b8b5"),
      teste(L("sem a outra extensão, fica como está", "without the other extension, it stays as is"), "hex(const CoresKora(pao: 0xFFE07A5F, selo: 0xFFB3261E).lerp(null, 0.7).pao)", "ffe07a5f")],
     CORES_SOL,
     L("Uma cor ARGB são **quatro números de 0 a 255** guardados lado a lado num int. Interpolar o int inteiro faz a fração de um canal vazar para o vizinho: de preto para verde, o meio do caminho vira `0xFF007F80`, com um azul que não existe em nenhuma ponta. Separe cada canal com `>>` e `& 0xFF`, misture e junte de volta com `<<` e `|`. É o que o `Color.lerp` do Flutter faz por você; num ThemeExtension de verdade, o lerp fica `pao: Color.lerp(pao, outra.pao, t)!`. E **lerp(null)** acontece de verdade quando um dos temas não registrou a extensão: devolver `this` evita a tela vermelha no meio da animação.",
       "An ARGB colour is **four numbers from 0 to 255** stored side by side in an int. Interpolating the whole int lets one channel's fraction leak into its neighbour: from black to green, the midpoint becomes `0xFF007F80`, with a blue found at neither end. Split each channel with `>>` and `& 0xFF`, mix, and join back with `<<` and `|`. That's what Flutter's `Color.lerp` does for you; in a real ThemeExtension, lerp becomes `pao: Color.lerp(pao, outra.pao, t)!`. And **lerp(null)** really happens when one of the themes didn't register the extension: returning `this` avoids the red screen mid-animation."),
     [L("Faça de cabeça: misturar preto e verde puro como um número só dá que cor no meio? Por que um byte invade o outro?", "Work it out in your head: mixing black and pure green as one number gives what colour halfway? Why does one byte spill into another?"),
      L("A mistura de um canal é a mesma conta do lerp atual, só que com números de 0 a 255. Os quatro canais encaixados não se sobrepõem, então dá para juntá-los com o operador de bits “ou”. E pense no que devolver quando não existe a outra extensão.", "Mixing one channel is the same sum as the current lerp, just with numbers from 0 to 255. The four slotted channels don't overlap, so you can join them with the bitwise “or” operator. And think about what to return when the other extension doesn't exist.")],
     contexto=nota(L("`for (final d in [24, 16, 8, 0]) { ... }` repete o bloco para cada valor. `|` junta bits (“ou” bit a bit). `.round()` arredonda um `double` para o `int` mais perto. `if (x == null) return this;` sai cedo.", "`for (final d in [24, 16, 8, 0]) { ... }` repeats the block for each value. `|` joins bits (bitwise “or”). `.round()` rounds a `double` to the nearest `int`. `if (x == null) return this;` returns early."),
                   L("Dart que este exercício usa", "Dart this exercise uses")), preludio=CORES_PRE),
   linha(L("O número do carrinho deveria deslizar quando muda, mas ele só troca, sem animar. Qual linha precisa mudar?", "The cart number should slide when it changes, but it just switches, with no animation. Which line needs to change?"),
     "AnimatedSwitcher(\n  duration: const Duration(milliseconds: 250),\n  transitionBuilder: (child, animacao) =>\n      ScaleTransition(scale: animacao, child: child),\n  child: Text(\n    '$quantidade',\n    style: Theme.of(context).textTheme.titleLarge,\n  ),\n)",
     5,
     L("O **AnimatedSwitcher** só anima quando acha que o filho é **outro widget**: compara o tipo e a **key**. Um Text com texto novo tem o mesmo tipo e nenhuma key, então ele só atualiza. Com `Text(key: ValueKey(quantidade), ...)`, cada número vira um filho diferente, e o antigo sai animando enquanto o novo entra.",
       "**AnimatedSwitcher** only animates when it thinks the child is **a different widget**: it compares the type and the **key**. A Text with new text has the same type and no key, so it just updates. With `Text(key: ValueKey(quantidade), ...)`, each number becomes a different child, and the old one animates out as the new one comes in."),
     [L("Como o AnimatedSwitcher sabe que o filho mudou?", "How does AnimatedSwitcher know the child changed?"),
      L("Mesmo tipo e sem key parece o mesmo widget.", "Same type and no key looks like the same widget.")],
     porques={2: L("250 ms é uma duração razoável; o problema é ele não perceber a troca.", "250 ms is a reasonable duration; the problem is it not noticing the change."),
              3: L("A transição de escala está certa; ela nunca chega a rodar.", "The scale transition is fine; it never gets to run.")}),
   dart(L("O app mostra a lotação do ônibus 110 numa barra desenhada com **CustomPainter**, que cresce de 0 até a fração ocupada em 400 ms com um **AnimationController**. Os testes da Koala acusam três problemas: com 30 de 40 lugares a barra nunca sai do zero, o leitor de tela não fala nada (desenho não tem texto) e o controller continua vivo depois que a pessoa sai da tela. Conserte o **Lotacao**.",
          "The app shows the 110 bus occupancy in a bar drawn with a **CustomPainter**, which grows from 0 to the occupied fraction in 400 ms with an **AnimationController**. Koala's tests flag three problems: with 30 of 40 seats the bar never leaves zero, the screen reader says nothing (a drawing has no text) and the controller stays alive after the person leaves the screen. Fix **Lotacao**."),
     LOTACAO_INI,
     [teste(L("antes de animar, a barra começa vazia", "before animating, the bar starts empty"), "await larguraDepois(30, 40, 0)", "0"),
      teste(L("depois de 400 ms, 30 de 40 pinta 75% de 200 px", "after 400 ms, 30 of 40 paints 75% of 200 px"), "await larguraDepois(30, 40, 400)", "150"),
      teste(L("na metade da animação, metade do caminho", "halfway through the animation, halfway there"), "await larguraDepois(30, 40, 200)", "75"),
      teste(L("38 de 40 (95%) fica coral escuro", "38 of 40 (95%) turns dark coral"), "await corLotado(38, 40)", "#a8391f"),
      teste(L("o leitor de tela fala a lotação", "the screen reader speaks the occupancy"), "await rotuloDaBarra(30, 40)", "1"),
      teste(L("saiu da tela: nenhum controller vivo", "left the screen: no controller alive"), "await controllersDepoisDeSair()", "0")],
     LOTACAO_SOL,
     L("Três erros de quem começa com animação e desenho. **`~/` é divisão inteira**: 30 ~/ 40 dá 0, e 0 vezes qualquer valor da animação é 0; a fração precisa de `/`. **Desenho não tem semântica**: o CustomPaint é pixel para o TalkBack, então o significado vai num `Semantics(label: ...)` em volta. E **todo AnimationController criado no State recebe `dispose()`** no `dispose()` do State: senão ele continua preso ao Ticker, gastando quadro e memória depois que a tela some (o Flutter real avisa com “A Ticker was active when dispose was called”). O `shouldRepaint` comparando a fração evita repintar quando nada mudou, e o `AnimatedBuilder` reconstrói só a barra a cada quadro, não a tela.",
       "Three classic mistakes when starting with animation and drawing. **`~/` is integer division**: 30 ~/ 40 is 0, and 0 times any animation value is 0; the fraction needs `/`. **A drawing has no semantics**: CustomPaint is pixels to TalkBack, so the meaning goes in a `Semantics(label: ...)` around it. And **every AnimationController created in the State gets `dispose()`** in the State's `dispose()`: otherwise it stays tied to the Ticker, spending frames and memory after the screen is gone (real Flutter warns with “A Ticker was active when dispose was called”). The `shouldRepaint` comparing the fraction avoids repainting when nothing changed, and `AnimatedBuilder` rebuilds only the bar each frame, not the screen."),
     [L("Quanto dá 30 dividido por 40 quando os dois são int, com cada operador de divisão do Dart? E o que um leitor de tela consegue ler de um desenho?", "What is 30 divided by 40 when both are int, with each of Dart's division operators? And what can a screen reader read from a drawing?"),
      L("Quem cria um recurso no State é dono dele até o fim: em que momento do ciclo de vida o State solta o que criou?", "Whoever creates a resource in the State owns it until the end: at which moment of the lifecycle does the State release what it created?")],
     widgets=True, preludio=LOTACAO_PRE,
     exige=[regra_codigo(r"_c\.dispose\(\)", "O controller recebe dispose() no dispose do State.", "The controller gets dispose() in the State's dispose.")],
     contexto=nota(L("`AnimationController(duration: ..., vsync: this)` vai de 0 a 1 quando você chama `forward()`; o `vsync` vem do `SingleTickerProviderStateMixin`. `AnimatedBuilder(animation: c, builder: ...)` reconstrói o que está no builder a cada quadro. Um `CustomPainter` recebe um `Canvas` e desenha com `drawRect`, `drawCircle` e `drawLine`, usando um `Paint()` com cor. Em Dart, `/` dá `double` e `~/` dá a parte inteira.",
                     "`AnimationController(duration: ..., vsync: this)` goes from 0 to 1 when you call `forward()`; `vsync` comes from `SingleTickerProviderStateMixin`. `AnimatedBuilder(animation: c, builder: ...)` rebuilds what's in the builder every frame. A `CustomPainter` gets a `Canvas` and draws with `drawRect`, `drawCircle` and `drawLine`, using a `Paint()` with a colour. In Dart, `/` gives a `double` and `~/` gives the whole part."),
                   L("Animação e desenho", "Animation and drawing"))),
   tela(L("A faixa de promoção some pela metade com a letra da Dona Lurdes em 200%, e em 320 px o botão “Quero” é empurrado para fora. Conserte a **FaixaPromo**: nada de altura fixa em volta de texto, o texto quebra linha no espaço que sobra, e o ícone, que é só enfeite, não precisa ser lido pelo TalkBack.",
          "The promotion strip gets cut in half with Dona Lurdes's text at 200%, and at 320 px the “Quero” button is pushed off screen. Fix **FaixaPromo**: no fixed height around text, the text wraps in the space left over, and the icon, which is just decoration, doesn't need to be read by TalkBack."),
     PROMO_INI, "FaixaPromo",
     [{"tipo": "texto_sem_altura_fixa"},
      {"tipo": "existe", "filtro": {"w": "Expanded"}, "rotulo": L("O texto recebe a largura que sobra (Expanded).", "The text gets the remaining width (Expanded).")},
      {"tipo": "existe", "filtro": {"w": "ExcludeSemantics"}, "rotulo": L("O ícone decorativo fica fora do leitor de tela.", "The decorative icon is kept out of the screen reader.")},
      {"tipo": "sem_estouro", "larguras": [320, 412]},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2}],
     PROMO_SOL,
     L("Com a letra em 200%, o texto precisa de **duas ou três linhas**, e uma `SizedBox(height: 48)` corta tudo que passa disso. Quem tem texto dentro **não tem altura fixa**: dê padding e deixe a altura vir do conteúdo. O **Expanded** faz o texto quebrar dentro da sobra em vez de empurrar o botão. E **ExcludeSemantics** tira o ícone decorativo da leitura: o TalkBack lê a frase e o botão “Quero”, sem um “imagem” no meio.",
       "With text at 200%, the text needs **two or three lines**, and a `SizedBox(height: 48)` cuts off anything beyond that. Anything holding text **has no fixed height**: give it padding and let the height come from the content. **Expanded** makes the text wrap within the leftover instead of pushing the button. And **ExcludeSemantics** removes the decorative icon from reading: TalkBack reads the sentence and the “Quero” button, without an “image” in between."),
     [L("O que acontece com uma caixa de 48 px quando o texto dobra de tamanho?", "What happens to a 48 px box when the text doubles in size?"),
      L("Três consertos: a altura passa a vir do conteúdo (com um respiro em volta), o texto ganha um limite de largura dentro da Row, e existe um widget que esconde um pedaço da árvore do leitor de tela.", "Three fixes: the height comes from the content (with breathing room around it), the text gets a width limit inside the Row, and there's a widget that hides part of the tree from the screen reader.")]),
   multipla(L("No DevTools, em modo profile no Moto E, a lista da padaria passa de 16 ms por quadro ao rolar. Quais mudanças atacam a causa?", "In DevTools, in profile mode on the Moto E, the bakery list goes over 16 ms per frame while scrolling. Which changes address the cause?"),
     [(L("Ordenar os 400 produtos uma vez ao carregar, e não dentro do build de cada item", "Sort the 400 products once on load, not inside each item's build"), True),
      (L("Marcar como const os widgets que nunca mudam, para o Flutter pular a reconstrução deles", "Mark widgets that never change as const, so Flutter skips rebuilding them"), True),
      (L("Animar o selo com FadeTransition em vez de Opacity reconstruída por setState a cada quadro", "Animate the badge with FadeTransition instead of an Opacity rebuilt by setState every frame"), True),
      (L("Envolver cada item da lista num RepaintBoundary, porque isola a pintura e nunca custa nada", "Wrap every list item in a RepaintBoundary, because it isolates painting and never costs anything"), False),
      (L("Trocar para o modo debug, que mostra mais detalhes de cada quadro no DevTools", "Switch to debug mode, which shows more detail for each frame in DevTools"), False)],
     L("Quadro lento tem três suspeitos: **trabalho no build** (ordenar, formatar, filtrar a cada quadro), **reconstrução demais** (const e setState no lugar certo ajudam) e **pintura cara** (Opacity animada por setState, saveLayer). RepaintBoundary ajuda em casos específicos, mas cada um custa memória: espalhar em tudo piora. E medir em debug engana: debug é lento de propósito.",
       "A slow frame has three suspects: **work in build** (sorting, formatting, filtering every frame), **too much rebuilding** (const and setState in the right place help) and **expensive painting** (Opacity animated by setState, saveLayer). RepaintBoundary helps in specific cases, but each one costs memory: scattering them everywhere makes it worse. And measuring in debug misleads: debug is slow on purpose."),
     [L("Separe o que diminui trabalho por quadro do que só parece ajudar.", "Separate what reduces per-frame work from what only looks helpful."),
      L("Três são verdadeiras; desconfie de “nunca custa nada”.", "Three are true; be wary of “never costs anything”.")])],
  escolha(L("Caso novo: a Dona Lurdes quer o coral da padaria nos botões de destaque, nos dois modos, e o vermelho do selo “Esgotado” mais suave no escuro. Onde essas cores moram?", "New case: Dona Lurdes wants the bakery's coral on highlight buttons, in both modes, and the “Sold out” red softer in dark mode. Where do these colours live?"),
     [(L("Coral como seedColor dos dois temas e o selo num ThemeExtension, com um valor por modo", "Coral as both themes' seedColor and the badge in a ThemeExtension, with one value per mode"), True, L("Isso: papel do esquema vem da semente; cor de marca sem papel vai na extensão.", "Yes: scheme roles come from the seed; a brand colour with no role goes in the extension.")),
      (L("Constantes globais com as duas cores, escolhidas com um if que pergunta se o tema atual é escuro", "Global constants with both colours, picked with an if that asks whether the current theme is dark"), False, L("Funciona até alguém esquecer o if; e não anima na troca de tema.", "It works until someone forgets the if; and it doesn't animate on theme change.")),
      (L("Só o seedColor coral, porque o fromSeed já gera um vermelho de erro para o selo do app", "Only the coral seedColor, because fromSeed already generates an error red for the app's badge"), False, L("O papel error é para erro de verdade; “Esgotado” não é erro e precisa de outro tom.", "The error role is for real errors; “Sold out” isn't an error and needs its own shade."))],
     L("**theme** e **darkTheme** recebem `ColorScheme.fromSeed(seedColor: coral, brightness: ...)`, e o MaterialApp troca pelo `themeMode: ThemeMode.system`. A cor do selo, que não é nenhum papel do Material, vai em `ThemeData(extensions: [CoresKora(...)])` e é lida com `Theme.of(context).extension<CoresKora>()!`. O lerp que você consertou é o que anima essa troca.",
       "**theme** and **darkTheme** get `ColorScheme.fromSeed(seedColor: coral, brightness: ...)`, and MaterialApp switches with `themeMode: ThemeMode.system`. The badge colour, which isn't any Material role, goes in `ThemeData(extensions: [CoresKora(...)])` and is read with `Theme.of(context).extension<CoresKora>()!`. The lerp you fixed is what animates that switch."),
     [L("Uma é papel do Material, a outra não.", "One is a Material role, the other isn't."),
      L("O selo precisa de dois valores e de animar na troca.", "The badge needs two values and to animate on the switch.")]),
  L("Camada é **Stack** com **Positioned** direto nele; rolagem mista é **CustomScrollView** com slivers; cor vem do **ColorScheme** (ou de um ThemeExtension), nunca de número solto; animação implícita precisa perceber a troca (key); nada com texto tem altura fixa; e desempenho se mede em **profile**.", "Layers are a **Stack** with **Positioned** directly inside it; mixed scrolling is a **CustomScrollView** with slivers; colour comes from the **ColorScheme** (or a ThemeExtension), never a loose number; an implicit animation must notice the change (key); nothing holding text has a fixed height; and performance is measured in **profile**."),
  [escolha(L("O cartão do produto cresce quando a pessoa toca nele. O Pipo usou AnimatedContainer com height: aberto ? 160 : 96 e o texto da descrição passa por cima do botão em 200%. O que fazer?", "The product card grows when tapped. Pipo used AnimatedContainer with height: aberto ? 160 : 96, and the description text runs over the button at 200%. What should he do?"),
     [(L("Animar o tamanho pelo conteúdo com AnimatedSize, sem altura fixa, para a letra grande caber", "Animate size from the content with AnimatedSize, with no fixed height, so large text fits"), True, L("Isso: a animação continua e a altura vem do texto, não de um número.", "Yes: the animation stays and the height comes from the text, not a number.")),
      (L("Aumentar a altura aberta para 240, que é o dobro e cobre a letra a 200% com folga", "Raise the open height to 240, which is double and covers 200% text with room to spare"), False, L("Outro número fixo: falha com outro texto, outra letra ou outra largura.", "Another fixed number: it fails with other text, another text size or another width.")),
      (L("Tirar a animação, porque animação e letra grande não combinam no mesmo cartão", "Drop the animation, because animation and large text don't mix in the same card"), False, L("Combinam; o problema é a altura fixa, não a animação.", "They do; the problem is the fixed height, not the animation."))],
     L("Texto pede altura que vem do conteúdo, inclusive ao animar.", "Text needs height that comes from the content, even when animating."),
     [L("De onde vem o 160?", "Where does the 160 come from?"), L("Existe um widget que anima mudanças de tamanho do filho.", "There's a widget that animates changes in its child's size.")]),
   escolha(L("O cabeçalho com a foto da padaria deve encolher ao rolar e ficar preso no topo como barra. Qual peça faz isso?", "The header with the bakery photo should shrink as you scroll and stay stuck at the top as a bar. Which piece does that?"),
     [(L("Um SliverAppBar com pinned: true e expandedHeight, como primeiro sliver do CustomScrollView", "A SliverAppBar with pinned: true and expandedHeight, as the first sliver in the CustomScrollView"), True, L("Isso: o sliver encolhe com a rolagem e fica preso no tamanho de barra.", "Yes: the sliver shrinks with the scroll and stays pinned at bar size.")),
      (L("Um Stack com a foto embaixo e uma AppBar transparente em cima, num Positioned no topo", "A Stack with the photo underneath and a transparent AppBar on top, in a Positioned at the top"), False, L("Fica em camadas, mas não encolhe com a rolagem.", "It's layered, but it doesn't shrink with the scroll.")),
      (L("Um AnimatedContainer cuja altura cai de 200 para 56 quando a lista sai do topo", "An AnimatedContainer whose height drops from 200 to 56 when the list leaves the top"), False, L("Anima de uma vez, não acompanha o dedo, e exige ouvir a rolagem à mão.", "It animates all at once, doesn't follow the finger, and requires listening to the scroll by hand."))],
     L("Cabeçalho que acompanha a rolagem é trabalho de sliver.", "A header that follows the scroll is a sliver's job."),
     [L("Quem sabe quanto a pessoa já rolou?", "What knows how far the person has scrolled?"), L("O cabeçalho precisa fazer parte da rolagem.", "The header must be part of the scroll.")]),
   linha(L("O cartão do produto passa a mostrar a descrição ao ser tocado. Com a letra em 200%, a descrição fica cortada. Qual linha causa o corte?", "The product card now shows the description when tapped. With text at 200%, the description gets cut off. Which line causes the cut?"),
     "AnimatedContainer(\n  duration: const Duration(milliseconds: 200),\n  height: aberto ? 160 : 96,\n  padding: const EdgeInsets.all(12),\n  child: Column(\n    crossAxisAlignment: CrossAxisAlignment.start,\n    children: [\n      Text(produto.nome),\n      if (aberto) Text(produto.descricao),\n    ],\n  ),\n)",
     3,
     L("A **altura fixa** (160 ou 96) não acompanha o texto: com letra maior, a descrição precisa de mais linhas e fica cortada. Tire a altura e anime com **AnimatedSize** em volta da Column, para a altura vir do conteúdo.",
       "The **fixed height** (160 or 96) doesn't follow the text: with larger text, the description needs more lines and gets cut. Drop the height and animate with **AnimatedSize** around the Column, so the height comes from the content."),
     [L("Qual linha decide o tamanho da caixa?", "Which line decides the box's size?"), L("Um número fixo não sabe o tamanho da letra.", "A fixed number doesn't know the text size.")],
     porques={9: L("Mostrar a descrição só quando aberto está certo; o problema é a caixa em volta.", "Showing the description only when open is right; the problem is the box around it."),
              2: L("200 ms é uma duração razoável.", "200 ms is a reasonable duration.")})],
  resumo=L("O Pipo quer selo, cabeçalho que encolhe, modo escuro e animação, tudo liso no Moto E.", "Pipo wants a badge, a shrinking header, dark mode and animation, all smooth on the Moto E.")))
