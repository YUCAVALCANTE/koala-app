"""Ato 3 · Investigar: mundos 7 (Forms), 8 (Storage) e 9 (Network)."""
from conteudo import *

M = []

# ======================= Mundo 7 · Forms =======================
COD_FORM = """import 'package:material_ui/material_ui.dart';

class CadastroFarmacia extends StatefulWidget {
  const CadastroFarmacia({super.key});
  @override
  State<CadastroFarmacia> createState() => _CadastroFarmaciaState();
}

class _CadastroFarmaciaState extends State<CadastroFarmacia> {
  final _form = GlobalKey<FormState>();

  @override
  Widget build(BuildContext context) {
    return Form(
      key: _form,
      child: Column(children: [
        TextFormField(
          decoration: const InputDecoration(labelText: 'Nome completo'),
          validator: (v) => (v == null || v.trim().isEmpty)
              ? 'Escreva seu nome como está no documento'
              : null,
        ),
        FilledButton(
          onPressed: () {
            if (_form.currentState!.validate()) enviar();
          },
          child: const Text('Cadastrar'),
        ),
      ]),
    );
  }
}"""

COD_VALIDADOR_BUG = """String? validarCelular(String? v) {
  final d = (v ?? '').replaceAll(RegExp(r'\\D'), '');
  if (d.isEmpty) return 'Informe seu celular';
  if (d.length != 11) return 'Digite DDD + 9 dígitos';
  return 'ok';
}"""

M.append(missao("m07a", 7, L("O cadastro da farmácia", "The pharmacy sign-up"), "lurdes",
  L("A Dona Lurdes tentou se cadastrar no app da farmácia para retirar o remédio da pressão. Abriu a tela e o campo de celular já estava vermelho, gritando \"Campo inválido\". Digitou o número com parênteses, como está no cartão dela, e o app recusou. \"Inválido o quê? Eu sei o meu número!\" O Pipo fez esse formulário em uma tarde. Vamos consertar.",
    "Dona Lurdes tried to sign up on the pharmacy app to collect her blood pressure medicine. She opened the screen and the mobile field was already red, shouting \"Invalid field\". She typed the number with brackets, as it appears on her card, and the app refused it. \"Invalid what? I know my own number!\" Pipo built this form in one afternoon. Let's fix it."),
  L("No Flutter, um **Form** agrupa campos e guarda o estado deles; você o identifica com uma **GlobalKey<FormState>**. Cada **TextFormField** tem um **validator**: uma função que recebe o texto e devolve **null quando está válido** ou uma **String com a mensagem** quando não está. Chamar `_form.currentState!.validate()` roda todos os validators e mostra as mensagens. O **autovalidateMode** decide se os campos também validam sozinhos: `disabled` (só quando você chama validate), `always` (desde a abertura, inclusive vazio) ou `onUserInteraction` (depois que a pessoa mexe no campo). Uma boa mensagem diz **o que fazer**, não só que está errado.",
    "In Flutter, a **Form** groups fields and holds their state; you identify it with a **GlobalKey<FormState>**. Each **TextFormField** has a **validator**: a function that receives the text and returns **null when it is valid** or a **String with the message** when it is not. Calling `_form.currentState!.validate()` runs every validator and shows the messages. **autovalidateMode** decides whether fields also validate on their own: `disabled` (only when you call validate), `always` (from the moment the screen opens, even empty) or `onUserInteraction` (after the person touches the field). A good message says **what to do**, not just that something is wrong."),
  [termo(L("Validator", "Validator"), L("Função `String? Function(String?)`: null é válido, texto é a mensagem de erro.", "A `String? Function(String?)` function: null means valid, text is the error message.")),
   termo(L("GlobalKey<FormState>", "GlobalKey<FormState>"), L("Chave que dá acesso ao estado do Form para validar, salvar ou limpar todos os campos.", "A key giving access to the Form's state so you can validate, save or reset every field.")),
   termo(L("autovalidateMode", "autovalidateMode"), L("Quando os campos validam sozinhos: nunca, sempre ou depois da interação.", "When fields validate on their own: never, always or after interaction."))],
  [escolha(L("No código, o que o validator do nome devolve quando a Dona Lurdes digita \"Lurdes Prado\"?", "In the code, what does the name validator return when Dona Lurdes types \"Lurdes Prado\"?"),
     [(L("null, que o Form entende como campo válido", "null, which the Form reads as a valid field"), True, L("Isso: no validator, null quer dizer que não há erro.", "Right: in a validator, null means there is no error.")),
      (L("true, que o Form entende como campo válido", "true, which the Form reads as a valid field"), False, L("O tipo de retorno é String?, não bool: true nem compilaria.", "The return type is String?, not bool: true would not even compile.")),
      (L("'Lurdes Prado', o texto que passou na regra", "'Lurdes Prado', the text that passed the rule"), False, L("Qualquer String devolvida vira mensagem de erro embaixo do campo.", "Any String returned becomes an error message under the field."))],
     L("O contrato do validator é **String?**: **null** = válido; qualquer texto = mensagem de erro mostrada embaixo do campo.", "The validator contract is **String?**: **null** = valid; any text = an error message shown under the field."),
     [L("Olhe o que vem depois dos dois-pontos no operador ternário.", "Look at what comes after the colon in the ternary operator."), L("Quando o nome não está vazio, a expressão cai no último ramo.", "When the name is not empty, the expression falls into the last branch.")],
     contexto=codigo(COD_FORM, L("O formulário do Pipo", "Pipo's form"), "cadastro_farmacia.dart")),
   linha(L("Este validador de celular recusa TODO número, até os certos. Qual linha causa isso?", "This mobile validator rejects EVERY number, even correct ones. Which line causes it?"),
     COD_VALIDADOR_BUG, 5,
     L("Devolver **'ok'** é devolver uma String, e o Form mostra toda String como erro: o campo nunca passa. O certo é **return null;**.", "Returning **'ok'** returns a String, and the Form shows every String as an error: the field never passes. The right line is **return null;**."),
     [L("O que o Form faz com qualquer texto que o validator devolve?", "What does the Form do with any text the validator returns?"), L("Procure a linha que roda quando o número está certo.", "Find the line that runs when the number is right.")],
     porques={2: L("Tirar o que não é dígito está certo: aceita a máscara (61) 98888-7777.", "Stripping non-digits is right: it accepts the (61) 98888-7777 mask."),
              4: L("11 dígitos (DDD + 9) é a regra certa para celular no Brasil.", "11 digits (area code + 9) is the right rule for Brazilian mobiles.")}),
   lab(L("Conserte o campo de celular: nada de erro ao abrir, aceitar \"(61) 98888-7777\", recusar \"6198\" e abrir o teclado de telefone.", "Fix the mobile field: no error on opening, accept \"(61) 98888-7777\", reject \"6198\" and open the phone keypad."),
     "formulario", ["quando", "regra", "teclado"], {"quando": "always", "regra": "naoVazio", "teclado": "text"},
     ["sem_erro_inicio", "aceita_valido", "recusa_invalido", "teclado_certo"], {"quando": "onUserInteraction", "regra": "onzeDigitos", "teclado": "phone"},
     L("**onUserInteraction** espera a pessoa mexer antes de reclamar; a regra de **11 dígitos depois de tirar a máscara** aceita parênteses e hífen sem aceitar número curto; e **TextInputType.phone** abre o teclado certo. A regra \"só números\" recusaria a máscara que a Dona Lurdes usa.", "**onUserInteraction** waits for the person to touch the field before complaining; the **11 digits after removing the mask** rule accepts brackets and hyphens without accepting a short number; and **TextInputType.phone** opens the right keypad. The \"numbers only\" rule would reject the mask Dona Lurdes uses."),
     [L("Olhe as três prévias: ao abrir, número com máscara e número curto.", "Look at the three previews: on opening, masked number and short number."), L("Validar quando a pessoa interage, contar dígitos sem a máscara e teclado de telefone.", "Validate on interaction, count digits without the mask and use the phone keyboard.")]),
   escolha(L("O app ainda deixa enviar o formulário com o campo vazio, porque com onUserInteraction quem nunca tocou no campo não vê erro. O que garante a checagem no envio?", "The app still lets the form be sent with the field empty, because with onUserInteraction nobody who never touched the field sees an error. What guarantees the check on submit?"),
     [(L("Chamar validate() no botão e só enviar se ele devolver true", "Call validate() on the button and only send if it returns true"), True, L("Isso: validate() roda todos os validators, mostra as mensagens e devolve se tudo passou.", "Right: validate() runs every validator, shows the messages and returns whether all passed.")),
      (L("Trocar o modo para AutovalidateMode.always só no momento de enviar", "Switch the mode to AutovalidateMode.always only at the moment of sending"), False, L("Mudar o modo mostra erros, mas não impede o envio; quem decide é o resultado de validate().", "Changing the mode shows errors but does not stop the send; the result of validate() decides.")),
      (L("Desabilitar o botão até o TextEditingController ter qualquer texto", "Disable the button until the TextEditingController has any text"), False, L("Texto qualquer não é texto válido, e botão desabilitado sem explicação confunde.", "Any text is not valid text, and a disabled button with no explanation confuses people."))],
     L("O modo automático é conforto; a **barreira** é `validate()` no envio. Ele valida todos os campos, inclusive os nunca tocados, e devolve **false** se algum falhar.", "The automatic mode is a convenience; the **barrier** is `validate()` on submit. It validates every field, including untouched ones, and returns **false** if any fails."),
     [L("Qual método do FormState devolve um bool?", "Which FormState method returns a bool?"), L("É o mesmo usado no onPressed do código do Pipo.", "It is the same one used in onPressed in Pipo's code.")]),
   classificar(L("Para cada mensagem de erro, ela ajuda a Dona Lurdes a corrigir ou só reclama?", "For each error message, does it help Dona Lurdes fix it or just complain?"),
     [("ajuda", L("Diz o que fazer", "Says what to do")), ("reclama", L("Só diz que errou", "Only says it is wrong"))],
     [(L("\"Digite DDD + 9 dígitos, por exemplo (61) 98888-7777\"", "\"Type area code + 9 digits, e.g. (61) 98888-7777\""), "ajuda"),
      (L("\"Campo inválido\"", "\"Invalid field\""), "reclama"),
      (L("\"A data de nascimento precisa ser antes de hoje\"", "\"Date of birth must be before today\""), "ajuda"),
      (L("\"Erro de validação no campo cpf\"", "\"Validation error in field cpf\""), "reclama"),
      (L("\"O CPF tem 11 números; faltam 2\"", "\"A CPF has 11 digits; 2 are missing\""), "ajuda")],
     L("Mensagem boa nomeia o campo em linguagem de gente, diz a regra e, quando dá, mostra um exemplo ou o quanto falta. \"Inválido\" obriga a pessoa a adivinhar.", "A good message names the field in plain words, states the rule and, when possible, shows an example or how much is missing. \"Invalid\" forces the person to guess."),
     [L("Depois de ler, a pessoa sabe o que digitar?", "After reading it, does the person know what to type?"), L("Nome de variável e \"inválido\" não explicam nada.", "Variable names and \"invalid\" explain nothing.")])],
  escolha(L("Caso novo: o posto de saúde tem um formulário de agendamento com 6 campos e AutovalidateMode.always no Form. O que a pessoa vê ao abrir a tela?", "New case: the health post has a booking form with 6 fields and AutovalidateMode.always on the Form. What does the person see when the screen opens?"),
     [(L("Nada vermelho: always só valida depois do primeiro envio", "Nothing red: always only validates after the first submit"), False, L("Esse é o comportamento de quem chama validate() no envio, não de always.", "That is the behaviour of calling validate() on submit, not of always.")),
      (L("Seis mensagens de erro antes de digitar qualquer letra", "Six error messages before typing a single letter"), True, L("Isso: always roda os validators a cada build, inclusive com tudo vazio.", "Right: always runs the validators on every build, even with everything empty.")),
      (L("Só o primeiro campo vermelho, porque o foco começa nele", "Only the first field red, because focus starts there"), False, L("O modo vale para todos os campos, com ou sem foco.", "The mode applies to every field, focused or not."))],
     L("**always** valida desde a abertura: com 6 campos obrigatórios vazios, a tela já nasce com 6 erros. Para quem está começando a preencher, isso é bronca antes da hora.", "**always** validates from the moment the screen opens: with 6 empty required fields, the screen is born with 6 errors. For someone just starting to fill it in, that is a telling-off too early."),
     [L("\"Sempre\" inclui o momento em que a tela abre?", "Does \"always\" include the moment the screen opens?"), L("Campo obrigatório vazio falha na regra.", "An empty required field fails the rule.")]),
  L("O validator devolve **null quando está certo** e uma mensagem que **diz o que fazer** quando não está; o envio passa sempre por **validate()**.", "The validator returns **null when it is right** and a message that **says what to do** when it is not; sending always goes through **validate()**."),
  [escolha(L("Qual modo valida um campo só depois que a pessoa mexe nele?", "Which mode validates a field only after the person touches it?"),
     [(L("AutovalidateMode.onUserInteraction", "AutovalidateMode.onUserInteraction"), True, L("Isso: espera a interação.", "Right: it waits for interaction.")),
      (L("AutovalidateMode.always (desde a abertura)", "AutovalidateMode.always (from opening on)"), False, L("Esse valida desde a abertura.", "That one validates from opening.")),
      (L("AutovalidateMode.disabled", "AutovalidateMode.disabled"), False, L("Esse só valida quando você chama validate().", "That one only validates when you call validate()."))],
     L("onUserInteraction = depois da interação.", "onUserInteraction = after interaction."), [L("O nome do modo já diz.", "The mode's name says it."), L("Interação do usuário.", "User interaction.")])],
  resumo=L("O cadastro da farmácia abre com erro e recusa o celular certo da Dona Lurdes.", "The pharmacy sign-up opens with an error and rejects Dona Lurdes's correct mobile number.")))

COD_CONTROLLERS = """class _ProfissionalState extends State<CadastroProfissional> {
  final _nome = TextEditingController();
  final _cpf = TextEditingController();
  final _focoCpf = FocusNode();
  bool _enviando = false;

  @override
  void dispose() {
    _nome.dispose();
    _cpf.dispose();
    super.dispose();
  }
  // ...
}"""

COD_ENVIO = """Future<void> _enviar() async {
  if (!_form.currentState!.validate()) return;
  setState(() => _enviando = true);
  try {
    await api.cadastrar(nome: _nome.text, cpf: _cpf.text);
    if (!mounted) return;
    Navigator.pop(context);
  } on ApiException catch (e) {
    if (!mounted) return;
    setState(() => _erroCpf = e.mensagemDoCampo('cpf'));
  } finally {
    if (mounted) setState(() => _enviando = false);
  }
}

// no build:
FilledButton(
  onPressed: _enviando ? null : _enviar,
  child: Text(_enviando ? 'Enviando…' : 'Cadastrar'),
)"""

M.append(missao("m07b", 7, L("Um formulário de quem trabalha na área", "A form fit for professionals"), "pipo",
  L("O posto de saúde pediu ao Pipo o cadastro de agentes comunitários: nome, CPF, celular e e-mail. Na primeira semana chegaram três reclamações: um agente foi cadastrado duas vezes porque tocou duas vezes em \"Cadastrar\" com a rede lenta; outro perdeu tudo o que digitou quando a internet caiu; e o teste de memória acusou vazamento na tela. A Koala abriu o código com ele.",
    "The health post asked Pipo for a sign-up form for community health workers: name, CPF, mobile and email. In the first week three complaints arrived: one worker was registered twice because they tapped \"Sign up\" twice on a slow network; another lost everything they typed when the internet dropped; and the memory check flagged a leak on the screen. Koala opened the code with him."),
  L("Formulário profissional cuida do que acontece **em volta** da validação. **TextEditingController** e **FocusNode** são objetos com ouvintes: quem cria **descarta no dispose()**. **textInputAction: TextInputAction.next** e **onFieldSubmitted** levam ao próximo campo; **autofillHints** deixam o sistema preencher nome e e-mail; **inputFormatters** filtram a digitação. Checagens que dependem do servidor (CPF já cadastrado) são **assíncronas** e não cabem no validator, que é síncrono: rode-as no envio e mostre o erro no campo. Durante o envio, **desabilite o botão** (onPressed: null) para não enviar duas vezes, e num erro de rede **mantenha o que foi digitado**.",
    "A professional form takes care of what happens **around** validation. **TextEditingController** and **FocusNode** are objects with listeners: whoever creates them **disposes of them in dispose()**. **textInputAction: TextInputAction.next** and **onFieldSubmitted** move to the next field; **autofillHints** let the system fill in name and email; **inputFormatters** filter typing. Checks that depend on the server (CPF already registered) are **asynchronous** and don't fit in the validator, which is synchronous: run them on submit and show the error on the field. While sending, **disable the button** (onPressed: null) so it isn't sent twice, and on a network error **keep what was typed**."),
  [termo(L("FocusNode", "FocusNode"), L("Objeto que representa o foco de um campo; deixa mover o foco por código e precisa de dispose().", "An object representing a field's focus; lets you move focus in code and needs dispose().")),
   termo(L("Envio duplo", "Double submit"), L("A mesma ação enviada duas vezes por toques repetidos enquanto a primeira ainda não terminou.", "The same action sent twice by repeated taps while the first has not finished yet.")),
   termo(L("Validação assíncrona", "Async validation"), L("Checagem que precisa esperar uma resposta (servidor, banco) e por isso roda fora do validator.", "A check that must wait for an answer (server, database) and so runs outside the validator."))],
  [linha(L("O teste de memória acusou vazamento nesta tela. Qual linha do dispose() está faltando? Aponte a linha que cria o objeto esquecido.", "The memory check flagged a leak on this screen. Which line is missing from dispose()? Point to the line that creates the forgotten object."),
     COD_CONTROLLERS, 4,
     L("Os dois controllers são descartados, mas o **FocusNode** criado na linha 4 não: falta `_focoCpf.dispose();`. FocusNode guarda ouvintes e se registra no gerenciador de foco; sem dispose, fica preso na memória.", "Both controllers are disposed of, but the **FocusNode** created on line 4 is not: `_focoCpf.dispose();` is missing. A FocusNode holds listeners and registers with the focus manager; without dispose, it stays stuck in memory."),
     [L("Compare o que é criado no topo com o que aparece no dispose().", "Compare what is created at the top with what appears in dispose()."), L("Um dos três objetos com dispose não aparece lá.", "One of the three disposable objects is missing there.")],
     porques={5: L("Um bool é valor simples: não tem ouvintes nem dispose.", "A bool is a plain value: it has no listeners or dispose."),
              2: L("_nome é descartado na linha 9.", "_nome is disposed of on line 9.")}),
   escolha(L("Para checar se o CPF já existe no servidor, o Pipo escreveu um validator com `await api.cpfExiste(v)`. O que acontece?", "To check whether the CPF already exists on the server, Pipo wrote a validator with `await api.cpfExiste(v)`. What happens?"),
     [(L("Não compila: o validator é síncrono e deve devolver String?, não Future", "It won't compile: the validator is synchronous and returns String?, not Future"), True, L("Isso: um validator async devolveria Future<String?>, que não é o tipo pedido.", "Right: an async validator would return Future<String?>, which is not the required type.")),
      (L("Funciona, mas o Form espera a resposta e trava a tela até o servidor responder", "It works, but the Form awaits the answer and freezes the screen until the server replies"), False, L("O Form não espera Futures nos validators; ele nem aceita esse tipo.", "The Form does not await Futures in validators; it doesn't even accept that type.")),
      (L("Funciona sem problemas, porque o Flutter roda validators em outra thread", "It works fine, because Flutter runs validators on another thread"), False, L("Validators rodam na thread de UI e de forma síncrona.", "Validators run on the UI thread, synchronously."))],
     L("O validator é **síncrono**. Checagem no servidor vai para o **envio**: valide o formato no validator, chame a API ao enviar e, se ela disser que o CPF existe, guarde a mensagem num estado e mostre-a no campo (por exemplo com `forceErrorText` ou um validator que leia esse estado).", "The validator is **synchronous**. Server checks belong in **submit**: validate the format in the validator, call the API on sending and, if it says the CPF exists, store the message in state and show it on the field (for example with `forceErrorText` or a validator that reads that state)."),
     [L("Qual é o tipo de retorno de um validator?", "What is a validator's return type?"), L("Uma função async sempre devolve Future.", "An async function always returns a Future.")]),
   escolha(L("Com a rede lenta, um agente tocou três vezes em \"Cadastrar\". O que no código ao lado impede três cadastros?", "On a slow network, a worker tapped \"Sign up\" three times. What in the code next to it prevents three sign-ups?"),
     [(L("onPressed recebe null enquanto _enviando é true e desativa o botão", "onPressed gets null while _enviando is true, disabling the button"), True, L("Isso: no Flutter, onPressed nulo desabilita o botão até o finally liberar.", "Right: in Flutter, a null onPressed disables the button until finally releases it.")),
      (L("O validate() na primeira linha recusa o segundo e o terceiro toque", "validate() on the first line rejects the second and third taps"), False, L("Os dados continuam válidos no segundo toque; validate() deixaria passar.", "The data is still valid on the second tap; validate() would let it through.")),
      (L("O if (!mounted) return; descarta os toques repetidos", "if (!mounted) return; discards the repeated taps"), False, L("mounted só diz se a tela ainda existe; não segura toques.", "mounted only says whether the screen still exists; it doesn't hold back taps."))],
     L("O estado **_enviando** vira true antes do await e o botão recebe **onPressed: null**: desabilitado, ele não dispara de novo. O **finally** devolve o botão mesmo se der erro. (Do lado do servidor, uma chave de idempotência protege também, como você verá no Mundo 9.)", "The **_enviando** state becomes true before the await and the button gets **onPressed: null**: disabled, it won't fire again. **finally** gives the button back even on error. (On the server side, an idempotency key protects too, as you will see in World 9.)"),
     [L("O que um botão faz quando onPressed é null?", "What does a button do when onPressed is null?"), L("Procure onde _enviando é usado no build.", "Look for where _enviando is used in build.")],
     contexto=codigo(COD_ENVIO, L("Envio do cadastro", "Sending the sign-up"), "cadastro_profissional.dart")),
   multipla(L("A internet caiu no envio. Quais escolhas fazem o agente NÃO perder o que digitou?", "The internet dropped during sending. Which choices make sure the worker does NOT lose what they typed?"),
     [(L("Os textos vivem em controllers do State, que continuam ali depois do erro", "The texts live in controllers in the State, which are still there after the error"), True),
      (L("No catch, mostrar o erro e deixar o formulário aberto, sem Navigator.pop", "In the catch, show the error and leave the form open, without Navigator.pop"), True),
      (L("No catch, chamar _form.currentState!.reset() para começar limpo", "In the catch, call _form.currentState!.reset() to start clean"), False),
      (L("Recriar a tela com pushReplacement para tentar de novo do zero", "Recreate the screen with pushReplacement to try again from scratch"), False),
      (L("Para formulários longos, guardar um rascunho local a cada campo preenchido", "For long forms, save a local draft as each field is filled in"), True)],
     L("O texto sobrevive se o **State continua vivo** (controllers) e se o erro **não fecha nem limpa** a tela. Para formulários longos, um **rascunho local** protege até contra o app ser fechado pelo sistema. reset() e pushReplacement jogam tudo fora.", "The text survives if the **State stays alive** (controllers) and the error **neither closes nor clears** the screen. For long forms, a **local draft** protects even against the system killing the app. reset() and pushReplacement throw everything away."),
     [L("O que apaga o que foi digitado?", "What erases what was typed?"), L("reset e recriar a tela apagam; manter o State preserva.", "reset and recreating the screen erase; keeping the State preserves.")]),
   classificar(L("Ligue cada recurso ao problema que ele resolve no cadastro.", "Match each feature to the problem it solves in the sign-up."),
     [("next", L("Pular de campo", "Moving between fields")), ("auto", L("Preencher sozinho", "Filling in automatically")), ("filtro", L("Filtrar a digitação", "Filtering input"))],
     [(L("textInputAction: TextInputAction.next", "textInputAction: TextInputAction.next"), "next"),
      (L("onFieldSubmitted: (_) => _focoCpf.requestFocus()", "onFieldSubmitted: (_) => _focoCpf.requestFocus()"), "next"),
      (L("autofillHints: const [AutofillHints.email]", "autofillHints: const [AutofillHints.email]"), "auto"),
      (L("inputFormatters: [FilteringTextInputFormatter.digitsOnly]", "inputFormatters: [FilteringTextInputFormatter.digitsOnly]"), "filtro"),
      (L("inputFormatters: [LengthLimitingTextInputFormatter(11)]", "inputFormatters: [LengthLimitingTextInputFormatter(11)]"), "filtro")],
     L("**textInputAction** troca a tecla do teclado para \"próximo\" e **onFieldSubmitted** move o foco; **autofillHints** conversam com o preenchimento do sistema e do gerenciador de senhas; **inputFormatters** filtram ou limitam o que entra.", "**textInputAction** changes the keyboard key to \"next\" and **onFieldSubmitted** moves focus; **autofillHints** talk to the system's autofill and password manager; **inputFormatters** filter or limit what goes in."),
     [L("Qual deles fala com o gerenciador de senhas do celular?", "Which one talks to the phone's password manager?"), L("Formatter muda o texto; action e submitted mudam o foco.", "Formatters change the text; action and submitted change focus.")])],
  escolha(L("Caso novo: no app da padaria, o campo de quantidade usa FilteringTextInputFormatter.digitsOnly. Um cliente cola \"2 unidades\" no campo. O que fica escrito?", "New case: in the bakery app, the quantity field uses FilteringTextInputFormatter.digitsOnly. A customer pastes \"2 units\" into it. What ends up written?"),
     [(L("\"2 unidades\", porque formatter só age em tecla digitada", "\"2 units\", because formatters only act on typed keys"), False, L("Formatters agem em toda mudança de texto, inclusive colar.", "Formatters act on every text change, including pasting.")),
      (L("\"2\", porque o formatter filtra também o texto colado", "\"2\", because the formatter also filters pasted text"), True, L("Isso: o formatter recebe o valor novo inteiro e tira o que não é dígito.", "Right: the formatter receives the whole new value and removes non-digits.")),
      (L("Campo vazio, porque o formatter recusa a colagem inteira", "An empty field, because the formatter rejects the whole paste"), False, L("O filtro tira caracteres; não recusa tudo.", "The filter removes characters; it doesn't reject everything."))],
     L("Um **TextInputFormatter** recebe o valor antigo e o novo a **cada mudança**, digitada ou colada. O digitsOnly mantém só 0 a 9: fica **\"2\"**. Ainda assim, valide no envio: formatter é conforto, não regra de negócio.", "A **TextInputFormatter** receives the old and new value on **every change**, typed or pasted. digitsOnly keeps only 0 to 9: it becomes **\"2\"**. Still validate on submit: a formatter is a convenience, not a business rule."),
     [L("Colar também é uma mudança no texto do campo.", "Pasting is also a change to the field's text."), L("digitsOnly remove letras e espaços.", "digitsOnly removes letters and spaces.")]),
  L("Formulário profissional: **dispose** em controllers e FocusNodes, checagem no servidor **no envio**, botão **desabilitado enquanto envia** e erro que **não apaga** o que foi digitado.", "A professional form: **dispose** of controllers and FocusNodes, server checks **on submit**, button **disabled while sending** and errors that **don't erase** what was typed."),
  [escolha(L("Como evitar o envio duplo enquanto a requisição não volta?", "How do you avoid a double submit while the request hasn't come back?"),
     [(L("Passar onPressed: null enquanto envia", "Pass onPressed: null while sending"), True, L("Isso: o botão fica desabilitado.", "Right: the button is disabled.")),
      (L("Chamar validate() duas vezes seguidas", "Call validate() twice, one after another"), False, L("Validar de novo não segura o segundo toque.", "Validating again doesn't hold back the second tap.")),
      (L("Esconder o teclado com unfocus()", "Hide the keyboard with unfocus()"), False, L("O botão continua tocável.", "The button stays tappable."))],
     L("Botão desabilitado durante o envio.", "Button disabled while sending."), [L("Pense no estado do botão.", "Think about the button's state."), L("onPressed nulo.", "A null onPressed.")]),
   escolha(L("Onde mora a checagem de \"CPF já cadastrado\"?", "Where does the \"CPF already registered\" check live?"),
     [(L("No validator síncrono do campo", "In the field's synchronous validator"), False, L("Ele não pode esperar o servidor.", "It can't wait for the server.")),
      (L("No envio, com o erro no campo", "On submit, error on the field"), True, L("Isso: assíncrono, no envio.", "Right: async, on submit.")),
      (L("No inputFormatter, a cada tecla", "In the inputFormatter, on every key"), False, L("Formatter não chama servidor e não mostra erro.", "A formatter doesn't call servers or show errors."))],
     L("Assíncrono vai para o envio.", "Async goes on submit."), [L("Precisa esperar a resposta.", "It must wait for an answer."), L("O validator não espera.", "The validator doesn't wait.")])],
  resumo=L("O cadastro dos agentes duplica gente, perde texto e vaza memória.", "The worker sign-up duplicates people, loses text and leaks memory.")))

# ======================= Mundo 8 · Storage =======================
M.append(missao("m08a", 8, L("Cada dado na sua gaveta", "Every piece of data in its drawer"), "koala",
  L("O app da padaria precisa lembrar quatro coisas entre uma abertura e outra: o tema escuro que a Dona Lurdes escolheu, o token de login dela, a lista de compras do mês (800 itens, com busca) e as fotos dos bolos de encomenda. O Pipo guardou tudo no shared_preferences, \"porque é o mais fácil\". A Koala pegou o celular velho da vila e mediu.",
    "The bakery app needs to remember four things between launches: the dark theme Dona Lurdes chose, her login token, the monthly shopping list (800 items, with search) and the photos of the cakes ordered. Pipo stored everything in shared_preferences, \"because it's the easiest\". Koala picked up the village's old phone and measured."),
  L("Cada tipo de dado tem sua gaveta. **shared_preferences** guarda **poucos valores pequenos** (bool, número, texto curto) num arquivo simples, sem cifrar: ótimo para preferências. **flutter_secure_storage** usa o **Keychain** (iOS) e o **Keystore** (Android) para **segredos** como tokens. **SQLite** (com **drift** ou **sqflite**) guarda **dados estruturados** com consultas, índices e transações. Arquivos grandes (fotos, PDFs) vão para o disco, numa pasta de **path_provider**, e no banco fica só o caminho. E todo formato que vai mudar precisa de **versão e migração**.",
    "Every kind of data has its drawer. **shared_preferences** stores **a few small values** (bool, number, short text) in a simple, unencrypted file: great for preferences. **flutter_secure_storage** uses the **Keychain** (iOS) and **Keystore** (Android) for **secrets** such as tokens. **SQLite** (with **drift** or **sqflite**) stores **structured data** with queries, indexes and transactions. Large files (photos, PDFs) go to disk, in a **path_provider** folder, with only the path kept in the database. And every format that will change needs a **version and a migration**."),
  [termo(L("Keystore / Keychain", "Keystore / Keychain"), L("Cofres do Android e do iOS para chaves e segredos, protegidos pelo sistema.", "Android and iOS vaults for keys and secrets, protected by the system.")),
   termo(L("Migração", "Migration"), L("Código que converte os dados do formato antigo para o novo quando o app atualiza.", "Code that converts data from the old format to the new one when the app updates.")),
   termo(L("path_provider", "path_provider"), L("Pacote que informa as pastas certas do app no aparelho (documentos, cache, suporte).", "A package that gives the app's proper folders on the device (documents, cache, support)."))],
  [classificar(L("Em que gaveta vai cada dado do app da padaria?", "Which drawer does each piece of the bakery app's data go in?"),
     [("prefs", L("shared_preferences", "shared_preferences")), ("seguro", L("Armazenamento seguro", "Secure storage")), ("banco", L("Banco SQLite", "SQLite database")), ("arquivo", L("Arquivo no disco", "File on disk"))],
     [(L("Tema escuro ligado", "Dark theme on"), "prefs"),
      (L("Token de login da Dona Lurdes", "Dona Lurdes's login token"), "seguro"),
      (L("Lista de 800 itens com busca por nome", "List of 800 items with search by name"), "banco"),
      (L("Foto de 3 MB do bolo de encomenda", "3 MB photo of the ordered cake"), "arquivo"),
      (L("Idioma escolhido (pt ou en)", "Chosen language (pt or en)"), "prefs"),
      (L("Histórico de pedidos com data, total e itens", "Order history with date, total and items"), "banco")],
     L("Preferência pequena → **shared_preferences**; segredo → **armazenamento seguro**; dados com estrutura e consulta → **banco**; binário grande → **arquivo** (e o caminho no banco).", "Small preference → **shared_preferences**; secret → **secure storage**; structured, queryable data → **database**; large binary → **file** (with the path in the database)."),
     [L("Pergunte: é segredo? É grande? Precisa de busca?", "Ask: is it secret? Is it large? Does it need searching?"), L("Foto em banco ou em preferência pesa; token em preferência fica legível.", "A photo in a database or preference is heavy; a token in preferences is readable.")]),
   lab(L("Arrume as gavetas: token protegido, lista que aguenta busca e uma atualização que não quebre quem já tem dados.", "Sort the drawers: a protected token, a list that handles search and an update that doesn't break existing users."),
     "armazenar", ["token", "lista", "versao"], {"token": "prefs", "lista": "prefsJson", "versao": "sem"},
     ["token_seguro", "lista_consultavel", "migra"], {"token": "seguro", "lista": "banco", "versao": "migracao"},
     L("Token no **flutter_secure_storage** (cifrado pelo sistema), lista no **banco** com consulta e índice, e **schemaVersion + migração** para a versão 2 acrescentar a coluna \"comprado\" sem apagar nada.", "Token in **flutter_secure_storage** (encrypted by the system), list in the **database** with queries and an index, and **schemaVersion + migration** so version 2 can add the \"bought\" column without wiping anything."),
     [L("Leia o relatório da prévia: cada linha vermelha aponta um ajuste.", "Read the preview report: each red line points to a setting."), L("Segredo no cofre, lista no banco, versão com migração.", "Secret in the vault, list in the database, version with migration.")]),
   numero(L("A lista de 800 itens está num JSON de 96 KB numa chave do shared_preferences. Cada busca lê e decodifica o JSON inteiro. Se a Dona Lurdes digita \"farinha\" e o app busca a cada letra, quantos KB são decodificados nessa palavra?", "The 800-item list sits in a 96 KB JSON in one shared_preferences key. Every search reads and decodes the whole JSON. If Dona Lurdes types \"farinha\" and the app searches on each letter, how many KB are decoded for that word?"),
     672, L("\"farinha\" tem 7 letras: 7 × 96 KB = **672 KB** decodificados para achar uma palavra. Num banco com índice, cada busca lê só as linhas que casam.", "\"farinha\" has 7 letters: 7 × 96 KB = **672 KB** decoded to find one word. In a database with an index, each search reads only the matching rows."),
     [L("Conte as letras de \"farinha\".", "Count the letters in \"farinha\"."), L("7 buscas, cada uma com 96 KB.", "7 searches, each with 96 KB.")], unidade="KB", tolerancia=0.5,
     dica_erro=L("Uma busca por letra: multiplique o número de letras por 96.", "One search per letter: multiply the number of letters by 96.")),
   linha(L("Na versão 2 do banco, a lista ganhou a coluna \"comprado\". Quem já tinha o app abre e trava. Qual linha precisa mudar para a migração rodar?", "In version 2 of the database, the list gained a \"bought\" column. Anyone who already had the app opens it and it crashes. Which line must change for the migration to run?"),
     """class Itens extends Table {
  IntColumn get id => integer().autoIncrement()();
  TextColumn get nome => text()();
  BoolColumn get comprado => boolean().withDefault(const Constant(false))();
}

@DriftDatabase(tables: [Itens])
class BancoPadaria extends _$BancoPadaria {
  BancoPadaria(super.e);

  @override
  int get schemaVersion => 1;

  @override
  MigrationStrategy get migration => MigrationStrategy(
    onUpgrade: (m, de, para) async {
      if (de < 2) await m.addColumn(itens, itens.comprado);
    },
  );
}""", 12,
     L("A migração está escrita, mas o **schemaVersion** continua **1**: o drift compara a versão salva no aparelho (1) com a do código (1), não vê mudança e nunca chama onUpgrade. Subir para **2** faz a migração rodar uma vez.", "The migration is written, but **schemaVersion** is still **1**: drift compares the version stored on the device (1) with the one in the code (1), sees no change and never calls onUpgrade. Raising it to **2** makes the migration run once."),
     [L("O que o drift compara para decidir se roda onUpgrade?", "What does drift compare to decide whether to run onUpgrade?"), L("A migração pede de < 2, mas qual número o banco anuncia?", "The migration asks for de < 2, but which number does the database announce?")],
     porques={4: L("A coluna nova está certa, com valor padrão para as linhas antigas.", "The new column is right, with a default for old rows."),
              16: L("A condição está certa: roda para quem vem da versão 1.", "The condition is right: it runs for anyone coming from version 1.")}),
   escolha(L("A foto de 3 MB do bolo foi salva em base64 numa coluna TEXT do banco. Qual é o problema principal?", "The 3 MB cake photo was saved as base64 in a TEXT column of the database. What is the main problem?"),
     [(L("O base64 cresce um terço e toda consulta da tabela arrasta esses megabytes", "Base64 grows it by a third and every query on the table drags those megabytes"), True, L("Isso: binário grande vai para arquivo; no banco fica o caminho.", "Right: large binaries go to files; the database keeps the path.")),
      (L("O SQLite não aceita textos com mais de 1 MB em nenhuma coluna, então a gravação falha", "SQLite doesn't accept text over 1 MB in any column, so the write fails"), False, L("O SQLite aceita textos bem maiores; o problema é desempenho e tamanho.", "SQLite accepts much larger text; the problem is performance and size.")),
      (L("Fotos em banco são apagadas pelo sistema quando falta espaço, junto com o cache do app", "Photos in a database are deleted by the system when space runs low, along with the app cache"), False, L("O sistema limpa a pasta de cache, não o banco na pasta de dados.", "The system clears the cache folder, not the database in the data folder."))],
     L("Base64 ocupa **~33% a mais** e deixa linhas gordas: consultas, backups e migrações ficam lentos. Grave a foto como **arquivo** (pasta de documentos do path_provider) e guarde o **caminho** no banco.", "Base64 takes **~33% more** space and makes fat rows: queries, backups and migrations get slow. Save the photo as a **file** (path_provider's documents folder) and store the **path** in the database."),
     [L("Quanto o base64 aumenta um arquivo?", "How much does base64 grow a file?"), L("Pense em cada SELECT da tabela de encomendas.", "Think of every SELECT on the orders table.")])],
  escolha(L("Caso novo: o app do posto de saúde precisa guardar o número do cartão do SUS para preencher formulários e a data da última vacina de cada pessoa da família, com histórico. Qual combinação faz sentido?", "New case: the health post app needs to keep the SUS card number to fill in forms and the date of each family member's last vaccine, with history. Which combination makes sense?"),
     [(L("Cartão no armazenamento seguro e vacinas num banco com uma tabela por pessoa", "Card in secure storage and vaccines in a database with one table per person"), False, L("Uma tabela por pessoa não escala: é uma tabela de vacinas com coluna de pessoa.", "One table per person doesn't scale: it's one vaccines table with a person column.")),
      (L("Cartão no cofre seguro e vacinas numa tabela com pessoa, vacina e data", "Card in the secure vault and vaccines in one table: person, vaccine, date"), True, L("Isso: dado pessoal sensível protegido, histórico estruturado e consultável.", "Right: sensitive personal data protected, structured and queryable history.")),
      (L("Tudo no shared_preferences, com uma chave por pessoa e o histórico em JSON", "Everything in shared_preferences, one key per person and the history as JSON"), False, L("Dado de saúde em texto puro e histórico sem consulta.", "Health data in plain text and history without queries."))],
     L("Número de documento de saúde é **dado pessoal sensível**: vai para o **cofre**. O histórico é estruturado e cresce: **uma tabela** com pessoa, vacina e data, consultável e com migração.", "A health document number is **sensitive personal data**: it goes in the **vault**. The history is structured and grows: **one table** with person, vaccine and date, queryable and migratable."),
     [L("Qual dado é sensível? Qual dado é uma lista que cresce?", "Which data is sensitive? Which is a growing list?"), L("Uma tabela com uma coluna para a pessoa basta.", "One table with a column for the person is enough.")]),
  L("**Preferência** pequena, **segredo** no cofre, **estrutura** no banco, **binário** em arquivo, e todo formato com **versão e migração**.", "Small **preference**, **secret** in the vault, **structure** in the database, **binary** in a file, and every format with a **version and migration**."),
  [escolha(L("Onde guardar um token de login no Flutter?", "Where do you keep a login token in Flutter?"),
     [(L("flutter_secure_storage", "flutter_secure_storage"), True, L("Isso: Keychain e Keystore.", "Right: Keychain and Keystore.")),
      (L("shared_preferences", "shared_preferences"), False, L("Fica em texto puro.", "It stays in plain text.")),
      (L("Uma constante no código", "A constant in the code"), False, L("Token muda por pessoa e não vai no código.", "Tokens differ per person and never go in code."))],
     L("Segredo vai para o armazenamento seguro.", "Secrets go to secure storage."), [L("É segredo.", "It's a secret."), L("Cofre do sistema.", "The system vault.")])],
  resumo=L("O Pipo guardou preferência, token, lista e fotos tudo no mesmo lugar.", "Pipo stored preferences, token, list and photos all in the same place.")))

M.append(missao("m08b", 8, L("A lista que funciona sem internet", "The list that works offline"), "lurdes",
  L("No mercado da vila não pega sinal. A Dona Lurdes abre a lista de compras lá dentro e o app mostra \"Sem conexão\" no lugar da lista. Ela marca os itens no papel. Pior: o filho dela, de casa, tinha acrescentado \"fermento\" pelo celular dele, e quando ela voltou a ter sinal a lista dela sobrescreveu a do filho. O fermento sumiu.",
    "There's no signal inside the village market. Dona Lurdes opens the shopping list there and the app shows \"No connection\" instead of the list. She ticks items on paper. Worse: her son, at home, had added \"yeast\" from his phone, and when she got signal back her list overwrote her son's. The yeast vanished."),
  L("**Offline primeiro** inverte a ordem: o app **lê e grava no banco local** sempre, e a tela mostra o banco. A rede só **sincroniza** em segundo plano. Cada alteração vira um registro numa **fila de sincronização** (com id único), enviada quando há conexão e apagada só quando o servidor confirma. Quando dois aparelhos mudam o mesmo dado, há **conflito**: \"**última escrita vence**\" é simples mas perde dados; **mesclar por item** (cada item com seu id e sua data de alteração, remoções marcadas em vez de apagadas) preserva o trabalho dos dois. E lembre: o que está no aparelho pode ser alterado por quem tem o aparelho, então **regra de segurança mora no servidor**.",
    "**Offline first** flips the order: the app **always reads and writes the local database**, and the screen shows the database. The network only **syncs** in the background. Every change becomes a record in a **sync queue** (with a unique id), sent when there is a connection and deleted only when the server confirms. When two devices change the same data, there is a **conflict**: \"**last write wins**\" is simple but loses data; **merging per item** (each item with its own id and change time, deletions marked rather than erased) preserves both people's work. And remember: what's on the device can be changed by whoever holds it, so **security rules live on the server**."),
  [termo(L("Fila de sincronização", "Sync queue"), L("Lista local de alterações ainda não confirmadas pelo servidor.", "A local list of changes the server hasn't confirmed yet.")),
   termo(L("Conflito", "Conflict"), L("Duas alterações no mesmo dado, feitas em aparelhos diferentes sem um saber do outro.", "Two changes to the same data, made on different devices without either knowing.")),
   termo(L("Lápide (tombstone)", "Tombstone"), L("Marca de \"apagado\" que fica guardada para a remoção também ser sincronizada.", "A \"deleted\" mark kept so the deletion can be synced too."))],
  [ordenar(L("Ponha em ordem o que acontece quando a Dona Lurdes marca \"farinha\" como comprada dentro do mercado, sem sinal.", "Put in order what happens when Dona Lurdes ticks \"flour\" as bought inside the market, with no signal."),
     [L("O app grava comprado = true no banco local, com a hora da alteração", "The app writes bought = true in the local database, with the change time"),
      L("A tela, que observa o banco, mostra a farinha riscada na hora", "The screen, which watches the database, shows flour crossed out at once"),
      L("A alteração entra na fila de sincronização com um id único", "The change goes into the sync queue with a unique id"),
      L("O sinal volta e o app envia a fila ao servidor", "The signal returns and the app sends the queue to the server"),
      L("O servidor confirma e só então o item sai da fila", "The server confirms and only then the item leaves the queue")],
     L("Local primeiro (banco e tela), depois fila, depois rede, e a fila só esvazia com **confirmação**: se a conexão cair no meio do envio, nada se perde.", "Local first (database and screen), then queue, then network, and the queue only empties on **confirmation**: if the connection drops mid-send, nothing is lost."),
     [L("A tela depende da rede ou do banco?", "Does the screen depend on the network or the database?"), L("Apagar da fila antes da confirmação arrisca perder a alteração.", "Removing from the queue before confirmation risks losing the change.")]),
   escolha(L("O app do Pipo sincroniza assim: ao voltar o sinal, envia a lista inteira do aparelho e o servidor substitui a dele. Por que o fermento do filho sumiu?", "Pipo's app syncs like this: when signal returns, it sends the device's whole list and the server replaces its own. Why did the son's yeast vanish?"),
     [(L("Última escrita vence: a lista inteira da mãe, enviada depois, apagou a do filho", "Last write wins: the mother's whole list, sent later, erased the son's"), True, L("Isso: substituir o todo descarta tudo o que o outro aparelho fez.", "Right: replacing the whole thing discards everything the other device did.")),
      (L("Porque o servidor estava fora do ar quando o filho acrescentou o fermento pelo celular", "Because the server was down when the son added the yeast from his phone"), False, L("O filho tinha sinal em casa e o fermento chegou ao servidor.", "The son had signal at home and the yeast reached the server.")),
      (L("Porque o banco local da Dona Lurdes não tinha a coluna de data e perdeu a migração", "Because Dona Lurdes's local database lacked the date column and missed the migration"), False, L("A migração não tem relação: o problema é a estratégia de mesclagem.", "The migration is unrelated: the problem is the merge strategy."))],
     L("Enviar o **estado inteiro** e substituir é \"última escrita vence\" no nível da lista: quem sincroniza por último apaga o que o outro fez. Sincronize **alterações por item** e mescle.", "Sending the **whole state** and replacing it is \"last write wins\" at list level: whoever syncs last erases what the other did. Sync **per-item changes** and merge."),
     [L("O que o servidor faz com a lista que chega?", "What does the server do with the list that arrives?"), L("Substituir o todo apaga o que o filho fez.", "Replacing the whole thing erases what the son did.")]),
   multipla(L("Para mesclar a lista sem perder o trabalho de ninguém, o que cada item precisa ter?", "To merge the list without losing anyone's work, what does each item need?"),
     [(L("Um id único gerado no aparelho (por exemplo um UUID)", "A unique id generated on the device (for example a UUID)"), True),
      (L("A data e hora da última alteração daquele item", "The date and time of that item's last change"), True),
      (L("Uma marca de apagado em vez de sumir da tabela", "A deleted mark instead of disappearing from the table"), True),
      (L("A posição na lista como identificador", "Its position in the list as the identifier"), False),
      (L("O nome do item como chave única", "The item's name as the unique key"), False)],
     L("Com **id próprio**, dois aparelhos criam itens sem colidir; com **data de alteração** por item, o servidor decide campo a campo; com **lápide**, a remoção também viaja. Posição muda quando alguém insere, e nome repete (\"pão\" duas vezes).", "With **its own id**, two devices create items without colliding; with a per-item **change time**, the server decides field by field; with a **tombstone**, deletion travels too. Position changes when someone inserts, and names repeat (\"bread\" twice)."),
     [L("O que identifica um item para sempre, mesmo se a lista mudar?", "What identifies an item forever, even if the list changes?"), L("Se o item some da tabela, como o outro aparelho fica sabendo?", "If the item disappears from the table, how does the other device find out?")]),
   escolha(L("O app da padaria guarda no banco local o campo `desconto_funcionario = true` e, se estiver true, manda o pedido com 20% de desconto. O que está errado?", "The bakery app stores `desconto_funcionario = true` in the local database and, if true, sends the order with a 20% discount. What is wrong?"),
     [(L("Quem tem o aparelho pode editar o banco local e se dar o desconto; o servidor precisa decidir", "Whoever holds the device can edit the local database and grant themselves the discount; the server must decide"), True, L("Isso: dado local é do aparelho, não é prova de nada.", "Right: local data belongs to the device and proves nothing.")),
      (L("O SQLite não guarda bool, então o valor vira texto e o desconto nunca é aplicado", "SQLite has no bool, so the value becomes text and the discount is never applied"), False, L("Drift guarda bool como inteiro 0/1 e lê de volta sem problema.", "Drift stores bools as integers 0/1 and reads them back fine.")),
      (L("O desconto devia ficar no shared_preferences, que o sistema operacional protege melhor", "The discount should be in shared_preferences, which the operating system protects better"), False, L("Preferências são ainda mais fáceis de editar.", "Preferences are even easier to edit."))],
     L("Banco local, preferências e até o código do app estão **nas mãos de quem tem o aparelho** (root, backup, app modificado). Preço, desconto e permissão são decididos **no servidor**; o local serve para experiência, não para confiança.", "Local database, preferences and even the app's code are **in the hands of whoever holds the device** (root, backups, modified apps). Price, discount and permission are decided **on the server**; local data is for experience, not trust."),
     [L("Quem controla o arquivo do banco no celular?", "Who controls the database file on the phone?"), L("Regra de dinheiro não pode depender do aparelho.", "Money rules can't depend on the device.")]),
   escolha(L("Para a tela mostrar o banco e se atualizar sozinha a cada mudança, qual código de drift combina com offline primeiro?", "For the screen to show the database and update itself on every change, which drift code fits offline first?"),
     [(L("StreamBuilder sobre db.select(db.itens).watch()", "StreamBuilder over db.select(db.itens).watch()"), True, L("Isso: watch() emite de novo a cada alteração na tabela.", "Right: watch() emits again on every change to the table.")),
      (L("FutureBuilder sobre http.get da lista no servidor", "FutureBuilder over an http.get of the list on the server"), False, L("Isso depende da rede, o contrário de offline primeiro.", "That depends on the network, the opposite of offline first.")),
      (L("FutureBuilder sobre db.select(db.itens).get() no build", "FutureBuilder over db.select(db.itens).get() in build"), False, L("get() lê uma vez só; e criar o Future no build repete a consulta.", "get() reads only once; and creating the Future in build repeats the query."))],
     L("**watch()** devolve um **Stream** que emite a lista nova sempre que a tabela muda, seja pelo toque da pessoa, seja pela sincronização. A tela observa o banco; a rede só alimenta o banco.", "**watch()** returns a **Stream** that emits the new list whenever the table changes, whether from a tap or from sync. The screen watches the database; the network only feeds the database."),
     [L("Qual método fica avisando mudanças, em vez de ler uma vez?", "Which method keeps announcing changes, instead of reading once?"), L("Stream continua; Future termina.", "A Stream continues; a Future ends.")])],
  escolha(L("Caso novo: o app de agendamento do posto funciona offline. Dois agentes, sem sinal, marcam pessoas diferentes para o mesmo horário das 9h com a única médica. Qual estratégia é honesta?", "New case: the health post booking app works offline. Two workers, with no signal, book different people into the same 9am slot with the only doctor. Which strategy is honest?"),
     [(L("Última escrita vence, porque quem sincronizou por último tem a informação mais recente", "Last write wins, because whoever synced last has the most recent information"), False, L("Uma pessoa perde a consulta sem saber.", "One person loses the appointment without knowing.")),
      (L("Mesclar os dois, deixando as duas pessoas marcadas no mesmo horário da mesma médica", "Merge both, leaving both people booked into the same slot with the same doctor"), False, L("Mesclar aqui cria uma agenda impossível.", "Merging here creates an impossible schedule.")),
      (L("Marcar como pendente e o servidor confirmar ou recusar, avisando quem perdeu", "Mark it pending and let the server confirm or refuse, telling whoever lost"), True, L("Isso: recurso único exige um juiz central e aviso claro.", "Right: a single resource needs a central judge and a clear notice."))],
     L("Nem todo dado se mescla. Lista de compras aceita mesclar; **recurso único** (vaga, estoque, assento) precisa do **servidor como juiz**: offline, o app registra como **pendente**, e quem perde a disputa é **avisado** com alternativa.", "Not all data merges. A shopping list accepts merging; a **single resource** (slot, stock, seat) needs the **server as judge**: offline, the app records it as **pending**, and whoever loses the race is **told**, with an alternative."),
     [L("Duas pessoas podem ocupar a mesma vaga?", "Can two people take the same slot?"), L("Quem decide de verdade é o servidor, e alguém precisa ser avisado.", "The server truly decides, and someone must be told.")]),
  L("**Offline primeiro**: tela lê o banco, alterações vão para uma **fila** confirmada pelo servidor, conflito se resolve **por item** (ou pelo servidor, se o recurso é único), e **regra de confiança mora no servidor**.", "**Offline first**: the screen reads the database, changes go to a **queue** confirmed by the server, conflicts are resolved **per item** (or by the server, if the resource is unique), and **trust rules live on the server**."),
  [escolha(L("Quando um item sai da fila de sincronização?", "When does an item leave the sync queue?"),
     [(L("Quando o servidor confirma", "When the server confirms receipt"), True, L("Isso.", "Right.")),
      (L("Assim que o app tenta enviar", "As soon as the app tries to send"), False, L("Se a conexão cair no meio, perde-se.", "If the connection drops midway, it's lost.")),
      (L("Quando o app é fechado", "When the app is closed"), False, L("Fechar o app não confirma nada.", "Closing the app confirms nothing."))],
     L("Só com confirmação.", "Only on confirmation."), [L("E se a rede cair no meio?", "What if the network drops midway?"), L("Confirmação do servidor.", "Server confirmation.")]),
   escolha(L("Por que usar lápide em vez de apagar a linha?", "Why use a tombstone instead of deleting the row?"),
     [(L("Para o servidor ir rápido", "To speed the server up"), False, L("Lápides até ocupam espaço.", "Tombstones even take up space.")),
      (L("Para a remoção sincronizar", "So the deletion syncs too"), True, L("Isso: sem marca, o outro aparelho não sabe.", "Right: without a mark, the other device doesn't know.")),
      (L("Para poder desfazer sem internet", "To be able to undo offline"), False, L("Pode ajudar, mas não é o motivo principal.", "It may help, but it isn't the main reason."))],
     L("A remoção precisa viajar.", "The deletion needs to travel."), [L("Como o outro aparelho fica sabendo?", "How does the other device find out?"), L("Sincronizar a remoção.", "Syncing the deletion.")])],
  resumo=L("A lista some no mercado sem sinal, e a sincronização apaga o fermento do filho.", "The list vanishes in the market with no signal, and syncing erases the son's yeast.")))

# ======================= Mundo 9 · Network =======================
COD_ONIBUS = """import 'dart:convert';
import 'package:http/http.dart' as http;

class Horario {
  final String linha;
  final DateTime saida;
  const Horario(this.linha, this.saida);

  factory Horario.fromJson(Map<String, Object?> json) {
    return switch (json) {
      {'linha': String l, 'saida': String s} => Horario(l, DateTime.parse(s)),
      _ => throw FormatException('Horário inválido: $json'),
    };
  }
}

Future<List<Horario>> buscarHorarios(String linha) async {
  final url = Uri.https('api.kora.app', '/onibus/$linha', {'dia': 'hoje'});
  final r = await http.get(url);
  if (r.statusCode != 200) {
    throw HttpException('HTTP ${r.statusCode}');
  }
  final lista = jsonDecode(r.body) as List<Object?>;
  return [for (final j in lista) Horario.fromJson(j as Map<String, Object?>)];
}"""

COD_FUTURE_BUILD = """class _OnibusState extends State<Onibus> {
  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<Horario>>(
      future: buscarHorarios('110'),
      builder: (context, snap) {
        if (!snap.hasData) return const CircularProgressIndicator();
        return ListaHorarios(snap.data!);
      },
    );
  }
}"""

M.append(missao("m09a", 9, L("Os horários do ônibus 110", "The number 110 bus times"), "pipo",
  L("O Pipo fez a tela de horários do ônibus 110 consumindo a API da prefeitura de Kora. Na mesa dele funciona. No ponto de ônibus, a Dona Lurdes vê uma bolinha girando para sempre quando a rede está ruim, uma tela branca quando a API sai do ar e, toda vez que ela gira o celular, o app faz outra requisição. A Koala sentou com ele para entender o caminho do dado.",
    "Pipo built the number 110 bus times screen using the Kora council's API. On his desk it works. At the bus stop, Dona Lurdes sees a spinner forever when the network is bad, a white screen when the API goes down and, every time she rotates her phone, the app makes another request. Koala sat down with him to follow the data's path."),
  L("Uma chamada de rede tem etapas e cada uma pode falhar. Monte a URL com **Uri.https** (escapa os parâmetros). **http.get** devolve uma **Response**: confira o **statusCode** antes de ler o corpo (404, 500 e 503 também chegam como resposta). **jsonDecode** devolve `Object?`: converta para tipos seus com **fromJson**; no Dart 3, um **switch com padrão de mapa** confere chaves e tipos de uma vez e falha com clareza. Na tela, o **Future** de um **FutureBuilder** deve ser criado **uma vez** (no initState, guardado num campo): se ele nasce no build, cada redesenho (girar a tela, abrir o teclado) dispara outra requisição. E trate **quatro estados**: carregando, erro, vazio e dados.",
    "A network call has stages and each can fail. Build the URL with **Uri.https** (it escapes the parameters). **http.get** returns a **Response**: check **statusCode** before reading the body (404, 500 and 503 arrive as responses too). **jsonDecode** returns `Object?`: turn it into your own types with **fromJson**; in Dart 3, a **switch with a map pattern** checks keys and types at once and fails clearly. On screen, the **Future** of a **FutureBuilder** must be created **once** (in initState, kept in a field): if it is born in build, every rebuild (rotating, opening the keyboard) fires another request. And handle **four states**: loading, error, empty and data."),
  [termo(L("statusCode", "statusCode"), L("Número da resposta HTTP: 2xx sucesso, 4xx erro do pedido, 5xx erro do servidor.", "The HTTP response number: 2xx success, 4xx request error, 5xx server error.")),
   termo(L("fromJson", "fromJson"), L("Construtor que transforma o mapa genérico do JSON num objeto com tipos.", "A constructor that turns the JSON's generic map into a typed object.")),
   termo(L("Padrão de mapa", "Map pattern"), L("No Dart 3, `{'chave': String x}` confere a chave e o tipo e já extrai o valor.", "In Dart 3, `{'key': String x}` checks the key and type and extracts the value."))],
  [escolha(L("A API respondeu 503 (servidor fora). O que este código faz?", "The API answered 503 (server down). What does this code do?"),
     [(L("Lança HttpException('HTTP 503') antes de tentar ler o JSON", "Throws HttpException('HTTP 503') before trying to read the JSON"), True, L("Isso: o if do statusCode barra a resposta de erro.", "Right: the statusCode check stops the error response.")),
      (L("http.get lança uma exceção sozinho, porque 503 não é sucesso", "http.get throws an exception on its own, because 503 isn't success"), False, L("O pacote http não lança por status: 503 chega como Response normal.", "The http package doesn't throw on status: 503 arrives as a normal Response.")),
      (L("Devolve uma lista vazia, porque o corpo do 503 não tem horários", "Returns an empty list, because the 503 body has no times"), False, L("O código nunca chega ao jsonDecode com status diferente de 200.", "The code never reaches jsonDecode with a status other than 200."))],
     L("O pacote **http** só lança erro quando **não há resposta** (sem rede, DNS). Um **503** é uma resposta: quem decide que é erro é o seu **if (r.statusCode != 200)**. Sem esse if, o app tentaria decodificar uma página de erro como JSON.", "The **http** package only throws when there is **no response** (no network, DNS). A **503** is a response: your **if (r.statusCode != 200)** decides it is an error. Without that if, the app would try to decode an error page as JSON."),
     [L("O http.get lança exceção por causa do número do status?", "Does http.get throw because of the status number?"), L("Veja o que vem logo depois do await.", "See what comes right after the await.")],
     contexto=codigo(COD_ONIBUS, L("Buscando os horários", "Fetching the times"), "onibus_api.dart")),
   escolha(L("A prefeitura mudou a API e agora manda `{\"linha\": 110, \"saida\": \"...\"}`, com a linha como número. O que o fromJson com switch faz?", "The council changed the API and now sends `{\"linha\": 110, \"saida\": \"...\"}`, with the line as a number. What does the switch-based fromJson do?"),
     [(L("Converte 110 para \"110\" automaticamente e segue normal", "Converts 110 to \"110\" automatically and carries on"), False, L("Dart não converte tipos sozinho; o padrão exige String.", "Dart doesn't convert types on its own; the pattern requires a String.")),
      (L("Cai no ramo _ e lança FormatException com o horário errado", "Falls into the _ branch and throws a FormatException with the bad time"), True, L("Isso: o padrão {'linha': String l} não casa com um int.", "Right: the pattern {'linha': String l} doesn't match an int.")),
      (L("Cria o Horario com linha nula, porque a chave existe mas o tipo não", "Creates the Horario with a null line, because the key exists but the type doesn't"), False, L("O campo é String não anulável; o padrão simplesmente não casa.", "The field is a non-nullable String; the pattern just doesn't match."))],
     L("O padrão de mapa confere **chave e tipo**. 110 é int, não String: nenhum caso casa, e o **_** lança **FormatException** com o JSON recebido. Falhar alto e cedo é melhor que gravar um horário torto.", "The map pattern checks **key and type**. 110 is an int, not a String: no case matches, and **_** throws a **FormatException** with the JSON received. Failing loudly and early beats storing a crooked time."),
     [L("O padrão diz String l. O que chegou?", "The pattern says String l. What arrived?"), L("Quando nenhum caso casa, qual ramo roda?", "When no case matches, which branch runs?")],
     contexto=codigo(COD_ONIBUS, L("Buscando os horários", "Fetching the times"), "onibus_api.dart")),
   linha(L("Cada vez que a Dona Lurdes gira o celular, o app chama a API de novo. Qual linha causa isso?", "Every time Dona Lurdes rotates her phone, the app calls the API again. Which line causes it?"),
     COD_FUTURE_BUILD, 5,
     L("O Future é criado **dentro do build**: girar a tela, abrir o teclado ou qualquer setState redesenha, cria um **Future novo** e o FutureBuilder recomeça a requisição. Crie no **initState** (`_horarios = buscarHorarios('110');`) e passe o campo.", "The Future is created **inside build**: rotating, opening the keyboard or any setState rebuilds, creates a **new Future** and the FutureBuilder restarts the request. Create it in **initState** (`_horarios = buscarHorarios('110');`) and pass the field."),
     [L("Quantas vezes o build roda na vida de uma tela?", "How many times does build run in a screen's life?"), L("Procure onde buscarHorarios é chamado.", "Find where buscarHorarios is called.")],
     porques={7: L("Essa linha trata o carregamento (de um jeito incompleto), mas não cria requisições.", "This line handles loading (incompletely), but creates no requests.")}),
   lab(L("Deixe a tela dos horários honesta nos quatro casos: resposta ok, rede lenta, servidor fora e dia sem ônibus.", "Make the bus times screen honest in all four cases: ok answer, slow network, server down and a day with no buses."),
     "rede", ["carregando", "erro", "limite", "vazio"], {"carregando": False, "erro": "ignora", "limite": "sem", "vazio": False},
     ["trata_carregando", "trata_erro", "trata_lenta", "trata_vazio"], {"carregando": True, "erro": "amigavel", "limite": "dez", "vazio": True},
     L("Quatro estados, quatro respostas: **indicador** enquanto espera, **timeout de 10 s** para a rede lenta virar erro, **mensagem clara com Tentar de novo** no erro e **estado vazio** que explica o feriado. A exceção crua assusta e não diz o que fazer.", "Four states, four answers: an **indicator** while waiting, a **10 s timeout** so a slow network becomes an error, a **clear message with Try again** on error and an **empty state** explaining the holiday. The raw exception scares and doesn't say what to do."),
     [L("Olhe as quatro prévias lado a lado; cada uma pede um ajuste.", "Look at the four previews side by side; each asks for a setting."), L("Sem timeout, a rede lenta nunca vira erro.", "Without a timeout, a slow network never becomes an error.")]),
   ordenar(L("Ponha em ordem o caminho do dado, da tela até a lista de horários.", "Put the data's path in order, from the screen to the list of times."),
     [L("initState cria o Future e guarda num campo", "initState creates the Future and keeps it in a field"),
      L("Uri.https monta a URL com o parâmetro dia=hoje escapado", "Uri.https builds the URL with the dia=hoje parameter escaped"),
      L("http.get envia a requisição e espera a Response", "http.get sends the request and awaits the Response"),
      L("O statusCode é conferido antes de ler o corpo", "The statusCode is checked before reading the body"),
      L("jsonDecode e fromJson transformam o corpo em List<Horario>", "jsonDecode and fromJson turn the body into List<Horario>"),
      L("O FutureBuilder recebe os dados e desenha a lista", "The FutureBuilder receives the data and draws the list")],
     L("Criar uma vez, montar, enviar, **conferir o status**, converter com tipos e só então desenhar. Pular a conferência do status é o erro mais comum.", "Create once, build, send, **check the status**, convert with types and only then draw. Skipping the status check is the most common mistake."),
     [L("O que precisa acontecer antes de qualquer requisição?", "What has to happen before any request?"), L("Status antes de JSON; JSON antes da tela.", "Status before JSON; JSON before the screen.")])],
  escolha(L("Caso novo: a farmácia busca o estoque com `http.get(Uri.parse('https://api.kora.app/estoque?busca=' + termo))`. A Dona Lurdes busca \"pomada & curativo\". O que acontece?", "New case: the pharmacy fetches stock with `http.get(Uri.parse('https://api.kora.app/estoque?busca=' + termo))`. Dona Lurdes searches \"ointment & plaster\". What happens?"),
     [(L("O & corta a busca em dois e o servidor recebe só \"pomada \"", "The & splits the search and the server only gets \"ointment \""), True, L("Isso: & separa parâmetros na query string; concatenar não escapa.", "Right: & separates parameters in the query string; concatenation doesn't escape.")),
      (L("Uri.parse escapa o & sozinho e o servidor recebe o termo completo", "Uri.parse escapes the & by itself and the server gets the full term"), False, L("Uri.parse lê o texto como já é: o & vira separador.", "Uri.parse reads the text as it is: the & becomes a separator.")),
      (L("O http.get lança FormatException por causa do espaço no endereço", "http.get throws a FormatException because of the space in the address"), False, L("O espaço é tolerado; o problema silencioso é o &.", "The space is tolerated; the silent problem is the &."))],
     L("Concatenar texto em URL é bug à espera: **&**, **#** e **?** mudam o sentido. `Uri.https('api.kora.app', '/estoque', {'busca': termo})` escapa cada valor (& vira %26) e o servidor recebe o termo inteiro.", "Concatenating text into a URL is a bug waiting to happen: **&**, **#** and **?** change the meaning. `Uri.https('api.kora.app', '/estoque', {'busca': termo})` escapes each value (& becomes %26) and the server gets the whole term."),
     [L("Que papel o & tem numa query string?", "What role does & play in a query string?"), L("Concatenação não escapa nada.", "Concatenation escapes nothing.")]),
  L("Rede tem **quatro estados**: confira o **status**, converta com **tipos**, crie o **Future uma vez** e mostre carregando, erro, vazio e dados.", "The network has **four states**: check the **status**, convert with **types**, create the **Future once** and show loading, error, empty and data."),
  [escolha(L("Onde criar o Future de um FutureBuilder?", "Where should a FutureBuilder's Future be created?"),
     [(L("No initState, guardado num campo", "In initState, kept in a field"), True, L("Isso: uma vez só.", "Right: once only.")),
      (L("Direto no parâmetro future do build", "Directly in build's future parameter"), False, L("Cada build cria outra requisição.", "Each build creates another request.")),
      (L("Dentro do builder do FutureBuilder", "Inside the FutureBuilder's builder"), False, L("O builder roda a cada mudança de estado.", "The builder runs on every state change."))],
     L("Uma vez, no initState.", "Once, in initState."), [L("Quantas vezes o build roda?", "How many times does build run?"), L("initState roda uma vez.", "initState runs once.")]),
   escolha(L("O pacote http lança exceção quando a resposta é 404?", "Does the http package throw when the response is 404?"),
     [(L("Não: chega como Response", "No: it arrives as a Response"), True, L("Isso: confira o statusCode.", "Right: check statusCode.")),
      (L("Sim: lança uma ClientException", "Yes: it throws a ClientException"), False, L("ClientException é falha de conexão, não status.", "ClientException is a connection failure, not a status.")),
      (L("Só no Android", "Only on Android"), False, L("O comportamento é o mesmo nas plataformas.", "The behaviour is the same on all platforms."))],
     L("Status não lança.", "Status doesn't throw."), [L("Houve resposta?", "Was there a response?"), L("Você confere o número.", "You check the number.")])],
  resumo=L("A tela do ônibus gira para sempre, fica branca no erro e chama a API a cada giro do celular.", "The bus screen spins forever, goes white on error and calls the API on every rotation.")))

COD_RETRY = """Future<T> comRetentativas<T>(Future<T> Function() pedido) async {
  final sorte = Random();
  for (var tentativa = 0; ; tentativa++) {
    try {
      return await pedido().timeout(const Duration(seconds: 10));
    } on TimeoutException {
      if (tentativa == 3) rethrow;
    } on SocketException {
      if (tentativa == 3) rethrow;
    }
    final base = 1000 * pow(2, tentativa); // 1 s, 2 s, 4 s
    final espera = base + sorte.nextInt(500);
    await Future.delayed(Duration(milliseconds: espera.toInt()));
  }
}"""

COD_PEDIDO = """Future<void> pagarEncomenda(Encomenda e) async {
  final chave = e.chaveIdempotencia; // UUID criado quando a encomenda nasceu
  await comRetentativas(() => http.post(
    Uri.https('api.kora.app', '/pagamentos'),
    headers: {
      'Content-Type': 'application/json',
      'Idempotency-Key': chave,
    },
    body: jsonEncode({'encomenda': e.id, 'valor_centavos': e.totalCentavos}),
  ));
}"""

M.append(missao("m09b", 9, L("Quando a rede falha de verdade", "When the network really fails"), "koala",
  L("Sexta à noite, véspera de feriado. O app da padaria recebe 300 encomendas de pão de queijo e a rede da vila oscila. A Dona Lurdes recebe duas reclamações: uma cliente foi cobrada duas vezes e outro viu o cardápio carregando por um minuto antes de o app desistir. E o celular velho da vila trava 2 segundos ao abrir o histórico de 5.000 pedidos. A Koala quer que você explique cada escolha, porque esta é a entrega do ato.",
    "Friday night, eve of a holiday. The bakery app receives 300 orders for cheese bread and the village network wobbles. Dona Lurdes gets two complaints: one customer was charged twice and another saw the menu loading for a minute before the app gave up. And the village's old phone freezes for 2 seconds opening the 5,000-order history. Koala wants you to explain each choice, because this is the act's deliverable."),
  L("Rede de verdade falha de jeitos diferentes, e cada um tem remédio. **Timeout** transforma espera infinita em erro tratável. **Retentativa com backoff exponencial** (1 s, 2 s, 4 s...) dá tempo para a rede voltar sem martelar o servidor, e o **jitter** (um atraso aleatório) evita que 300 celulares tentem no mesmo instante. Só se repete o que é **seguro repetir**: um GET é idempotente; um **POST de pagamento** só fica seguro com uma **chave de idempotência** criada uma vez por operação, que o servidor usa para reconhecer a repetição. **Cache** com a hora deixa mostrar \"cardápio de 5 min atrás\" com honestidade. Trabalho pesado de CPU, como decodificar um JSON enorme, vai para outro isolate com **Isolate.run** ou **compute**, para a tela não congelar. E segredo de API **não mora no app**: tudo que está no pacote pode ser extraído; use **HTTPS** e deixe a chave no servidor.",
    "A real network fails in different ways, and each has a remedy. A **timeout** turns endless waiting into a handleable error. **Retry with exponential backoff** (1 s, 2 s, 4 s...) gives the network time to recover without hammering the server, and **jitter** (a random delay) stops 300 phones retrying at the same instant. Only retry what is **safe to repeat**: a GET is idempotent; a **payment POST** is only safe with an **idempotency key** created once per operation, which the server uses to recognise the repeat. A **cache** with a timestamp lets you honestly show \"menu from 5 min ago\". Heavy CPU work, such as decoding a huge JSON, goes to another isolate with **Isolate.run** or **compute**, so the screen doesn't freeze. And an API secret **doesn't live in the app**: anything in the package can be extracted; use **HTTPS** and keep the key on the server."),
  [termo(L("Idempotente", "Idempotent"), L("Operação que, repetida, tem o mesmo efeito de uma vez só.", "An operation that, repeated, has the same effect as doing it once.")),
   termo(L("Backoff exponencial com jitter", "Exponential backoff with jitter"), L("Esperas que dobram a cada tentativa, somadas a um pouco de acaso.", "Waits that double on each attempt, plus a little randomness.")),
   termo(L("Isolate", "Isolate"), L("Linha de execução do Dart com memória própria; trabalho pesado nela não trava a tela.", "A Dart thread of execution with its own memory; heavy work there doesn't freeze the screen."))],
  [numero(L("Pelo código, a primeira tentativa estoura o timeout e as outras também, até desistir. Sem contar o jitter, quantos segundos de espera entre tentativas (só os Future.delayed) a pessoa acumula antes do erro final?", "Per the code, the first attempt times out and so do the rest, until it gives up. Not counting jitter, how many seconds of waiting between attempts (only the Future.delayed calls) does the person accumulate before the final error?"),
     7, L("As tentativas são 0, 1, 2 e 3. Depois das tentativas 0, 1 e 2 há esperas de **1 + 2 + 4 = 7 s**; na tentativa 3 o rethrow sai antes de esperar. Somando os 4 timeouts de 10 s, são 47 s no total: por isso o número de tentativas é pequeno.", "Attempts are 0, 1, 2 and 3. After attempts 0, 1 and 2 there are waits of **1 + 2 + 4 = 7 s**; on attempt 3 the rethrow leaves before waiting. Adding the four 10 s timeouts, it's 47 s in total: that's why the number of attempts is small."),
     [L("Na tentativa 3, o código espera antes de desistir?", "On attempt 3, does the code wait before giving up?"), L("2 elevado a 0, 1 e 2.", "2 to the power of 0, 1 and 2.")], unidade="s", tolerancia=0.1,
     contexto=codigo(COD_RETRY, L("Retentativas", "Retries"), "rede.dart"),
     dica_erro=L("O rethrow da tentativa 3 sai antes do Future.delayed. Some só as esperas depois das tentativas 0, 1 e 2.", "The rethrow on attempt 3 leaves before Future.delayed. Add only the waits after attempts 0, 1 and 2.")),
   escolha(L("Por que somar `sorte.nextInt(500)` à espera?", "Why add `sorte.nextInt(500)` to the wait?"),
     [(L("Para os 300 celulares que falharam juntos não tentarem de novo no mesmo milissegundo", "So the 300 phones that failed together don't retry in the same millisecond"), True, L("Isso: o jitter espalha as tentativas e alivia o servidor que acabou de voltar.", "Right: jitter spreads the retries and eases the server that has just come back.")),
      (L("Para o tempo total parecer mais natural para quem está olhando a tela de carregamento", "So the total time feels more natural to whoever is watching the loading screen"), False, L("Meio segundo não muda a percepção; o motivo é o servidor.", "Half a second doesn't change perception; the reason is the server.")),
      (L("Para driblar o limite de requisições que o servidor aplica por endereço de IP do aparelho", "To dodge the request limit the server applies per device IP address"), False, L("Jitter não engana limite; ele evita a avalanche sincronizada.", "Jitter doesn't trick limits; it avoids the synchronised avalanche."))],
     L("Sem jitter, todos que falharam no mesmo instante voltam no mesmo instante (a \"manada\"), derrubando o servidor de novo. Um pouco de **acaso** espalha a carga.", "Without jitter, everyone who failed at the same instant comes back at the same instant (the \"thundering herd\"), knocking the server over again. A little **randomness** spreads the load."),
     [L("Pense no servidor, não em uma pessoa só.", "Think about the server, not one person."), L("300 aparelhos com a mesma conta de espera.", "300 devices with the same wait calculation.")],
     contexto=codigo(COD_RETRY, L("Retentativas", "Retries"), "rede.dart")),
   escolha(L("A cliente foi cobrada duas vezes: o POST de pagamento chegou ao servidor, a resposta se perdeu no caminho e a retentativa enviou de novo. O que o código novo faz para impedir isso?", "The customer was charged twice: the payment POST reached the server, the answer got lost on the way and the retry sent it again. What does the new code do to prevent that?"),
     [(L("Gera um UUID novo a cada tentativa, para o servidor não confundir pedidos", "Generates a new UUID on every try, so the server never mixes up requests"), False, L("Chave nova a cada tentativa é o oposto: o servidor veria pedidos diferentes.", "A new key per attempt is the opposite: the server would see different requests.")),
      (L("Manda a mesma Idempotency-Key em toda tentativa, e o servidor reconhece", "Sends the same Idempotency-Key on every try, and the server recognises it"), True, L("Isso: a chave nasce com a encomenda e identifica a operação, não a tentativa.", "Right: the key is born with the order and identifies the operation, not the attempt.")),
      (L("Desliga as retentativas para POST e mostra erro sempre que a resposta não chega", "Turns off retries for POST and shows an error whenever the answer doesn't arrive"), False, L("Seguro, mas a cliente nem saberia se pagou ou não.", "Safe, but the customer wouldn't even know whether she paid."))],
     L("A **chave de idempotência** é criada **uma vez por operação** (quando a encomenda nasce) e vai em **todas** as tentativas. O servidor guarda a chave com o resultado: se ela aparecer de novo, devolve a mesma resposta sem cobrar outra vez. Assim, repetir vira seguro.", "The **idempotency key** is created **once per operation** (when the order is born) and goes in **every** attempt. The server stores the key with the result: if it shows up again, it returns the same answer without charging again. So retrying becomes safe."),
     [L("A chave identifica a tentativa ou a encomenda?", "Does the key identify the attempt or the order?"), L("Veja onde a chave é criada no código.", "See where the key is created in the code.")],
     contexto=codigo(COD_PEDIDO, L("Pagando a encomenda", "Paying for the order"), "pagamento.dart")),
   classificar(L("Quais operações podem ser repetidas automaticamente sem cuidado extra?", "Which operations can be retried automatically with no extra care?"),
     [("pode", L("Pode repetir", "Can retry")), ("chave", L("Só com chave de idempotência", "Only with an idempotency key"))],
     [(L("GET dos horários do ônibus", "GET of the bus times"), "pode"),
      (L("POST que cobra a encomenda no cartão", "POST charging the order to the card"), "chave"),
      (L("PUT que define a quantidade do item 42 como 3", "PUT setting item 42's quantity to 3"), "pode"),
      (L("POST que cria um pedido novo", "POST creating a new order"), "chave"),
      (L("DELETE do item 42 da lista", "DELETE of item 42 from the list"), "pode")],
     L("**GET**, **PUT** com valor absoluto e **DELETE** de um id dão o mesmo resultado repetidos: são idempotentes. **POST** que cria ou cobra soma efeito a cada repetição: só com **chave de idempotência**.", "**GET**, **PUT** with an absolute value and **DELETE** of an id give the same result when repeated: they are idempotent. A **POST** that creates or charges adds an effect each time: only with an **idempotency key**."),
     [L("Repetir duas vezes muda o resultado final?", "Does repeating it twice change the final result?"), L("\"Definir como 3\" duas vezes ainda dá 3; \"criar\" duas vezes dá dois.", "\"Set to 3\" twice still gives 3; \"create\" twice gives two.")]),
   escolha(L("O histórico de 5.000 pedidos chega num JSON de 4 MB e o celular velho trava 2 s ao decodificar. Qual mudança resolve sem mudar a API?", "The 5,000-order history arrives in a 4 MB JSON and the old phone freezes for 2 s while decoding. Which change fixes it without changing the API?"),
     [(L("Trocar http.get por um await mais longo, para o decode esperar a tela terminar de desenhar", "Swap http.get for a longer await, so decoding waits for the screen to finish drawing"), False, L("await não muda de thread: o decode continua travando a mesma thread da tela.", "await doesn't change threads: decoding still blocks the screen's thread.")),
      (L("Decodificar dentro de Isolate.run, devolvendo a lista pronta para a tela", "Decode inside Isolate.run, returning the ready list to the screen"), True, L("Isso: o trabalho pesado roda em outro isolate, e a tela segue a 60 quadros.", "Right: the heavy work runs on another isolate, and the screen keeps going at 60 frames.")),
      (L("Envolver o jsonDecode num Future.microtask para ele rodar mais tarde", "Wrap jsonDecode in a Future.microtask so it runs later"), False, L("Microtask roda na mesma thread: só adia o travamento.", "A microtask runs on the same thread: it only postpones the freeze."))],
     L("**async/await não cria paralelismo**: o Dart roda seu código num isolate, e um jsonDecode de 4 MB ocupa essa thread. **Isolate.run** (ou **compute**) leva o trabalho para outro isolate com memória própria; a tela continua respondendo. Melhor ainda, a longo prazo: paginar a API.", "**async/await doesn't create parallelism**: Dart runs your code on one isolate, and a 4 MB jsonDecode occupies that thread. **Isolate.run** (or **compute**) moves the work to another isolate with its own memory; the screen keeps responding. Even better, in the long run: paginate the API."),
     [L("await muda o código de thread?", "Does await move code to another thread?"), L("Qual opção leva o trabalho para fora da thread da tela?", "Which option moves the work off the screen's thread?")]),
   multipla(L("O Pipo quer acelerar o app. Quais ideias são seguras?", "Pipo wants to speed up the app. Which ideas are safe?"),
     [(L("Guardar o cardápio em cache com a hora e mostrar \"atualizado há 5 min\" quando a rede falhar", "Cache the menu with a timestamp and show \"updated 5 min ago\" when the network fails"), True),
      (L("Pôr a chave secreta da API de pagamento numa constante do app, para pular o servidor próprio", "Put the payment API's secret key in an app constant, to skip their own server"), False),
      (L("Aceitar certificado HTTPS inválido em produção, para a rede da vila não dar erro", "Accept invalid HTTPS certificates in production, so the village network doesn't error"), False),
      (L("Limitar retentativas a 3 e mostrar Tentar de novo depois", "Limit retries to 3 and show Try again afterwards"), True),
      (L("Mostrar o cardápio do cache como se fosse de agora, sem avisar a hora", "Show the cached menu as if it were current, without stating the time"), False)],
     L("Cache **honesto** (com a hora) e retentativas **limitadas** são seguros. Chave secreta no app pode ser extraída do pacote por qualquer um; aceitar certificado inválido abre a porta para interceptação; e dado velho apresentado como novo engana a pessoa (o preço pode ter mudado).", "An **honest** cache (with a timestamp) and **limited** retries are safe. A secret key in the app can be extracted from the package by anyone; accepting invalid certificates opens the door to interception; and old data presented as new misleads people (the price may have changed)."),
     [L("O que alguém com o arquivo do app consegue ler?", "What can someone with the app file read?"), L("Rapidez não pode custar segurança nem honestidade.", "Speed can't cost security or honesty.")])],
  escolha(L("Desafio: o posto de saúde envia a confirmação de vacina com um POST, sem chave, e o app tenta de novo até 5 vezes quando dá timeout. Qual explicação e qual correção você levaria à Koala?", "Challenge: the health post sends vaccine confirmations with a POST, no key, and the app retries up to 5 times on timeout. Which explanation and fix would you bring to Koala?"),
     [(L("Timeout não é falha: pode ter gravado. Criar uma chave por confirmação e reenviá-la", "A timeout isn't failure: it may have saved. Create one key per confirmation and resend it"), True, L("Isso: a dúvida do timeout é exatamente o caso que a chave resolve.", "Right: the timeout's uncertainty is exactly the case the key solves.")),
      (L("O problema são as 5 tentativas: baixar para 2 resolve, porque duplicar duas vezes é raro", "The problem is the 5 attempts: dropping to 2 fixes it, because duplicating twice is rare"), False, L("Com 2 tentativas ainda pode duplicar; o defeito é repetir sem chave.", "With 2 attempts it can still duplicate; the defect is retrying without a key.")),
      (L("Trocar o POST por GET com os dados na URL, porque GET é idempotente por definição", "Swap the POST for a GET with the data in the URL, because GET is idempotent by definition"), False, L("GET que grava viola o protocolo e expõe dado de saúde em logs e URLs.", "A GET that writes breaks the protocol and exposes health data in logs and URLs."))],
     L("O ponto do desafio: **timeout é incerteza**, não fracasso. O servidor pode ter gravado e só a resposta se perdeu. Repetir sem chave duplica vacinas no histórico. A correção é a mesma do pagamento: **uma chave por operação**, mantida em todas as tentativas, e o servidor que **reconhece a repetição**.", "The point of the challenge: **a timeout is uncertainty**, not failure. The server may have saved it and only the answer was lost. Retrying without a key duplicates vaccines in the history. The fix is the same as for the payment: **one key per operation**, kept across attempts, and a server that **recognises the repeat**."),
     [L("Quando dá timeout, o servidor gravou ou não?", "On a timeout, did the server save it or not?"), L("O que fez o pagamento duplicado parar de acontecer?", "What stopped the duplicate payment from happening?")]),
  L("Rede falha: **timeout**, **backoff com jitter**, repetir só o que é **idempotente** (ou tem **chave**), **cache honesto**, trabalho pesado em **outro isolate** e **nenhum segredo** dentro do app.", "Networks fail: **timeout**, **backoff with jitter**, retry only what is **idempotent** (or has a **key**), **honest cache**, heavy work on **another isolate** and **no secrets** inside the app."),
  [escolha(L("O que torna seguro repetir um POST de pagamento?", "What makes retrying a payment POST safe?"),
     [(L("A mesma chave de idempotência sempre", "The same idempotency key every time"), True, L("Isso.", "Right.")),
      (L("Um timeout mais curto na requisição", "A shorter timeout on the request"), False, L("Timeout curto não evita duplicar.", "A short timeout doesn't prevent duplicates.")),
      (L("Esperar mais tempo entre as tentativas", "Waiting longer between attempts"), False, L("Ajuda o servidor, não a duplicação.", "It helps the server, not the duplication."))],
     L("A chave.", "The key."), [L("O servidor precisa reconhecer a repetição.", "The server must recognise the repeat."), L("Mesma chave.", "Same key.")]),
   escolha(L("async/await faz o jsonDecode rodar em outra thread?", "Does async/await make jsonDecode run on another thread?"),
     [(L("Sim, todo await roda em paralelo", "Yes, every await runs in parallel"), False, L("await só espera; não muda de thread.", "await only waits; it doesn't change threads.")),
      (L("Só no modo release", "Only in release mode"), False, L("O modelo de isolates é o mesmo em todos os modos.", "The isolate model is the same in every mode.")),
      (L("Não; para isso use Isolate.run", "No; use Isolate.run for that"), True, L("Isso.", "Right."))],
     L("Paralelismo de CPU = outro isolate.", "CPU parallelism = another isolate."), [L("O que await faz de fato?", "What does await actually do?"), L("Isolate.run.", "Isolate.run.")])],
  resumo=L("Véspera de feriado: cobrança dupla, cardápio carregando por um minuto e histórico que congela o celular.", "Holiday eve: a double charge, a menu loading for a minute and a history that freezes the phone."), desafio=True))
