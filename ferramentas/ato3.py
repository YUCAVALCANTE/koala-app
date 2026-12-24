"""Ato 3 · Investigar: mundos 7 (Forms), 8 (Storage) e 9 (Network).
O app da vila ganha cadastro com validação de verdade, dados que sobrevivem sem internet e uma rede que falha
sem cobrar ninguém duas vezes. m09c traz identidade e segurança; m09d é a integradora do ato."""
from conteudo import *

M = []

def _prel(ini, sol, ini_m, sol_m=None, fim=None):
    """Separa o código fixo (dublês, classes de apoio) do que a pessoa escreve: devolve (preludio, inicial, solucao)."""
    i = ini.index(ini_m); j = sol.index(sol_m or ini_m)
    alvo_i, alvo_s, prel = ini[i:], sol[j:], ini[:i]
    if fim:
        k = alvo_i.index(fim); prel += alvo_i[k:]; alvo_i = alvo_i[:k]; alvo_s = alvo_s[:alvo_s.index(fim)]
    return prel.strip() + "\n", alvo_i.rstrip() + "\n", alvo_s.rstrip() + "\n"

PRELUDIOS = {}
def _registrar(nome, prel, ini):
    PRELUDIOS[ini] = prel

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
      autovalidateMode: AutovalidateMode.always,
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
  if (d.isEmpty) return 'Informe seu celular com DDD';
  if (d.length != 11) return 'Digite DDD + 9 dígitos';
  return 'ok';
}"""

CELULAR_INI = r"""// O validator do campo de celular da farmácia.
// Contrato do Flutter: devolve null quando está certo, ou a mensagem de erro.
String? validarCelular(String? v) {
  final d = (v ?? '').replaceAll(RegExp(r'\D'), '');
  if (d.length != 11) return 'Campo inválido';
  return null;
}
"""
CELULAR_SOL = r"""String? validarCelular(String? v) {
  final d = (v ?? '').replaceAll(RegExp(r'\D'), '');
  if (d.isEmpty) return 'Informe seu celular com DDD';
  if (d.length != 11) return 'Digite DDD + 9 dígitos; você digitou ${d.length}';
  if (d[2] != '9') return 'Celular começa com 9 depois do DDD';
  return null;
}
"""

CPF_INI = r"""// Confere os dois dígitos verificadores do CPF.
// Para o 1º dígito: multiplique os 9 primeiros números por 10, 9, 8 ... 2 e some.
// resto = soma * 10 % 11; se o resto for 10, o dígito é 0.
// Para o 2º: os 10 primeiros (já com o 1º dígito) por 11, 10 ... 2, mesma conta.
// Aceita só dígitos e a máscara padrão (pontos e hífen); qualquer outro caractere recusa.
bool cpfValido(String cpf) {
  final d = cpf.replaceAll(RegExp(r'\D'), '');
  return d.length == 11;
}
"""
CPF_SOL = r"""bool cpfValido(String cpf) {
  if (RegExp(r'[^0-9.\-]').hasMatch(cpf)) return false; // letra, espaço ou barra: não é um CPF digitado
  final d = cpf.replaceAll(RegExp(r'\D'), '').split('').map(int.parse).toList();
  if (d.length != 11) return false;
  if (d.toSet().length == 1) return false; // 111.111.111-11 passa na conta, mas não existe
  int digito(int n) {
    var soma = 0;
    for (var i = 0; i < n; i++) {
      soma += d[i] * (n + 1 - i);
    }
    final resto = soma * 10 % 11;
    return resto == 10 ? 0 : resto;
  }
  return digito(9) == d[9] && digito(10) == d[10];
}
"""


FORMFULL_INI = """class CadastroFarmacia extends StatefulWidget {
  const CadastroFarmacia({super.key});
  @override
  State<CadastroFarmacia> createState() => _CadastroFarmaciaState();
}

class _CadastroFarmaciaState extends State<CadastroFarmacia> {
  final _form = GlobalKey<FormState>();
  String _nome = '';
  int _envios = 0;   // cada envio vira um cadastro no servidor da farmácia

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Cadastro da farmácia')),
      body: Form(
        key: _form,
        autovalidateMode: AutovalidateMode.always,
        child: Column(children: [
          TextFormField(
            decoration: const InputDecoration(labelText: 'Nome completo'),
            onChanged: (v) => _nome = v,
          ),
          TextFormField(
            decoration: const InputDecoration(labelText: 'Celular com DDD'),
          ),
          FilledButton(
            onPressed: () => setState(() => _envios++),
            child: const Text('Cadastrar'),
          ),
          if (_envios > 0) Text('Cadastro enviado: $_nome'),
          Text('Envios: $_envios'),
        ]),
      ),
    );
  }
}
"""
FORMFULL_SOL = """class CadastroFarmacia extends StatefulWidget {
  const CadastroFarmacia({super.key});
  @override
  State<CadastroFarmacia> createState() => _CadastroFarmaciaState();
}

class _CadastroFarmaciaState extends State<CadastroFarmacia> {
  final _form = GlobalKey<FormState>();
  String _nome = '';
  int _envios = 0;

  String? _validarNome(String? v) =>
      (v == null || v.trim().isEmpty) ? 'Escreva seu nome como está no documento' : null;

  String? _validarCelular(String? v) {
    final d = (v ?? '').replaceAll(RegExp(r'\\D'), '');
    if (d.isEmpty) return 'Informe seu celular com DDD';
    if (d.length != 11) return 'Digite DDD + 9 dígitos; você digitou ${d.length}';
    return null;
  }

  void _cadastrar() {
    // a barreira: só envia se TODOS os campos passarem, inclusive os nunca tocados
    if (!_form.currentState!.validate()) return;
    _form.currentState!.save();
    setState(() => _envios++);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Cadastro da farmácia')),
      body: Form(
        key: _form,
        autovalidateMode: AutovalidateMode.onUnfocus,
        child: SingleChildScrollView(
          child: Column(children: [
            TextFormField(
              decoration: const InputDecoration(labelText: 'Nome completo'),
              validator: _validarNome,
              onSaved: (v) => _nome = (v ?? '').trim(),
            ),
            TextFormField(
              decoration: const InputDecoration(labelText: 'Celular com DDD'),
              validator: _validarCelular,
            ),
            FilledButton(onPressed: _cadastrar, child: const Text('Cadastrar')),
            if (_envios > 0) Text('Cadastro enviado: $_nome'),
            Text('Envios: $_envios'),
          ]),
        ),
      ),
    );
  }
}
"""

M.append(missao("m07a", 7, L("O cadastro da farmácia", "The pharmacy sign-up"), "lurdes",
  L("A Dona Lurdes tentou se cadastrar no app da farmácia para retirar o remédio da pressão. Abriu a tela e o campo de celular já estava vermelho, gritando \"Campo inválido\". Digitou o número com parênteses, como está no cartão dela, e o app recusou. \"Inválido o quê? Eu sei o meu número!\" E o farmacêutico conta que, na semana passada, o app aceitou um CPF com um número trocado e a receita foi para o cadastro errado. O Pipo fez esse formulário em uma tarde. Vamos consertar.",
    "Dona Lurdes tried to sign up on the pharmacy app to collect her blood pressure medicine. She opened the screen and the mobile field was already red, shouting \"Invalid field\". She typed the number with brackets, as it appears on her card, and the app refused it. \"Invalid what? I know my own number!\" And the pharmacist says that last week the app accepted a CPF with one digit swapped and the prescription went to the wrong record. Pipo built this form in one afternoon. Let's fix it."),
  L("No Flutter, um **Form** agrupa campos e guarda o estado deles; você o identifica com uma **GlobalKey<FormState>**. Cada **TextFormField** tem um **validator**: uma função que recebe o texto e devolve **null quando está válido** ou uma **String com a mensagem** quando não está. Chamar `_form.currentState!.validate()` roda todos os validators, mostra as mensagens e devolve se tudo passou. O **autovalidateMode** decide se os campos também validam sozinhos: `disabled` (só quando você chama validate), `always` (desde a abertura, inclusive vazio), `onUserInteraction` (a cada mudança, depois que a pessoa mexe no campo) ou `onUnfocus` (desde o Flutter 3.24: confere quando a pessoa sai do campo, sem brigar a cada letra). Uma boa regra **aceita os jeitos reais de escrever** (máscara, espaços) e confere o que importa: o CPF tem **dígitos verificadores** que pegam número trocado. E uma boa mensagem diz **o que fazer**, não só que está errado.",
    "In Flutter, a **Form** groups fields and holds their state; you identify it with a **GlobalKey<FormState>**. Each **TextFormField** has a **validator**: a function that receives the text and returns **null when it is valid** or a **String with the message** when it is not. Calling `_form.currentState!.validate()` runs every validator, shows the messages and returns whether all passed. **autovalidateMode** decides whether fields also validate on their own: `disabled` (only when you call validate), `always` (from the moment the screen opens, even empty), `onUserInteraction` (on every change, once the person has touched the field) or `onUnfocus` (since Flutter 3.24: checks when the person leaves the field, without nagging on every keystroke). A good rule **accepts the real ways people type** (masks, spaces) and checks what matters: the CPF has **check digits** that catch a swapped number. And a good message says **what to do**, not just that something is wrong."),
  [termo(L("Validator", "Validator"), L("Função `String? Function(String?)`: null é válido, texto é a mensagem de erro.", "A `String? Function(String?)` function: null means valid, text is the error message.")),
   termo(L("Dígito verificador", "Check digit"), L("Número calculado a partir dos outros; se alguém troca um dígito, a conta não fecha.", "A digit calculated from the others; if someone swaps a digit, the sum no longer matches.")),
   termo(L("autovalidateMode", "autovalidateMode"), L("Quando os campos validam sozinhos: nunca, sempre, a cada mudança depois da interação ou ao sair do campo (onUnfocus).", "When fields validate on their own: never, always, on every change after interaction or on leaving the field (onUnfocus)."))],
  [escolha(L("No código, o que o validator do nome devolve quando a Dona Lurdes digita \"Lurdes Prado\"?", "In the code, what does the name validator return when Dona Lurdes types \"Lurdes Prado\"?"),
     [(L("null, que o Form entende como campo sem erro", "null, which the Form reads as a field with no error"), True, L("Isso: no validator, null quer dizer que não há erro.", "Right: in a validator, null means there is no error.")),
      (L("true, que o Form entende como campo válido", "true, which the Form reads as a valid field"), False, L("O tipo de retorno é String?, não bool: true nem compilaria.", "The return type is String?, not bool: true would not even compile.")),
      (L("'Lurdes Prado', o próprio texto que passou na regra", "'Lurdes Prado', the very text that passed the field's rule"), False, L("Qualquer String devolvida vira mensagem de erro embaixo do campo.", "Any String returned becomes an error message under the field."))],
     L("O contrato do validator é **String?**: **null** = válido; qualquer texto = mensagem de erro mostrada embaixo do campo.", "The validator contract is **String?**: **null** = valid; any text = an error message shown under the field."),
     [L("Olhe o que vem depois dos dois-pontos no operador ternário.", "Look at what comes after the colon in the ternary operator."), L("Quando o nome não está vazio, a expressão cai no último ramo.", "When the name is not empty, the expression falls into the last branch.")],
     contexto=codigo(COD_FORM, L("O formulário do Pipo", "Pipo's form"), "cadastro_farmacia.dart")),
   linha(L("O Pipo tentou de novo, e agora este validador recusa TODO número, até os certos. Qual linha causa isso?", "Pipo tried again, and now this validator rejects EVERY number, even correct ones. Which line causes it?"),
     COD_VALIDADOR_BUG, 5,
     L("Devolver **'ok'** é devolver uma String, e o Form mostra toda String como erro: o campo nunca passa. O certo é **return null;**.", "Returning **'ok'** returns a String, and the Form shows every String as an error: the field never passes. The right line is **return null;**."),
     [L("O que o Form faz com qualquer texto que o validator devolve?", "What does the Form do with any text the validator returns?"), L("Procure a linha que roda quando o número está certo.", "Find the line that runs when the number is right.")],
     porques={2: L("Tirar o que não é dígito está certo: aceita a máscara (61) 98888-7777.", "Stripping non-digits is right: it accepts the (61) 98888-7777 mask."),
              4: L("11 dígitos (DDD + 9) é a regra certa para celular no Brasil.", "11 digits (area code + 9) is the right rule for Brazilian mobiles.")}),
   dart(L("Escreva o validator do celular. Ele aceita qualquer máscara, e cada erro diz o que fazer: vazio → `Informe seu celular com DDD`; quantidade errada → `Digite DDD + 9 dígitos; você digitou N`; terceiro dígito diferente de 9 → `Celular começa com 9 depois do DDD`; certo → `null`. (O app é brasileiro: as mensagens ficam em português.)",
          "Write the mobile validator. It accepts any mask, and each error says what to do: empty → `Informe seu celular com DDD`; wrong count → `Digite DDD + 9 dígitos; você digitou N`; third digit not 9 → `Celular começa com 9 depois do DDD`; correct → `null`. (The app is Brazilian: messages stay in Portuguese.)"),
     CELULAR_INI,
     [teste(L("com a máscara do cartão", "with the card's mask"), "validarCelular('(61) 98888-7777')", "null"),
      teste(L("com espaços", "with spaces"), "validarCelular('61 98888 7777')", "null"),
      teste(L("campo vazio", "empty field"), "validarCelular('')", "Informe seu celular com DDD"),
      teste(L("campo nulo", "null field"), "validarCelular(null)", "Informe seu celular com DDD"),
      teste(L("número curto", "short number"), "validarCelular('6198')", "Digite DDD + 9 dígitos; você digitou 4"),
      teste(L("com +55 na frente", "with +55 in front"), "validarCelular('+55 61 98888-7777')", "Digite DDD + 9 dígitos; você digitou 13"),
      teste(L("fixo disfarçado", "a landline in disguise"), "validarCelular('(61) 38888-7777')", "Celular começa com 9 depois do DDD")],
     CELULAR_SOL,
     L("A ordem importa: primeiro **vazio** (a pessoa ainda não digitou), depois **quantidade**, depois a **regra do 9**. Tirar os não dígitos com `replaceAll(RegExp(r'\\D'), '')` aceita parênteses, hífen e espaços, e dizer quantos dígitos chegaram ajuda quem colou o número com +55. O teste do +55 mostra um limite real: se o app atende estrangeiros, o campo precisa de outro desenho (seletor de país), não de uma regra mais frouxa.",
       "Order matters: first **empty** (the person hasn't typed yet), then **count**, then the **9 rule**. Stripping non-digits with `replaceAll(RegExp(r'\\D'), '')` accepts brackets, hyphens and spaces, and saying how many digits arrived helps whoever pasted the number with +55. The +55 test shows a real limit: if the app serves foreigners, the field needs another design (a country picker), not a looser rule."),
     [L("Faça um if por mensagem, na ordem: vazio, quantidade, nono dígito.", "Write one if per message, in order: empty, count, ninth digit."), L("Depois de limpar a máscara, o dígito que precisa ser 9 é o primeiro depois do DDD; e a mensagem de quantidade precisa dizer quantos dígitos chegaram.", "Once the mask is gone, the digit that must be 9 is the first one after the area code; and the count message must say how many digits arrived.")]),
   dart(L("O app aceitou um CPF com um número trocado. Escreva `cpfValido` conferindo os dois dígitos verificadores (a conta está no comentário). Aceite só dígitos com a máscara padrão (pontos e hífen): qualquer outro caractere recusa. Pense nos casos que enganam: máscara, resto 10 e CPF com todos os números iguais.",
          "The app accepted a CPF with one digit swapped. Write `cpfValido` checking both check digits (the calculation is in the comment). Accept only digits with the standard mask (dots and hyphen): any other character is a rejection. Think about the tricky cases: masks, remainder 10 and a CPF with all digits the same."),
     CPF_INI,
     [teste(L("válido com máscara", "valid with a mask"), "cpfValido('529.982.247-25')", "true"),
      teste(L("válido só com números", "valid, digits only"), "cpfValido('52998224725')", "true"),
      teste(L("último dígito trocado", "last digit swapped"), "cpfValido('529.982.247-24')", "false"),
      teste(L("dois números do meio trocados de lugar", "two middle digits swapped round"), "cpfValido('529.892.247-25')", "false"),
      teste(L("resto 10 vira 0", "remainder 10 becomes 0"), "cpfValido('100.000.001-08')", "true"),
      teste(L("todos iguais", "all the same"), "cpfValido('111.111.111-11')", "false"),
      teste(L("faltando um número", "one digit missing"), "cpfValido('529.982.247-2')", "false"),
      teste(L("letras no meio somem e sobram 11 dígitos", "letters in the middle vanish and 11 digits remain"), "cpfValido('529a982b247c25')", "false"),
      teste(L("barra no lugar do hífen", "a slash instead of the hyphen"), "cpfValido('529.982.247/25')", "false")],
     CPF_SOL,
     L("Os dígitos verificadores existem para pegar **erro de digitação**: um número trocado ou dois vizinhos invertidos mudam a soma ponderada. Antes da conta, recuse o que não é a máscara padrão: limpar letras e símbolos e aproveitar o que sobra transformaria '529a982b247c25' num CPF válido (é a mesma regra do cadastro do projeto final). Dois detalhes derrubam implementações apressadas: o **resto 10 vale 0**, e **111.111.111-11** fecha a conta mas não é um CPF emitido, por isso a recusa explícita. Lembre o limite: o dígito diz que o número é **bem formado**, não que **existe** nem que é **da pessoa**; isso só o servidor confere.",
       "Check digits exist to catch **typing mistakes**: one wrong digit or two neighbours swapped changes the weighted sum. Before the calculation, reject anything that isn't the standard mask: stripping letters and symbols and using what's left would turn '529a982b247c25' into a valid CPF (it's the same rule as the final project's sign-up). Two details trip up hurried implementations: **remainder 10 counts as 0**, and **111.111.111-11** satisfies the sum but is not an issued CPF, hence the explicit rejection. Remember the limit: the digit says the number is **well formed**, not that it **exists** or **belongs to the person**; only the server checks that."),
     [L("A conta é a mesma para os dois dígitos: só mudam quantos números entram (9, depois 10) e o peso inicial. Uma função interna chamada duas vezes evita repetir.", "The calculation is the same for both digits: only how many numbers go in (9, then 10) and the starting weight change. An inner function called twice avoids repeating it."), L("Quatro casos derrubam: caractere fora da máscara (recuse antes de limpar), a máscara em si (limpe depois), o resto 10 e todos os números iguais (a conta fecha, mas o CPF não existe).", "Four cases trip it up: a character outside the mask (reject before cleaning), the mask itself (clean afterwards), remainder 10 and all digits the same (the sum works, but the CPF does not exist).")]),
   lab(L("Conserte o campo de celular na tela: nada de erro ao abrir, aceitar \"(61) 98888-7777\", recusar \"6198\" e abrir o teclado de telefone.", "Fix the mobile field on screen: no error on opening, accept \"(61) 98888-7777\", reject \"6198\" and open the phone keypad."),
     "formulario", ["quando", "regra", "teclado"], {"quando": "always", "regra": "naoVazio", "teclado": "text"},
     ["sem_erro_inicio", "aceita_valido", "recusa_invalido", "teclado_certo"], {"quando": "onUserInteraction", "regra": "onzeDigitos", "teclado": "phone"},
     L("**onUserInteraction** espera a pessoa mexer antes de reclamar; a regra de **11 dígitos depois de tirar a máscara** aceita parênteses e hífen sem aceitar número curto; e **TextInputType.phone** abre o teclado certo. A regra \"só números\" recusaria a máscara que a Dona Lurdes usa. Fora desta oficina há outra boa opção: **onUnfocus**, que confere quando a pessoa sai do campo.", "**onUserInteraction** waits for the person to touch the field before complaining; the **11 digits after removing the mask** rule accepts brackets and hyphens without accepting a short number; and **TextInputType.phone** opens the right keypad. The \"numbers only\" rule would reject the mask Dona Lurdes uses. Outside this workshop there is another good option: **onUnfocus**, which checks when the person leaves the field."),
     [L("Olhe as três prévias: ao abrir, número com máscara e número curto.", "Look at the three previews: on opening, masked number and short number."), L("Validar quando a pessoa interage, contar dígitos sem a máscara e teclado de telefone.", "Validate on interaction, count digits without the mask and use the phone keyboard.")]),
   tela(L("Agora o formulário inteiro. Hoje ele nasce vermelho (always), não tem validator nenhum e o botão envia até vazio: o servidor recebeu cadastros em branco. Ligue os validators de nome e celular, troque o modo para conferir quando a pessoa sai do campo (onUnfocus) e faça Cadastrar passar por validate() e save(). O jogo vai tocar em Cadastrar com tudo vazio, digitar \"Lurdes Prado\" e \"(61) 98888-7777\" e tocar de novo: só o segundo toque pode virar cadastro.",
          "Now the whole form. Today it's born red (always), has no validators at all and the button sends even when empty: the server got blank sign-ups. Hook up the name and mobile validators, switch the mode to check when the person leaves the field (onUnfocus) and make Cadastrar go through validate() and save(). The game will tap Cadastrar with everything empty, type \"Lurdes Prado\" and \"(61) 98888-7777\" and tap again: only the second tap may become a sign-up."),
     FORMFULL_INI, "CadastroFarmacia",
     [{"tipo": "textos", "textos": ["Cadastro enviado: Lurdes Prado", "Envios: 1"]},
      {"tipo": "existe", "filtro": {"w": "TextField"}, "min": 2, "rotulo": L("Os dois campos continuam na tela.", "Both fields are still on screen.")},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2}],
     FORMFULL_SOL,
     L("**validate()** roda os validators de todos os campos, inclusive dos que ninguém tocou, mostra as mensagens e devolve false: por isso o primeiro toque, com tudo vazio, não vira cadastro, e \"Envios: 1\" prova que só o segundo passou. **save()** chama o `onSaved` de cada campo: o valor sai do formulário de uma vez, já limpo, em vez de ser copiado a cada letra. **onUnfocus** confere quando a pessoa sai do campo, sem a tela nascer vermelha como no `always`. E o **SingleChildScrollView** mantém tudo alcançável com letra grande e com as mensagens de erro, que também ocupam espaço.",
       "**validate()** runs every field's validator, including those nobody touched, shows the messages and returns false: that's why the first tap, with everything empty, doesn't become a sign-up, and \"Envios: 1\" proves only the second one went through. **save()** calls each field's `onSaved`: the value leaves the form in one go, already cleaned, instead of being copied on every keystroke. **onUnfocus** checks when the person leaves the field, without the screen being born red as with `always`. And **SingleChildScrollView** keeps everything reachable with large text and with the error messages, which take up space too."),
     [L("Quem decide se o envio acontece é o resultado de um método do FormState, não o botão.", "What decides whether sending happens is the result of a FormState method, not the button."), L("Cada campo precisa de uma regra que devolva a mensagem ou nada; o nome que aparece na confirmação deve sair do formulário só quando ele passar.", "Each field needs a rule that returns the message or nothing; the name in the confirmation should leave the form only once it passes.")],
     toques=["Cadastrar", "campo:Nome completo=Lurdes Prado", "campo:Celular com DDD=(61) 98888-7777", "Cadastrar"],
     exige=[regra_codigo(r"validate\(\)", "Cadastrar passa por validate().", "Cadastrar goes through validate()."),
            regra_codigo(r"validator:", "Os campos têm validator.", "The fields have a validator."),
            regra_codigo(r"AutovalidateMode\.onUnfocus", "O Form confere ao sair do campo (onUnfocus).", "The Form checks on leaving the field (onUnfocus).")],
     proibe=[regra_codigo(r"AutovalidateMode\.always", "Sem AutovalidateMode.always (a tela nasceria vermelha).", "No AutovalidateMode.always (the screen would be born red).")]),
   classificar(L("Para cada mensagem de erro, ela ajuda a Dona Lurdes a corrigir ou só reclama?", "For each error message, does it help Dona Lurdes fix it or just complain?"),
     [("ajuda", L("Diz o que fazer", "Says what to do")), ("reclama", L("Só diz que errou", "Only says it is wrong"))],
     [(L("\"Digite DDD + 9 dígitos; você digitou 8\"", "\"Type area code + 9 digits; you typed 8\""), "ajuda"),
      (L("\"Campo inválido\"", "\"Invalid field\""), "reclama"),
      (L("\"A data de nascimento precisa ser antes de hoje\"", "\"Date of birth must be before today\""), "ajuda"),
      (L("\"Erro de validação no campo cpf\"", "\"Validation error in field cpf\""), "reclama"),
      (L("\"Confira o CPF: algum número parece trocado\"", "\"Check the CPF: a digit looks swapped\""), "ajuda"),
      (L("\"Formato não aceito (regex)\"", "\"Format not accepted (regex)\""), "reclama")],
     L("Mensagem boa nomeia o campo em linguagem de gente, diz a regra e, quando dá, mostra o que chegou ou o que falta. \"Inválido\" e nome de variável obrigam a pessoa a adivinhar.", "A good message names the field in plain words, states the rule and, when possible, shows what arrived or what is missing. \"Invalid\" and variable names force the person to guess."),
     [L("Depois de ler, a pessoa sabe o que digitar?", "After reading it, does the person know what to type?"), L("Nome de variável e \"inválido\" não explicam nada.", "Variable names and \"invalid\" explain nothing.")])],
  escolha(L("Caso novo: o posto de saúde tem um formulário de agendamento com 6 campos obrigatórios e AutovalidateMode.always no Form. O que a pessoa vê ao abrir a tela?", "New case: the health post has a booking form with 6 required fields and AutovalidateMode.always on the Form. What does the person see when the screen opens?"),
     [(L("Nada vermelho, porque always só começa depois do primeiro envio", "Nothing red, because always only starts after the first submit"), False, L("Esse é o comportamento de quem chama validate() no envio, não de always.", "That is the behaviour of calling validate() on submit, not of always.")),
      (L("Seis mensagens de erro antes de digitar uma letra", "Six error messages before typing a single letter"), True, L("Isso: always roda os validators a cada build, inclusive com tudo vazio.", "Right: always runs the validators on every build, even with everything empty.")),
      (L("Só o primeiro campo vermelho, porque o foco começa nele", "Only the first field red, because focus starts there"), False, L("O modo vale para todos os campos, com ou sem foco.", "The mode applies to every field, focused or not."))],
     L("**always** valida desde a abertura: com 6 campos obrigatórios vazios, a tela já nasce com 6 erros. Para quem está começando a preencher, isso é bronca antes da hora; **onUserInteraction** ou **onUnfocus** (confere quando a pessoa sai do campo) no Form, mais **validate()** no envio, é o par certo.", "**always** validates from the moment the screen opens: with 6 empty required fields, the screen is born with 6 errors. For someone just starting to fill it in, that is a telling-off too early; **onUserInteraction** or **onUnfocus** (checks when the person leaves the field) on the Form, plus **validate()** on submit, is the right pair."),
     [L("\"Sempre\" inclui o momento em que a tela abre?", "Does \"always\" include the moment the screen opens?"), L("Campo obrigatório vazio falha na regra.", "An empty required field fails the rule.")]),
  L("O validator devolve **null quando está certo** e uma mensagem que **diz o que fazer** quando não está; a regra aceita os jeitos reais de escrever e confere o que importa (dígitos verificadores); o envio passa sempre por **validate()**.", "The validator returns **null when it is right** and a message that **says what to do** when it is not; the rule accepts the real ways people type and checks what matters (check digits); sending always goes through **validate()**."),
  [escolha(L("Uma cliente digita o CPF 529.982.247-25 de outra pessoa, que ela leu numa receita. O cpfValido que você escreveu aceita. O que isso mostra?", "A customer types someone else's CPF, 529.982.247-25, which she read on a prescription. The cpfValido you wrote accepts it. What does this show?"),
     [(L("Que falta conferir os dígitos verificadores com mais rigor no próprio aparelho, antes de enviar", "That the check digits need checking more strictly on the device itself, before sending"), False, L("Os dígitos estão certos: o número é bem formado.", "The digits are right: the number is well formed.")),
      (L("Que o dígito verificador só pega erro de digitação; dono do CPF quem confere é o servidor", "That the check digit only catches typing mistakes; who owns the CPF is checked by the server"), True, L("Isso: formato no aparelho, identidade no servidor (e com prova, como login ou documento).", "Right: format on the device, identity on the server (and with proof, such as a login or a document).")),
      (L("Que o validator devia ter recusado, porque CPF de terceiros tem outro formato", "That the validator should have refused, because third-party CPFs have another format"), False, L("Todo CPF tem o mesmo formato; não dá para saber de quem é pelo número.", "Every CPF has the same format; you can't tell whose it is from the number."))],
     L("Validação no aparelho confere **forma**; **verdade** (o CPF existe, é dessa pessoa, não está em outro cadastro) é trabalho do **servidor**, que tem os dados e não pode ser enganado por um app alterado.", "Validation on the device checks **form**; **truth** (the CPF exists, belongs to this person, isn't on another record) is the **server's** job, which has the data and can't be fooled by a modified app."),
     [L("O número de outra pessoa tem dígitos certos?", "Does another person's number have correct digits?"), L("Quem sabe de quem é cada CPF?", "Who knows whose each CPF is?")]),
   linha(L("O posto copiou o formulário da farmácia, e a tela de agendamento já abre com todos os campos vermelhos, antes de a pessoa digitar qualquer coisa. Qual linha muda?", "The health post copied the pharmacy form, and the booking screen opens with every field red before the person types anything. Which line changes?"),
     COD_FORM, 16,
     L("**AutovalidateMode.always** valida desde a abertura, então todo campo obrigatório vazio já nasce com erro. Troque por **onUserInteraction** ou **onUnfocus** e mantenha o **validate()** no envio.", "**AutovalidateMode.always** validates from the moment the screen opens, so every empty required field is born with an error. Switch to **onUserInteraction** or **onUnfocus** and keep **validate()** on submit."),
     [L("O validator está certo; a pergunta é QUANDO ele roda.", "The validator is right; the question is WHEN it runs."), L("Procure a configuração do Form, não a dos campos.", "Look for the Form's setting, not the fields'.")],
     porques={20: L("O validator está certo: só reclama do campo vazio. O problema é ele rodar antes da hora.", "The validator is right: it only complains about an empty field. The problem is it running too early."),
              15: L("A GlobalKey só identifica o Form; não decide quando validar.", "The GlobalKey only identifies the Form; it doesn't decide when to validate.")})],
  resumo=L("O cadastro da farmácia abre com erro, recusa o celular certo da Dona Lurdes e aceita CPF com número trocado.", "The pharmacy sign-up opens with an error, rejects Dona Lurdes's correct mobile number and accepts a CPF with a swapped digit.")))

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

MASCARA_INI = """class ValorTexto {
  final String texto;
  final int cursor;
  const ValorTexto(this.texto, this.cursor);
  @override
  String toString() => '$texto|$cursor';
}

// No app, isto vira um TextInputFormatter (formatEditUpdate recebe o valor antigo e o novo).
// Formato: (61) 98888-7777. Só dígitos, no máximo 11, cursor no fim.
class MascaraTelefone {
  ValorTexto formatar(ValorTexto antigo, ValorTexto novo) {
    return novo;
  }
}
"""
MASCARA_SOL = """class ValorTexto {
  final String texto;
  final int cursor;
  const ValorTexto(this.texto, this.cursor);
  @override
  String toString() => '$texto|$cursor';
}

class MascaraTelefone {
  ValorTexto formatar(ValorTexto antigo, ValorTexto novo) {
    var d = novo.texto.replaceAll(RegExp(r'\\D'), '');
    if (d.length > 11) d = d.substring(0, 11);
    final String t;
    if (d.isEmpty) {
      t = '';
    } else if (d.length <= 2) {
      t = '($d';
    } else if (d.length <= 7) {
      t = '(${d.substring(0, 2)}) ${d.substring(2)}';
    } else {
      t = '(${d.substring(0, 2)}) ${d.substring(2, 7)}-${d.substring(7)}';
    }
    return ValorTexto(t, t.length);
  }
}
"""
MASCARA_PREL, MASCARA_INI, MASCARA_SOL = _prel(MASCARA_INI, MASCARA_SOL, "// No app, isto vira", "class MascaraTelefone")
_registrar("mascara", MASCARA_PREL, MASCARA_INI)

FORM_INI = """class CadastroAgente extends StatelessWidget {
  const CadastroAgente({super.key});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Cadastro de agente')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(children: [
          const Text('Preencha como está no seu documento.'),
          const TextField(decoration: InputDecoration(labelText: 'Nome completo')),
          const TextField(decoration: InputDecoration(labelText: 'CPF', helperText: 'Os 11 números, com ou sem pontos')),
          const TextField(decoration: InputDecoration(labelText: 'Celular com DDD')),
          const TextField(decoration: InputDecoration(labelText: 'E-mail')),
          const TextField(decoration: InputDecoration(labelText: 'Unidade de saúde')),
          Row(children: [
            OutlinedButton(onPressed: () {}, child: const Text('Salvar rascunho')),
            const SizedBox(width: 12),
            FilledButton(onPressed: () {}, child: const Text('Cadastrar agente')),
          ]),
        ]),
      ),
    );
  }
}
"""
FORM_SOL = """class CadastroAgente extends StatelessWidget {
  const CadastroAgente({super.key});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Cadastro de agente')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          const Text('Preencha como está no seu documento.'),
          const SizedBox(height: 12),
          const TextField(decoration: InputDecoration(labelText: 'Nome completo')),
          const TextField(decoration: InputDecoration(labelText: 'CPF', helperText: 'Os 11 números, com ou sem pontos')),
          const TextField(decoration: InputDecoration(labelText: 'Celular com DDD')),
          const TextField(decoration: InputDecoration(labelText: 'E-mail')),
          const TextField(decoration: InputDecoration(labelText: 'Unidade de saúde')),
          const SizedBox(height: 16),
          Wrap(spacing: 12, runSpacing: 8, children: [
            OutlinedButton(onPressed: () {}, child: const Text('Salvar rascunho')),
            FilledButton(onPressed: () {}, child: const Text('Cadastrar agente')),
          ]),
        ]),
      ),
    );
  }
}
"""

RAPIDO_INI = """class CadastroRapido extends StatefulWidget {
  const CadastroRapido({super.key});
  @override
  State<CadastroRapido> createState() => _CadastroRapidoState();
}

class _CadastroRapidoState extends State<CadastroRapido> {
  String _celular = '';
  String? _erro;

  void _enviar() {
    // O Pipo guarda o erro, mas nada muda na tela.
    if (_celular.trim().isEmpty) {
      _erro = 'Informe seu celular com DDD';
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Cadastro rápido')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          TextField(
            decoration: const InputDecoration(labelText: 'Celular com DDD'),
            onChanged: (v) {
              _celular = v;
            },
          ),
          const SizedBox(height: 16),
          FilledButton(onPressed: _enviar, child: const Text('Enviar')),
        ]),
      ),
    );
  }
}
"""
RAPIDO_SOL = """class CadastroRapido extends StatefulWidget {
  const CadastroRapido({super.key});
  @override
  State<CadastroRapido> createState() => _CadastroRapidoState();
}

class _CadastroRapidoState extends State<CadastroRapido> {
  String _celular = '';
  String? _erro;

  void _enviar() {
    setState(() {
      _erro = _celular.trim().isEmpty ? 'Informe seu celular com DDD' : null;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Cadastro rápido')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          TextField(
            decoration: InputDecoration(labelText: 'Celular com DDD', errorText: _erro),
            onChanged: (v) {
              _celular = v;
            },
          ),
          const SizedBox(height: 16),
          if (_erro != null) Text('Corrija antes de enviar: ${_erro!}'),
          FilledButton(onPressed: _enviar, child: const Text('Enviar')),
        ]),
      ),
    );
  }
}
"""

COD_RESET = """Future<void> _enviar() async {
  if (!_form.currentState!.validate()) return;
  setState(() => _enviando = true);
  try {
    await api.cadastrar(nome: _nome.text, cpf: _cpf.text);
    if (!mounted) return;
    Navigator.pop(context);
  } on ApiException catch (e) {
    if (!mounted) return;
    setState(() {
      _erroCpf = e.mensagemDoCampo('cpf');
      _form.currentState!.reset();
    });
  } finally {
    if (mounted) setState(() => _enviando = false);
  }
}"""

M.append(missao("m07b", 7, L("Um formulário de quem trabalha na área", "A form fit for professionals"), "pipo",
  L("O posto de saúde pediu ao Pipo o cadastro de agentes comunitários: nome, CPF, celular, e-mail e unidade. Na primeira semana chegaram quatro reclamações: um agente foi cadastrado duas vezes porque tocou duas vezes em \"Cadastrar\" com a rede lenta; outro perdeu tudo o que digitou quando a internet caiu; no celular pequeno da agente Rosa, com letra grande, o teclado cobre o campo e o botão some; e o teste de memória acusou vazamento na tela. A Koala abriu o código com ele.",
    "The health post asked Pipo for a sign-up form for community health workers: name, CPF, mobile, email and unit. In the first week four complaints arrived: one worker was registered twice because they tapped \"Sign up\" twice on a slow network; another lost everything they typed when the internet dropped; on Rosa's small phone, with large text, the keyboard covers the field and the button disappears; and the memory check flagged a leak on the screen. Koala opened the code with him."),
  L("Formulário profissional cuida do que acontece **em volta** da validação. **TextEditingController** e **FocusNode** são objetos com ouvintes: quem cria **descarta no dispose()**. **textInputAction: TextInputAction.next** e **onFieldSubmitted** levam ao próximo campo; **autofillHints** deixam o sistema preencher nome e e-mail; **inputFormatters** mexem no texto a cada mudança (filtrar, limitar, pôr máscara): um formatter recebe o valor antigo e o novo e devolve o valor final, com o cursor. Checagens que dependem do servidor (CPF já cadastrado) são **assíncronas** e não cabem no validator, que é síncrono: rode-as no envio e mostre o erro no campo. Durante o envio, **desabilite o botão** (onPressed: null), e num erro de rede **mantenha o que foi digitado**. Por fim, o teclado ocupa metade da tela: o Scaffold encolhe o corpo (`resizeToAvoidBottomInset`), então formulário **rola** (SingleChildScrollView) e botões lado a lado precisam poder **quebrar linha** com letra grande.",
    "A professional form takes care of what happens **around** validation. **TextEditingController** and **FocusNode** are objects with listeners: whoever creates them **disposes of them in dispose()**. **textInputAction: TextInputAction.next** and **onFieldSubmitted** move to the next field; **autofillHints** let the system fill in name and email; **inputFormatters** change the text on every edit (filter, limit, mask): a formatter receives the old and new value and returns the final value, with the cursor. Checks that depend on the server (CPF already registered) are **asynchronous** and don't fit in the validator, which is synchronous: run them on submit and show the error on the field. While sending, **disable the button** (onPressed: null), and on a network error **keep what was typed**. Finally, the keyboard takes half the screen: the Scaffold shrinks the body (`resizeToAvoidBottomInset`), so a form **scrolls** (SingleChildScrollView) and side-by-side buttons must be able to **wrap** with large text."),
  [termo(L("FocusNode", "FocusNode"), L("Objeto que representa o foco de um campo; deixa mover o foco por código e precisa de dispose().", "An object representing a field's focus; lets you move focus in code and needs dispose().")),
   termo(L("TextInputFormatter", "TextInputFormatter"), L("Recebe o valor antigo e o novo a cada mudança (digitada ou colada) e devolve o texto final com a seleção.", "Receives the old and new value on every change (typed or pasted) and returns the final text with the selection.")),
   termo(L("Validação assíncrona", "Async validation"), L("Checagem que precisa esperar uma resposta (servidor, banco) e por isso roda fora do validator.", "A check that must wait for an answer (server, database) and so runs outside the validator."))],
  [linha(L("O teste de memória acusou vazamento nesta tela. Aponte a linha que cria o objeto que o dispose() esqueceu.", "The memory check flagged a leak on this screen. Point to the line that creates the object dispose() forgot."),
     COD_CONTROLLERS, 4,
     L("Os dois controllers são descartados, mas o **FocusNode** criado na linha 4 não: falta `_focoCpf.dispose();`. FocusNode guarda ouvintes e se registra no gerenciador de foco; sem dispose, fica preso na memória.", "Both controllers are disposed of, but the **FocusNode** created on line 4 is not: `_focoCpf.dispose();` is missing. A FocusNode holds listeners and registers with the focus manager; without dispose, it stays stuck in memory."),
     [L("Compare o que é criado no topo com o que aparece no dispose().", "Compare what is created at the top with what appears in dispose()."), L("Um dos três objetos com dispose não aparece lá.", "One of the three disposable objects is missing there.")],
     porques={5: L("Um bool é valor simples: não tem ouvintes nem dispose.", "A bool is a plain value: it has no listeners or dispose."),
              2: L("_nome é descartado na linha 9.", "_nome is disposed of on line 9.")}),
   dart(L("A Rosa digita o celular só com números e quer ver a máscara aparecer enquanto digita. Escreva o `formatar` da máscara: guarda só dígitos (no máximo 11), monta `(61) 98888-7777` aos poucos e põe o cursor no fim. Ele recebe também o que foi colado e o que foi apagado.",
          "Rosa types her mobile number as digits only and wants to see the mask appear as she types. Write the mask's `formatar`: keep digits only (at most 11), build `(61) 98888-7777` step by step and put the cursor at the end. It also receives pasted and deleted text."),
     MASCARA_INI,
     [teste(L("primeiro dígito", "first digit"), "MascaraTelefone().formatar(const ValorTexto('', 0), const ValorTexto('6', 1))", "(6|2"),
      teste(L("começou o número", "the number has started"), "MascaraTelefone().formatar(const ValorTexto('(61', 3), const ValorTexto('(619', 4))", "(61) 9|6"),
      teste(L("número completo", "full number"), "MascaraTelefone().formatar(const ValorTexto('', 0), const ValorTexto('61988887777', 11))", "(61) 98888-7777|15"),
      teste(L("colou com espaços", "pasted with spaces"), "MascaraTelefone().formatar(const ValorTexto('', 0), const ValorTexto('61 9 8888 7777 ', 15))", "(61) 98888-7777|15"),
      teste(L("dígitos a mais", "too many digits"), "MascaraTelefone().formatar(const ValorTexto('', 0), const ValorTexto('619888877771234', 15))", "(61) 98888-7777|15"),
      teste(L("apagou o 9", "deleted the 9"), "MascaraTelefone().formatar(const ValorTexto('(61) 9', 6), const ValorTexto('(61) ', 5))", "(61|3"),
      teste(L("só letras", "letters only"), "MascaraTelefone().formatar(const ValorTexto('', 0), const ValorTexto('abc', 3))", "|0")],
     MASCARA_SOL,
     L("A máscara é uma **função do texto novo**: tira tudo que não é dígito, corta em 11 e remonta. Por isso colar, apagar e digitar caem no mesmo caminho, e apagar o 9 não deixa um \"(61) \" teimoso que a pessoa não consegue apagar. No Flutter, isso vira `class MascaraTelefone extends TextInputFormatter` com `formatEditUpdate(oldValue, newValue)` devolvendo `TextEditingValue(text: t, selection: TextSelection.collapsed(offset: t.length))`. Cursor sempre no fim é uma simplificação: editar no meio pede recalcular a posição. E a máscara é conforto: o validator e a API recebem **só os dígitos**.",
       "The mask is a **function of the new text**: strip everything that isn't a digit, cut at 11 and rebuild. That's why pasting, deleting and typing take the same path, and deleting the 9 doesn't leave a stubborn \"(61) \" that the person can't delete. In Flutter, this becomes `class MascaraTelefone extends TextInputFormatter` with `formatEditUpdate(oldValue, newValue)` returning `TextEditingValue(text: t, selection: TextSelection.collapsed(offset: t.length))`. Cursor always at the end is a simplification: editing in the middle requires recalculating the position. And the mask is a convenience: the validator and the API receive **digits only**."),
     [L("Não tente consertar o texto antigo: jogue fora tudo que não é dígito do texto novo, limite a 11 e remonte do zero.", "Don't try to repair the old text: throw away everything that isn't a digit in the new text, limit it to 11 and rebuild from scratch."), L("Pense em faixas pelo número de dígitos: DDD incompleto, DDD com o começo do número, número com hífen. O cursor vai para o fim do texto montado.", "Think in bands by number of digits: incomplete area code, area code plus the start of the number, number with a hyphen. The cursor goes to the end of the built text.")]),
   tela(L("A tela da Rosa: com letra 200% num celular de 320 px, os campos passam do fim da tela e os dois botões lado a lado estouram. Deixe o formulário rolar e os botões quebrarem linha quando não couberem.",
          "Rosa's screen: with 200% text on a 320 px phone, the fields run past the bottom and the two side-by-side buttons overflow. Make the form scroll and let the buttons wrap when they don't fit."),
     FORM_INI, "CadastroAgente",
     [{"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2},
      {"tipo": "sem_estouro", "larguras": [360], "escala": 1},
      {"tipo": "existe", "filtro": {"w": "SingleChildScrollView"}, "rotulo": L("O formulário rola (SingleChildScrollView).", "The form scrolls (SingleChildScrollView).")},
      {"tipo": "textos", "textos": ["Preencha como está no seu documento.", "Cadastrar agente", "Salvar rascunho"]}],
     FORM_SOL,
     L("**SingleChildScrollView** dá ao formulário altura sem limite e rolagem: com letra grande ou com o teclado aberto (o Scaffold encolhe o corpo pela altura do teclado), nada estoura e o campo focado pode rolar até aparecer. **Wrap** põe os botões lado a lado quando cabem e um embaixo do outro quando não cabem; uma Row nunca quebra linha. Os textos continuam todos lá: tirar rótulo para caber não é solução.",
       "**SingleChildScrollView** gives the form unlimited height and scrolling: with large text or with the keyboard open (the Scaffold shrinks the body by the keyboard's height), nothing overflows and the focused field can scroll into view. **Wrap** puts the buttons side by side when they fit and one under the other when they don't; a Row never wraps. All the texts are still there: removing labels to make things fit is not a fix."),
     [L("Com letra 200%, a coluna fica mais alta que a tela: ela precisa poder rolar.", "With 200% text, the column gets taller than the screen: it must be able to scroll."), L("Uma Row nunca quebra linha. Existe um widget que põe os filhos lado a lado quando cabem e embaixo quando não cabem.", "A Row never wraps. There is a widget that puts children side by side when they fit and underneath when they don't.")]),
   tela(L("O cadastro rápido do Pipo: com o campo vazio, a pessoa toca em Enviar e nada acontece. Faça o toque mostrar o erro no campo (errorText) e repetir a mensagem num aviso acima do botão: \"Corrija antes de enviar: Informe seu celular com DDD\". O jogo vai tocar em Enviar antes de conferir.",
          "Pipo's quick sign-up: with the field empty, the person taps Send and nothing happens. Make the tap show the error on the field (errorText) and repeat the message in a notice above the button: \"Corrija antes de enviar: Informe seu celular com DDD\". The game will tap Send before checking."),
     RAPIDO_INI, "CadastroRapido",
     [{"tipo": "textos", "textos": ["Corrija antes de enviar: Informe seu celular com DDD"]},
      {"tipo": "existe", "filtro": {"w": "TextField"}, "rotulo": L("O campo de celular continua na tela.", "The mobile field is still on screen.")},
      {"tipo": "sem_estouro", "larguras": [320], "escala": 2}],
     RAPIDO_SOL,
     L("Mudar um campo do State **não redesenha nada**: o Flutter só reconstrói quem chamou **setState**. Por isso o `_erro` do Pipo existia na memória e nunca aparecia. Com `setState`, o build roda de novo, o **errorText** pinta o campo e o aviso aparece perto do botão, onde a pessoa está olhando (com letra grande, o campo pode ter rolado para fora da tela). No app de verdade, o mesmo efeito vem do **Form com validate()**; aqui você viu o mecanismo por baixo.",
       "Changing a State field **redraws nothing**: Flutter only rebuilds whoever called **setState**. That's why Pipo's `_erro` existed in memory and never showed. With `setState`, build runs again, **errorText** paints the field and the notice appears near the button, where the person is looking (with large text, the field may have scrolled off screen). In a real app, the same effect comes from a **Form with validate()**; here you saw the mechanism underneath."),
     [L("O erro é guardado, mas a tela não fica sabendo. Quem avisa o Flutter que precisa desenhar de novo?", "The error is stored, but the screen never finds out. Who tells Flutter it needs to draw again?"), L("Depois disso, o build precisa usar o erro em dois lugares: na decoração do campo e num aviso que só existe quando há erro.", "After that, build must use the error in two places: in the field's decoration and in a notice that only exists when there is an error.")],
     exige=[regra_codigo(r"setState\(", "Usa setState para a tela mudar.", "Uses setState so the screen changes."),
            regra_codigo(r"errorText:\s*_erro", "O campo mostra o erro (errorText: _erro).", "The field shows the error (errorText: _erro).")],
     toques=["Enviar"]),
   escolha(L("Para checar se o CPF já existe no servidor, o Pipo escreveu um validator com `await api.cpfExiste(v)`. O que acontece?", "To check whether the CPF already exists on the server, Pipo wrote a validator with `await api.cpfExiste(v)`. What happens?"),
     [(L("Não compila: o validator é síncrono e devolve String?, não Future", "It won't compile: the validator is synchronous and returns String?, not Future"), True, L("Isso: um validator async devolveria Future<String?>, que não é o tipo pedido.", "Right: an async validator would return Future<String?>, which is not the required type.")),
      (L("Funciona, mas o Form espera a resposta e trava a tela até o servidor responder", "It works, but the Form awaits the answer and freezes the screen until the server replies"), False, L("O Form não espera Futures nos validators; ele nem aceita esse tipo.", "The Form does not await Futures in validators; it doesn't even accept that type.")),
      (L("Funciona, porque o Flutter roda os validators em outra thread", "It works, because Flutter runs validators on another thread"), False, L("Validators rodam na thread de UI e de forma síncrona.", "Validators run on the UI thread, synchronously."))],
     L("O validator é **síncrono**. Checagem no servidor vai para o **envio**: valide o formato no validator, chame a API ao enviar e, se ela disser que o CPF existe, guarde a mensagem num estado e mostre-a no campo (por exemplo com `forceErrorText` ou um validator que leia esse estado).", "The validator is **synchronous**. Server checks belong in **submit**: validate the format in the validator, call the API on sending and, if it says the CPF exists, store the message in state and show it on the field (for example with `forceErrorText` or a validator that reads that state)."),
     [L("Qual é o tipo de retorno de um validator?", "What is a validator's return type?"), L("Uma função async sempre devolve Future.", "An async function always returns a Future.")]),
   escolha(L("Com a rede lenta, um agente tocou três vezes em \"Cadastrar\". O que no código ao lado impede três cadastros?", "On a slow network, a worker tapped \"Sign up\" three times. What in the code next to it prevents three sign-ups?"),
     [(L("onPressed recebe null enquanto _enviando é true", "onPressed gets null while _enviando is true"), True, L("Isso: no Flutter, onPressed nulo desabilita o botão até o finally liberar.", "Right: in Flutter, a null onPressed disables the button until finally releases it.")),
      (L("O validate() na primeira linha recusa o segundo e o terceiro toque", "validate() on the first line rejects the second and third taps"), False, L("Os dados continuam válidos no segundo toque; validate() deixaria passar.", "The data is still valid on the second tap; validate() would let it through.")),
      (L("O if (!mounted) return; descarta os toques", "if (!mounted) return; discards the taps"), False, L("mounted só diz se a tela ainda existe; não segura toques.", "mounted only says whether the screen still exists; it doesn't hold back taps."))],
     L("O estado **_enviando** vira true antes do await e o botão recebe **onPressed: null**: desabilitado, ele não dispara de novo. O **finally** devolve o botão mesmo se der erro. Do lado do servidor, uma **chave de idempotência** protege também, como você verá no Mundo 9: o botão protege contra toque duplo, a chave protege contra retentativa.", "The **_enviando** state becomes true before the await and the button gets **onPressed: null**: disabled, it won't fire again. **finally** gives the button back even on error. On the server side, an **idempotency key** protects too, as you will see in World 9: the button protects against double taps, the key against retries."),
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
     [("next", L("Pular de campo", "Moving between fields")), ("auto", L("Preencher sozinho", "Filling in automatically")), ("filtro", L("Mexer no texto digitado", "Changing the typed text")), ("tela", L("Caber na tela", "Fitting on screen"))],
     [(L("textInputAction: TextInputAction.next", "textInputAction: TextInputAction.next"), "next"),
      (L("onFieldSubmitted: (_) => _focoCpf.requestFocus()", "onFieldSubmitted: (_) => _focoCpf.requestFocus()"), "next"),
      (L("autofillHints: const [AutofillHints.email]", "autofillHints: const [AutofillHints.email]"), "auto"),
      (L("inputFormatters: [MascaraTelefone()]", "inputFormatters: [MascaraTelefone()]"), "filtro"),
      (L("inputFormatters: [LengthLimitingTextInputFormatter(11)]", "inputFormatters: [LengthLimitingTextInputFormatter(11)]"), "filtro"),
      (L("body: SingleChildScrollView(child: Form(...))", "body: SingleChildScrollView(child: Form(...))"), "tela")],
     L("**textInputAction** troca a tecla do teclado para \"próximo\" e **onFieldSubmitted** move o foco; **autofillHints** conversam com o preenchimento do sistema e do gerenciador de senhas; **inputFormatters** filtram, limitam ou mascaram; e a **rolagem** deixa o formulário caber com teclado aberto e letra grande.", "**textInputAction** changes the keyboard key to \"next\" and **onFieldSubmitted** moves focus; **autofillHints** talk to the system's autofill and password manager; **inputFormatters** filter, limit or mask; and **scrolling** lets the form fit with the keyboard open and large text."),
     [L("Qual deles fala com o gerenciador de senhas do celular?", "Which one talks to the phone's password manager?"), L("Formatter muda o texto; action e submitted mudam o foco; rolagem muda o espaço.", "Formatters change the text; action and submitted change focus; scrolling changes space.")])],
  escolha(L("Caso novo: no app da padaria, o campo de quantidade usa FilteringTextInputFormatter.digitsOnly. Um cliente cola \"2 unidades\" no campo. O que fica escrito?", "New case: in the bakery app, the quantity field uses FilteringTextInputFormatter.digitsOnly. A customer pastes \"2 units\" into it. What ends up written?"),
     [(L("\"2 unidades\", porque o formatter só age em tecla digitada no teclado", "\"2 units\", because formatters only act on keys typed on the keyboard"), False, L("Formatters agem em toda mudança de texto, inclusive colar.", "Formatters act on every text change, including pasting.")),
      (L("\"2\", porque o formatter também filtra o texto colado no campo", "\"2\", because the formatter also filters text pasted into the field"), True, L("Isso: o formatter recebe o valor novo inteiro e tira o que não é dígito.", "Right: the formatter receives the whole new value and removes non-digits.")),
      (L("Campo vazio, porque o formatter recusa a colagem inteira", "An empty field, because the formatter rejects the whole paste"), False, L("O filtro tira caracteres; não recusa tudo.", "The filter removes characters; it doesn't reject everything."))],
     L("Um **TextInputFormatter** recebe o valor antigo e o novo a **cada mudança**, digitada ou colada, como a sua máscara de telefone. O digitsOnly mantém só 0 a 9: fica **\"2\"**. Ainda assim, valide no envio: formatter é conforto, não regra de negócio.", "A **TextInputFormatter** receives the old and new value on **every change**, typed or pasted, just like your phone mask. digitsOnly keeps only 0 to 9: it becomes **\"2\"**. Still validate on submit: a formatter is a convenience, not a business rule."),
     [L("Colar também é uma mudança no texto do campo.", "Pasting is also a change to the field's text."), L("digitsOnly remove letras e espaços.", "digitsOnly removes letters and spaces.")]),
  L("Formulário profissional: **dispose** em controllers e FocusNodes, máscara como **função do texto novo**, checagem no servidor **no envio**, botão **desabilitado enquanto envia**, erro que **não apaga** o que foi digitado e tela que **rola** com teclado e letra grande.", "A professional form: **dispose** of controllers and FocusNodes, a mask as a **function of the new text**, server checks **on submit**, button **disabled while sending**, errors that **don't erase** what was typed and a screen that **scrolls** with the keyboard and large text."),
  [escolha(L("No celular pequeno, a Rosa toca no último campo e o teclado cobre o campo e o botão. A tela é um Column dentro de um Padding. O que o Flutter mostra e qual é a correção?", "On the small phone, Rosa taps the last field and the keyboard covers the field and the button. The screen is a Column inside a Padding. What does Flutter show and what is the fix?"),
     [(L("Faixa de estouro embaixo; pôr o Column num SingleChildScrollView", "An overflow stripe at the bottom; put the Column in a SingleChildScrollView"), True, L("Isso: o Scaffold encolhe o corpo pela altura do teclado, o Column não cabe e não rola.", "Right: the Scaffold shrinks the body by the keyboard's height, and the Column doesn't fit or scroll.")),
      (L("Nada de errado; desligar o resizeToAvoidBottomInset resolve de vez", "Nothing wrong; turning off resizeToAvoidBottomInset fixes it once and for all"), False, L("Desligar faz o teclado ficar por cima dos campos, sem estouro mas sem acesso.", "Turning it off lets the keyboard sit over the fields: no overflow, but no access either.")),
      (L("Erro de layout; trocar os TextField por campos com altura fixa", "A layout error; replace the TextFields with fixed-height fields"), False, L("Altura fixa não faz caber o que é maior que a tela.", "A fixed height doesn't make something taller than the screen fit."))],
     L("Com o teclado aberto, o **Scaffold encolhe o corpo** (viewInsets.bottom). Um Column que não rola estoura (\"bottom overflowed by N pixels\") e o campo fica atrás do teclado. **SingleChildScrollView** resolve, e o TextField focado rola até aparecer.", "With the keyboard open, the **Scaffold shrinks the body** (viewInsets.bottom). A Column that doesn't scroll overflows (\"bottom overflowed by N pixels\") and the field ends up behind the keyboard. **SingleChildScrollView** fixes it, and the focused TextField scrolls into view."),
     [L("O que o Scaffold faz com o corpo quando o teclado abre?", "What does the Scaffold do with the body when the keyboard opens?"), L("Column não rola.", "A Column doesn't scroll.")]),
   linha(L("O servidor responde \"CPF já cadastrado\" e o agente perde o nome, o celular e o e-mail que tinha digitado. Qual linha apaga tudo?", "The server answers \"CPF already registered\" and the worker loses the name, mobile and email they had typed. Which line wipes everything?"),
     COD_RESET, 12,
     L("`reset()` devolve cada campo ao valor inicial; com controllers, isso esvazia o texto. No erro, guarde só a mensagem do servidor e **deixe o resto como está**: a pessoa corrige o CPF e envia de novo.", "`reset()` returns each field to its initial value; with controllers, that empties the text. On error, keep only the server's message and **leave the rest alone**: the person fixes the CPF and sends again."),
     [L("O que precisa sobreviver a um erro do servidor?", "What must survive a server error?"), L("Procure a chamada que devolve os campos ao começo.", "Look for the call that sends the fields back to the start.")],
     porques={7: L("pop só roda no sucesso; no erro o código vai para o catch.", "pop only runs on success; on error the code goes to the catch."),
              11: L("Guardar a mensagem do servidor para mostrar no campo está certo.", "Keeping the server's message to show on the field is right.")})],
  resumo=L("O cadastro dos agentes duplica gente, perde texto, some atrás do teclado e vaza memória.", "The worker sign-up duplicates people, loses text, hides behind the keyboard and leaks memory.")))

# ======================= Mundo 8 · Storage =======================
COD_DRIFT = """class Itens extends Table {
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
}"""

COFRE_INI = """// Falsos do shared_preferences e do flutter_secure_storage, só para o exercício.
class Preferencias {
  final Map<String, Object> _dados;
  Preferencias([Map<String, Object>? dados]) : _dados = {...?dados};
  Future<bool?> getBool(String chave) async => _dados[chave] as bool?;
  Future<void> setBool(String chave, bool valor) async => _dados[chave] = valor;
}

class Cofre {
  final Map<String, String> _dados;
  Cofre([Map<String, String>? dados]) : _dados = {...?dados};
  Future<String?> read(String chave) async => _dados[chave];
  Future<void> write(String chave, String valor) async => _dados[chave] = valor;
  Future<void> deleteAll() async => _dados.clear();
}

// Roda no main(), antes da primeira tela.
Future<void> prepararArmazenamento(Preferencias prefs, Cofre cofre) async {
}

// O app abre logado se houver token no cofre.
Future<bool> abreLogado(Preferencias prefs, Cofre cofre) async {
  await prepararArmazenamento(prefs, cofre);
  return await cofre.read('token') != null;
}
"""
COFRE_SOL = COFRE_INI.replace("""Future<void> prepararArmazenamento(Preferencias prefs, Cofre cofre) async {
}""", """Future<void> prepararArmazenamento(Preferencias prefs, Cofre cofre) async {
  // As preferências somem ao desinstalar; o Keychain do iOS, não.
  // Sem a marca, é uma instalação nova: o que estiver no cofre é de outra vida do app.
  if (await prefs.getBool('ja_abriu') != true) {
    await cofre.deleteAll();
    await prefs.setBool('ja_abriu', true);
  }
}""")
COFRE_PREL, COFRE_INI, COFRE_SOL = _prel(COFRE_INI, COFRE_SOL, "// Roda no main()", fim="// O app abre logado")
_registrar("cofre", COFRE_PREL, COFRE_INI)

COD_SESSAO = """Future<void> salvarSessao(Sessao s) async {
  final prefs = SharedPreferencesAsync();
  await prefs.setString('nome', s.nome);
  await prefs.setString('refresh', s.refreshToken);
  await cofre.write(key: 'acesso', value: s.accessToken);
}"""

M.append(missao("m08a", 8, L("Cada dado na sua gaveta", "Every piece of data in its drawer"), "koala",
  L("O app da padaria precisa lembrar coisas entre uma abertura e outra: o tema escuro que a Dona Lurdes escolheu, o token de login dela, a lista de compras do mês (800 itens, com busca) e as fotos dos bolos de encomenda. O Pipo guardou tudo no shared_preferences, \"porque é o mais fácil\". Depois vieram dois mistérios: no iPhone do neto, que desinstalou e instalou o app de novo, ele abriu já logado na conta de outra pessoa da família; e no celular novo da Dona Lurdes, restaurado do backup, o app quebra ao abrir. A Koala pegou o caderno.",
    "The bakery app needs to remember things between launches: the dark theme Dona Lurdes chose, her login token, the monthly shopping list (800 items, with search) and the photos of the cakes ordered. Pipo stored everything in shared_preferences, \"because it's the easiest\". Then came two mysteries: on her grandson's iPhone, which uninstalled and reinstalled the app, it opened already logged in to another family member's account; and on Dona Lurdes's new phone, restored from a backup, the app crashes on launch. Koala picked up her notebook."),
  L("Cada tipo de dado tem sua gaveta. **shared_preferences** guarda **poucos valores pequenos** num arquivo simples, sem cifrar; a API nova tem **SharedPreferencesAsync** (cada leitura vai à plataforma, sempre fresca) e **SharedPreferencesWithCache** (lê do cache na hora, com uma lista de chaves permitidas); no Android as duas usam outro armazenamento, e quem vem do `getInstance()` antigo precisa **migrar** antes. **flutter_secure_storage** usa o **Keychain** (iOS) e o **Keystore** (Android) para **segredos** como tokens, com dois cuidados: no iOS o Keychain **sobrevive à desinstalação**, e no Android o **backup automático** pode restaurar dados cifrados num aparelho que não tem a chave. **SQLite** (com **drift** ou **sqflite**) guarda **dados estruturados** com consultas, índices e transações; se forem dados de saúde, que a **LGPD (art. 5º, II, e art. 11)** trata como **sensíveis**, o banco vai **cifrado** (por exemplo SQLCipher), com a chave no cofre. Arquivos grandes vão para o disco (pasta do **path_provider**) e no banco fica o caminho. E todo formato que muda precisa de **versão e migração**.",
    "Every kind of data has its drawer. **shared_preferences** stores **a few small values** in a simple, unencrypted file; the newer API has **SharedPreferencesAsync** (every read goes to the platform, always fresh) and **SharedPreferencesWithCache** (reads from a cache instantly, with an allow-list of keys); on Android both use different storage, and anyone coming from the old `getInstance()` must **migrate** first. **flutter_secure_storage** uses the **Keychain** (iOS) and **Keystore** (Android) for **secrets** such as tokens, with two caveats: on iOS the Keychain **survives uninstalling**, and on Android **auto backup** can restore encrypted data onto a device that doesn't have the key. **SQLite** (with **drift** or **sqflite**) stores **structured data** with queries, indexes and transactions; if it is health data, which Brazil's **LGPD (art. 5, II, and art. 11)** treats as **sensitive**, the database is **encrypted** (for example SQLCipher), with the key in the vault. Large files go to disk (a **path_provider** folder) with the path in the database. And every format that changes needs a **version and a migration**."),
  [termo(L("Keystore / Keychain", "Keystore / Keychain"), L("Cofres do Android e do iOS para chaves e segredos, protegidos pelo sistema.", "Android and iOS vaults for keys and secrets, protected by the system.")),
   termo(L("Dado pessoal sensível", "Sensitive personal data"), L("Na LGPD, entre outros, dado de saúde: pede base legal específica e proteção reforçada.", "Under the LGPD, among others, health data: it needs a specific legal basis and stronger protection.")),
   termo(L("Migração", "Migration"), L("Código que converte os dados do formato antigo para o novo quando o app atualiza.", "Code that converts data from the old format to the new one when the app updates."))],
  [classificar(L("Em que gaveta vai cada dado do app da padaria?", "Which drawer does each piece of the bakery app's data go in?"),
     [("prefs", L("shared_preferences", "shared_preferences")), ("seguro", L("Armazenamento seguro", "Secure storage")), ("banco", L("Banco SQLite", "SQLite database")), ("arquivo", L("Arquivo no disco", "File on disk"))],
     [(L("Tema escuro ligado", "Dark theme on"), "prefs"),
      (L("Token de login da Dona Lurdes", "Dona Lurdes's login token"), "seguro"),
      (L("Lista de 800 itens com busca por nome", "List of 800 items with search by name"), "banco"),
      (L("Foto de 3 MB do bolo de encomenda", "3 MB photo of the ordered cake"), "arquivo"),
      (L("Idioma escolhido (pt ou en)", "Chosen language (pt or en)"), "prefs"),
      (L("Histórico de pedidos com data, total e itens", "Order history with date, total and items"), "banco"),
      (L("Chave que cifra o banco", "The key that encrypts the database"), "seguro")],
     L("Preferência pequena → **shared_preferences**; segredo (inclusive a chave de um banco cifrado) → **armazenamento seguro**; dados com estrutura e consulta → **banco**; binário grande → **arquivo**, com o caminho no banco. Foto em base64 no banco cresce um terço e pesa em toda consulta.", "Small preference → **shared_preferences**; secret (including the key of an encrypted database) → **secure storage**; structured, queryable data → **database**; large binary → **file**, with the path in the database. A base64 photo in the database grows by a third and weighs on every query."),
     [L("Pergunte: é segredo? É grande? Precisa de busca?", "Ask: is it secret? Is it large? Does it need searching?"), L("A chave de um cofre também é segredo.", "The key to a vault is a secret too.")]),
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
     COD_DRIFT, 12,
     L("A migração está escrita, mas o **schemaVersion** continua **1**: o drift compara a versão salva no aparelho (1) com a do código (1), não vê mudança e nunca chama onUpgrade. Subir para **2** faz a migração rodar uma vez. Esse erro escapa de quem só testa com o app instalado do zero; por isso o drift gera **testes de migração** a partir de fotos do esquema de cada versão (`drift_dev make-migrations`).", "The migration is written, but **schemaVersion** is still **1**: drift compares the version stored on the device (1) with the one in the code (1), sees no change and never calls onUpgrade. Raising it to **2** makes the migration run once. This mistake slips past anyone who only tests with a fresh install; that's why drift generates **migration tests** from snapshots of each version's schema (`drift_dev make-migrations`)."),
     [L("O que o drift compara para decidir se roda onUpgrade?", "What does drift compare to decide whether to run onUpgrade?"), L("A migração pede de < 2, mas qual número o banco anuncia?", "The migration asks for de < 2, but which number does the database announce?")],
     porques={4: L("A coluna nova está certa, com valor padrão para as linhas antigas.", "The new column is right, with a default for old rows."),
              16: L("onUpgrade é o lugar certo da migração; o problema é ela nunca ser chamada.", "onUpgrade is the right place for the migration; the problem is that it's never called."),
              17: L("A condição está certa: roda para quem vem da versão 1.", "The condition is right: it runs for anyone coming from version 1.")}),
   dart(L("O mistério do neto: no iOS, o Keychain guarda o token mesmo depois de desinstalar o app, mas as preferências somem. Escreva `prepararArmazenamento`: numa instalação nova (sem a preferência `ja_abriu`), apague o cofre e marque `ja_abriu = true`. Depois disso, o login normal precisa sobreviver às próximas aberturas.",
          "The grandson's mystery: on iOS, the Keychain keeps the token even after uninstalling the app, but preferences disappear. Write `prepararArmazenamento`: on a fresh install (no `ja_abriu` preference), wipe the vault and set `ja_abriu = true`. After that, a normal login must survive later launches."),
     COFRE_INI,
     [teste(L("reinstalou: não abre logado com o token antigo", "reinstalled: doesn't open logged in with the old token"), "await abreLogado(Preferencias(), Cofre({'token': 'do-primo'}))", "false"),
      teste(L("abertura comum continua logada", "a normal launch stays logged in"), "await abreLogado(Preferencias({'ja_abriu': true}), Cofre({'token': 'da-lurdes'}))", "true"),
      teste(L("a primeira abertura deixa a marca", "the first launch leaves the mark"), "await (() async { final p = Preferencias(); await prepararArmazenamento(p, Cofre()); return p.getBool('ja_abriu'); })()", "true"),
      teste(L("login feito depois da primeira abertura sobrevive à segunda", "a login made after the first launch survives the second"), "await (() async { final p = Preferencias(); final c = Cofre(); await abreLogado(p, c); await c.write('token', 'novo'); return abreLogado(p, c); })()", "true")],
     COFRE_SOL,
     L("No iOS, itens do **Keychain** pertencem ao aparelho e **não são apagados** quando o app é desinstalado; as **preferências** são. A diferença entre os dois vira um detector de instalação nova: sem a marca, o cofre é de outra vida do app e deve ser limpo **antes** de qualquer tela ler o token. A mesma ideia vale para o Android com backup: trate um cofre ilegível como \"sem login\", nunca como erro fatal.", "On iOS, **Keychain** items belong to the device and are **not deleted** when the app is uninstalled; **preferences** are. The difference between the two becomes a fresh-install detector: without the mark, the vault is from another life of the app and must be cleared **before** any screen reads the token. The same idea applies to Android with backups: treat an unreadable vault as \"not logged in\", never as a fatal error."),
     [L("O que some na desinstalação do iOS e o que fica? O que some serve de marca de \"já abri antes\".", "What disappears when an iOS app is uninstalled, and what stays? What disappears can serve as an \"I have opened before\" mark."), L("A limpeza só pode acontecer numa instalação nova, e a marca precisa ser gravada logo depois; senão o login de amanhã também seria apagado.", "The wipe may only happen on a fresh install, and the mark must be written right after; otherwise tomorrow's login would be wiped too.")]),
   escolha(L("O outro mistério: a Dona Lurdes trocou de celular Android, restaurou o backup do Google e o app quebra ao ler o token. O que aconteceu?", "The other mystery: Dona Lurdes switched Android phones, restored her Google backup and the app crashes reading the token. What happened?"),
     [(L("O backup trouxe o token cifrado, mas a chave do Keystore ficou no aparelho antigo", "The backup brought the encrypted token, but the Keystore key stayed on the old phone"), True, L("Isso: dado cifrado sem a chave é ilegível; exclua o cofre do backup e trate a falha como sem login.", "Right: encrypted data without the key is unreadable; exclude the vault from backup and treat the failure as not logged in.")),
      (L("O backup do Google não leva dados de apps, só fotos, contatos e mensagens", "Google backup doesn't carry app data, only photos, contacts and messages"), False, L("O backup automático inclui preferências e bancos do app, a menos que você exclua.", "Auto backup includes the app's preferences and databases unless you exclude them.")),
      (L("O token expirou durante a troca de aparelho, e o servidor recusou o login", "The token expired while she switched phones, and the server refused her login"), False, L("Token vencido dá 401, não quebra ao ler o arquivo.", "An expired token gives a 401; it doesn't crash reading the file."))],
     L("O **backup automático do Android** copia os arquivos do app (preferências, bancos) para a nuvem e restaura no aparelho novo. As chaves do **Keystore** ficam presas ao hardware do aparelho antigo: o token cifrado chega, a chave não. Correção dupla: **excluir** o arquivo do cofre do backup (`dataExtractionRules` / `fullBackupContent` no manifesto) e **tratar a falha de leitura** como \"faça login de novo\".", "**Android auto backup** copies the app's files (preferences, databases) to the cloud and restores them on the new device. **Keystore** keys stay bound to the old device's hardware: the encrypted token arrives, the key doesn't. Two-part fix: **exclude** the vault's file from backup (`dataExtractionRules` / `fullBackupContent` in the manifest) and **handle the read failure** as \"please log in again\"."),
     [L("O que viaja no backup e o que fica preso ao aparelho?", "What travels in the backup and what stays bound to the device?"), L("Cifrado sem chave não abre.", "Encrypted without a key doesn't open.")]),
   escolha(L("O Pipo vai trocar o SharedPreferences.getInstance() antigo pelo SharedPreferencesWithCache (o tema é lido no build, sem await). O app já tem milhares de pessoas com tema salvo. O que mais ele precisa fazer?", "Pipo is replacing the old SharedPreferences.getInstance() with SharedPreferencesWithCache (the theme is read in build, without await). The app already has thousands of people with a saved theme. What else does he need to do?"),
     [(L("Nada: o WithCache lê o mesmo arquivo que o getInstance() gravava até hoje", "Nothing: WithCache reads the same file that getInstance() has been writing to"), False, L("No Android, as APIs novas usam outro armazenamento e não enxergam o que a antiga gravou.", "On Android, the new APIs use different storage and don't see what the old one wrote.")),
      (L("Rodar migrateLegacySharedPreferencesToSharedPreferencesAsyncIfNecessary no main", "Run migrateLegacySharedPreferencesToSharedPreferencesAsyncIfNecessary in main"), True, L("Isso: copia uma vez os valores antigos para o armazenamento novo, antes de criar o WithCache.", "Right: it copies the old values once into the new storage, before creating WithCache.")),
      (L("Usar SharedPreferencesAsync no lugar, porque só ele consegue ler o arquivo antigo", "Use SharedPreferencesAsync instead, because only it can read the old file"), False, L("Async e WithCache usam o mesmo armazenamento novo; nenhum dos dois lê o antigo sem migrar.", "Async and WithCache share the same new storage; neither reads the old one without migrating."))],
     L("No Android, **SharedPreferencesAsync** e **SharedPreferencesWithCache** gravam num armazenamento diferente do `getInstance()` antigo. Sem migrar, o tema de todo mundo volta ao padrão na atualização. A função **migrateLegacySharedPreferencesToSharedPreferencesAsyncIfNecessary** (do próprio pacote) roda no `main`, uma vez, antes de criar o WithCache, e marca que já migrou. Quanto à escolha: **WithCache** carrega as chaves permitidas uma vez e responde **na hora** (bom para o que a tela lê sempre); **Async** vai à plataforma a cada leitura (bom quando outro código, como um isolate de segundo plano, também escreve).",
       "On Android, **SharedPreferencesAsync** and **SharedPreferencesWithCache** write to storage that is different from the old `getInstance()`. Without migrating, everyone's theme goes back to the default on update. The function **migrateLegacySharedPreferencesToSharedPreferencesAsyncIfNecessary** (from the package itself) runs in `main`, once, before creating WithCache, and records that it has migrated. As for the choice: **WithCache** loads the allowed keys once and answers **instantly** (good for what the screen reads all the time); **Async** goes to the platform on every read (good when other code, like a background isolate, also writes)."),
     [L("Leia a documentação da troca de API: o armazenamento é o mesmo no Android?", "Read the API switch documentation: is the storage the same on Android?"), L("O pacote traz uma função própria para levar os valores antigos para o lugar novo.", "The package ships its own function to carry the old values over to the new place.")])],
  escolha(L("Caso novo: o app do posto de saúde vai guardar no aparelho o número do cartão do SUS de cada pessoa da família e o histórico de vacinas, para funcionar sem sinal. Qual desenho respeita a LGPD e o bom senso?", "New case: the health post app will store each family member's SUS card number and vaccine history on the device, to work without signal. Which design respects the LGPD and common sense?"),
     [(L("Cartões no cofre e vacinas numa tabela comum do SQLite, porque datas de vacina não são segredo", "Cards in the vault and vaccines in a plain SQLite table, because vaccine dates aren't secrets"), False, L("Histórico de vacinas é dado de saúde: sensível pela LGPD, pede proteção reforçada.", "Vaccine history is health data: sensitive under the LGPD, it needs stronger protection.")),
      (L("Cartões no cofre e vacinas num banco cifrado, com a chave do banco no cofre", "Cards in the vault and vaccines in an encrypted database, with its key in the vault"), True, L("Isso: dado de saúde é sensível (art. 11); banco cifrado e chave protegida pelo sistema.", "Right: health data is sensitive (art. 11); an encrypted database and a key protected by the system.")),
      (L("Tudo no cofre seguro, com o histórico em JSON numa chave por pessoa", "Everything in the secure vault, the history as JSON in one key per person"), False, L("O cofre é para segredos pequenos; histórico precisa de consulta e migração.", "The vault is for small secrets; history needs queries and migrations."))],
     L("A LGPD chama dado referente à **saúde** de **dado pessoal sensível** (art. 5º, II) e pede tratamento com base legal própria e segurança reforçada (art. 11). No aparelho, isso vira **banco cifrado** (SQLCipher, por exemplo) para o histórico, com a **chave no Keystore/Keychain**, e só o necessário guardado. Banco comum fica legível em backup, aparelho com root ou perícia.", "The LGPD calls data about **health** **sensitive personal data** (art. 5, II) and requires its own legal basis and stronger security (art. 11). On the device, that means an **encrypted database** (SQLCipher, for example) for the history, with the **key in the Keystore/Keychain**, and only what is needed stored. A plain database is readable in backups, on rooted phones or in forensics."),
     [L("Vacina é dado de saúde?", "Is a vaccine record health data?"), L("Estrutura pede banco; sensível pede cifra.", "Structure calls for a database; sensitive calls for encryption.")]),
  L("**Preferência** pequena (com cache ou sempre fresca), **segredo** no cofre (que sobrevive à desinstalação no iOS e não viaja no backup), **estrutura** no banco (cifrado se for dado sensível), **binário** em arquivo, e todo formato com **versão, migração e teste**.", "Small **preference** (cached or always fresh), **secret** in the vault (which survives uninstalling on iOS and doesn't travel in backups), **structure** in the database (encrypted if the data is sensitive), **binary** in a file, and every format with a **version, migration and test**."),
  [escolha(L("O app da farmácia guarda o token no shared_preferences \"só por enquanto\". A versão de testes, um build depurável, foi instalada no celular de uma atendente. Um técnico com cabo USB e o adb copia os arquivos do app. O que ele consegue?", "The pharmacy app keeps the token in shared_preferences \"just for now\". The test version, a debuggable build, was installed on an attendant's phone. A technician with a USB cable and adb copies the app's files. What can he get?"),
     [(L("Ler o token em texto puro e entrar na conta da atendente pelo computador", "Read the token in plain text and get into the attendant's account from a computer"), True, L("Isso: num build depurável, o adb lê a pasta do app, e preferências são um XML sem cifra.", "Right: on a debuggable build, adb reads the app's folder, and preferences are an unencrypted XML.")),
      (L("Nada, porque desde o Android 12 o adb backup não copia mais dados de apps", "Nothing, because since Android 12 adb backup no longer copies app data"), False, L("Vale para apps de produção com targetSdk 31 ou mais; build depurável e aparelho com root continuam abertos.", "That holds for production apps targeting SDK 31 or higher; debuggable builds and rooted phones are still open.")),
      (L("Só o tema e o idioma, porque o token fica guardado só na memória do app", "Only the theme and language, because the token is kept only in the app's memory"), False, L("Se foi gravado no shared_preferences, está num arquivo no disco.", "If it was written to shared_preferences, it's in a file on disk."))],
     L("Desde o Android 12, o `adb backup` de um app de produção com targetSdk 31 ou mais não leva os dados dele. Mas build **depurável** (o adb entra na pasta do app), aparelho com **root**, ferramenta de perícia e um backup mal configurado leem o arquivo das preferências, que é texto puro. \"Só por enquanto\" vira produção: segredo vai para o **cofre** desde o primeiro dia.", "Since Android 12, `adb backup` of a production app targeting SDK 31 or higher doesn't take its data. But a **debuggable** build (adb gets into the app's folder), a **rooted** phone, forensic tools and a badly configured backup can read the preferences file, which is plain text. \"Just for now\" becomes production: secrets go to the **vault** from day one."),
     [L("O build era de produção ou depurável?", "Was the build production or debuggable?"), L("Preferências são cifradas?", "Are preferences encrypted?")]),
   linha(L("A revisão de segurança achou um segredo num arquivo sem cifra. Qual linha?", "The security review found a secret in an unencrypted file. Which line?"),
     COD_SESSAO, 4,
     L("O **refresh token** dura semanas e troca por tokens novos: é o segredo mais valioso da sessão e foi parar nas preferências, em texto puro. Ele vai para o **cofre** (`cofre.write`). O nome da saudação pode ficar nas preferências, e o access token, de vida curta, poderia até viver só na memória.", "The **refresh token** lasts weeks and trades for new tokens: it is the session's most valuable secret and it ended up in preferences, in plain text. It goes in the **vault** (`cofre.write`). The greeting name can stay in preferences, and the short-lived access token could even live only in memory."),
     [L("Qual desses valores, nas mãos de outra pessoa, abre a conta por semanas?", "Which of these values, in someone else's hands, opens the account for weeks?"), L("Compare onde cada valor é gravado.", "Compare where each value is written.")],
     porques={3: L("O nome para a saudação não é segredo; pode ficar nas preferências.", "The greeting name isn't a secret; it can stay in preferences."),
              5: L("O cofre está certo para o access token.", "The vault is right for the access token.")})],
  resumo=L("O Pipo guardou tudo no mesmo lugar; o neto abriu logado na conta errada e o celular restaurado quebra.", "Pipo stored everything in one place; the grandson opened logged into the wrong account and the restored phone crashes.")))

COD_STREAM_BUILD = """class _ListaState extends State<ListaCompras> {
  @override
  Widget build(BuildContext context) {
    return StreamBuilder<List<Item>>(
      stream: banco.observarItens(),
      builder: (context, snap) {
        final itens = snap.data ?? const <Item>[];
        return ListView.builder(
          itemCount: itens.length,
          itemBuilder: (_, i) => LinhaItem(itens[i]),
        );
      },
    );
  }
}"""

MESCLAR_INI = """class Item {
  final String id;        // UUID criado no aparelho
  final String nome;
  final bool comprado;
  final int alteradoEm;   // milissegundos; maior = mais recente
  final bool apagado;     // lápide: a remoção também viaja
  const Item(this.id, this.nome, {this.comprado = false, required this.alteradoEm, this.apagado = false});
  @override
  String toString() => apagado ? '$id:apagado' : '$id:$nome${comprado ? ' (ok)' : ''}';
}

// Junta a lista do aparelho com a do servidor, item por item.
// Para o mesmo id, vence a alteração mais recente; empate, vence o servidor.
// Devolve todos os itens (lápides inclusive), em ordem de id.
List<Item> mesclar(List<Item> local, List<Item> remoto) {
  return local; // assim o fermento do filho sumiu
}

// O que a tela mostra: sem lápides.
List<Item> visiveis(List<Item> itens) => [for (final i in itens) if (!i.apagado) i];
"""
MESCLAR_SOL = MESCLAR_INI.replace("""List<Item> mesclar(List<Item> local, List<Item> remoto) {
  return local; // assim o fermento do filho sumiu
}""", """List<Item> mesclar(List<Item> local, List<Item> remoto) {
  final porId = <String, Item>{for (final i in local) i.id: i};
  for (final r in remoto) {
    final l = porId[r.id];
    if (l == null || r.alteradoEm >= l.alteradoEm) porId[r.id] = r;
  }
  final ids = porId.keys.toList()..sort();
  return [for (final id in ids) porId[id]!];
}""")
MESCLAR_PREL, MESCLAR_INI, MESCLAR_SOL = _prel(MESCLAR_INI, MESCLAR_SOL, "// Junta a lista", fim="// O que a tela mostra")
_registrar("mesclar", MESCLAR_PREL, MESCLAR_INI)

MIGRAR_INI = """// Versão 1 guardava cada item assim: {'nome': 'Farinha', 'qtd': '2'} (quantidade em texto).
// Versão 2: {'nome': 'Farinha', 'quantidade': 2} (int; texto que não é número vira 1).
// Versão 3: acrescenta 'comprado': false.
// migrar recebe uma linha salva na versão `de` e devolve a linha na versão 3, sem mexer na original.
Map<String, Object?> migrar(Map<String, Object?> linha, int de) {
  if (de == 1) {
    return {'nome': linha['nome'], 'quantidade': int.parse(linha['qtd'] as String)};
  }
  if (de == 2) {
    linha['comprado'] = false;
    return linha;
  }
  return linha;
}
"""
MIGRAR_SOL = """Map<String, Object?> migrar(Map<String, Object?> linha, int de) {
  final l = {...linha};          // cópia: a linha original fica intacta
  if (de < 2) {                  // passo 1 → 2
    final q = int.tryParse('${l.remove('qtd') ?? ''}') ?? 1;
    l['quantidade'] = q;
  }
  if (de < 3) {                  // passo 2 → 3
    l['comprado'] = false;
  }
  return l;
}
"""

OFFLINE_INI = """class Alteracao {
  final String item;
  bool enviada;
  Alteracao(this.item, {this.enviada = false});
}

class ListaOffline extends StatefulWidget {
  const ListaOffline({super.key});
  @override
  State<ListaOffline> createState() => _ListaOfflineState();
}

class _ListaOfflineState extends State<ListaOffline> {
  final _fila = [Alteracao('Farinha comprada'), Alteracao('Fermento novo'), Alteracao('Ovos comprados')];
  late String _aviso;

  @override
  void initState() {
    super.initState();
    _aviso = '${_fila.length} alterações aguardando sinal';
  }

  void _sincronizar() {
    setState(() {
      for (final a in _fila) {
        a.enviada = true;
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Lista do mercado')),
      body: Column(children: [
        Text(_aviso),
        ListView.builder(
          itemCount: _fila.length,
          itemBuilder: (context, i) => ListTile(
            title: Text(_fila[i].item),
            subtitle: Text(_fila[i].enviada ? 'Enviada' : 'Aguardando sinal'),
          ),
        ),
        FilledButton(onPressed: _sincronizar, child: const Text('Sincronizar')),
      ]),
    );
  }
}
"""
OFFLINE_SOL = """class Alteracao {
  final String item;
  bool enviada;
  Alteracao(this.item, {this.enviada = false});
}

class ListaOffline extends StatefulWidget {
  const ListaOffline({super.key});
  @override
  State<ListaOffline> createState() => _ListaOfflineState();
}

class _ListaOfflineState extends State<ListaOffline> {
  final _fila = [Alteracao('Farinha comprada'), Alteracao('Fermento novo'), Alteracao('Ovos comprados')];

  void _sincronizar() {
    setState(() {
      for (final a in _fila) {
        a.enviada = true;
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    // O aviso é derivado da fila: calculado a cada build, nunca guardado à parte.
    final faltam = _fila.where((a) => !a.enviada).length;
    return Scaffold(
      appBar: AppBar(title: const Text('Lista do mercado')),
      body: Column(children: [
        Text(faltam == 0 ? 'Tudo enviado' : '$faltam alterações aguardando sinal'),
        Expanded(
          child: ListView.builder(
            itemCount: _fila.length,
            itemBuilder: (context, i) => ListTile(
              title: Text(_fila[i].item),
              subtitle: Text(_fila[i].enviada ? 'Enviada' : 'Aguardando sinal'),
            ),
          ),
        ),
        FilledButton(onPressed: _sincronizar, child: const Text('Sincronizar')),
      ]),
    );
  }
}
"""
OFFLINE_PREL, OFFLINE_INI, OFFLINE_SOL = _prel(OFFLINE_INI, OFFLINE_SOL, "class ListaOffline")
_registrar("offline", OFFLINE_PREL, OFFLINE_INI)

COD_FILA_APAGA = """Future<void> enviarFila() async {
  final pendentes = await banco.pendentes();
  for (final a in pendentes) {
    await banco.removerDaFila(a.id);
    await api.enviar(a);
  }
}"""

M.append(missao("m08b", 8, L("A lista que funciona sem internet", "The list that works offline"), "lurdes",
  L("No mercado da vila não pega sinal. A Dona Lurdes abre a lista de compras lá dentro e o app mostra \"Sem conexão\" no lugar da lista. Ela marca os itens no papel. Pior: o filho dela, de casa, tinha acrescentado \"fermento\" pelo celular dele, e quando ela voltou a ter sinal a lista dela sobrescreveu a do filho. O fermento sumiu. E na atualização da semana passada, quem tinha a versão de um ano atrás perdeu as quantidades. \"Esse app esquece mais que eu\", diz ela.",
    "There's no signal inside the village market. Dona Lurdes opens the shopping list there and the app shows \"No connection\" instead of the list. She ticks items on paper. Worse: her son, at home, had added \"yeast\" from his phone, and when she got signal back her list overwrote her son's. The yeast vanished. And in last week's update, anyone on the year-old version lost their quantities. \"This app forgets more than I do\", she says."),
  L("**Offline primeiro** inverte a ordem: o app **lê e grava no banco local** sempre, e a tela **observa o banco** (um Stream, como o `watch()` do drift, criado **uma vez** no State). A rede só **sincroniza** em segundo plano. Cada alteração vira um registro numa **fila de sincronização** (com id único), apagado só quando o servidor confirma. Quando dois aparelhos mudam a lista, há **conflito**: substituir a lista inteira é \"**última escrita vence**\" e perde dados; **mesclar por item** (id próprio, hora da alteração, remoções como **lápides**) preserva o trabalho dos dois. Recurso único (vaga, estoque) precisa do **servidor como juiz**. E o formato muda com o tempo: a migração é uma **cadeia de passos** (1→2→3), testada a partir de cada versão antiga. Por fim: o que está no aparelho pode ser alterado por quem o tem, então **regra de confiança mora no servidor**.",
    "**Offline first** flips the order: the app always **reads and writes the local database**, and the screen **watches the database** (a Stream, like drift's `watch()`, created **once** in the State). The network only **syncs** in the background. Each change becomes a record in a **sync queue** (with a unique id), deleted only when the server confirms. When two devices change the list, there's a **conflict**: replacing the whole list is \"**last write wins**\" and loses data; **merging per item** (own id, change time, deletions as **tombstones**) keeps both people's work. A single resource (a slot, stock) needs the **server as judge**. And the format changes over time: a migration is a **chain of steps** (1→2→3), tested from every old version. Finally: what's on the device can be changed by whoever holds it, so **trust rules live on the server**."),
  [termo(L("Fila de sincronização", "Sync queue"), L("Lista local de alterações ainda não confirmadas pelo servidor.", "A local list of changes the server hasn't confirmed yet.")),
   termo(L("Lápide", "Tombstone"), L("Marca de \"apagado\" que fica no registro para a remoção chegar aos outros aparelhos.", "A \"deleted\" mark kept on the record so the deletion reaches the other devices.")),
   termo(L("Cadeia de migração", "Migration chain"), L("Passos pequenos de uma versão para a seguinte, aplicados em sequência a partir da versão salva.", "Small steps from one version to the next, applied in sequence from the stored version."))],
  [ordenar(L("Ponha em ordem o que acontece quando a Dona Lurdes marca \"farinha\" como comprada dentro do mercado, sem sinal.", "Put in order what happens when Dona Lurdes ticks \"flour\" as bought inside the market, with no signal."),
     [L("O app grava comprado = true no banco local, com a hora da alteração", "The app writes bought = true in the local database, with the change time"),
      L("A tela, que observa o banco, mostra a farinha riscada na hora", "The screen, which watches the database, shows flour crossed out at once"),
      L("A alteração entra na fila de sincronização com um id único", "The change goes into the sync queue with a unique id"),
      L("O sinal volta e o app envia a fila ao servidor", "The signal returns and the app sends the queue to the server"),
      L("O servidor confirma e só então o item sai da fila", "The server confirms and only then the item leaves the queue")],
     L("Local primeiro (banco e tela), depois fila, depois rede, e a fila só esvazia com **confirmação**: se a conexão cair no meio do envio, nada se perde.", "Local first (database and screen), then queue, then network, and the queue only empties on **confirmation**: if the connection drops mid-send, nothing is lost."),
     [L("A tela depende da rede ou do banco?", "Does the screen depend on the network or the database?"), L("Apagar da fila antes da confirmação arrisca perder a alteração.", "Removing from the queue before confirmation risks losing the change.")]),
   linha(L("A lista pisca vazia toda vez que a Dona Lurdes abre o teclado para acrescentar um item, e o banco recebe uma consulta nova a cada redesenho. Qual linha causa isso?", "The list blinks empty every time Dona Lurdes opens the keyboard to add an item, and the database gets a new query on every rebuild. Which line causes it?"),
     COD_STREAM_BUILD, 5,
     L("`banco.observarItens()` é chamado **dentro do build**: cada redesenho (teclado, tema, setState do pai) cria um **Stream novo**, o StreamBuilder cancela a inscrição antiga, assina a nova e volta ao estado sem dados até a primeira emissão, daí a piscada. Crie o Stream **uma vez** no State: `late final _itens = banco.observarItens();` e passe `stream: _itens`.", "`banco.observarItens()` is called **inside build**: every rebuild (keyboard, theme, a parent's setState) creates a **new Stream**, the StreamBuilder cancels the old subscription, subscribes to the new one and goes back to having no data until the first emission, hence the blink. Create the Stream **once** in the State: `late final _itens = banco.observarItens();` and pass `stream: _itens`."),
     [L("Quantas vezes o build roda enquanto a tela está aberta?", "How many times does build run while the screen is open?"), L("Procure a chamada que cria o Stream.", "Find the call that creates the Stream.")],
     porques={7: L("Tratar snap.data nulo com lista vazia está certo; o problema é por que ele volta a ser nulo.", "Handling a null snap.data with an empty list is right; the problem is why it becomes null again."),
              8: L("ListView.builder está certo para listas longas.", "ListView.builder is right for long lists.")}),
   escolha(L("O app do Pipo sincroniza assim: ao voltar o sinal, envia a lista inteira do aparelho e o servidor substitui a dele. Por que o fermento do filho sumiu?", "Pipo's app syncs like this: when signal returns, it sends the device's whole list and the server replaces its own. Why did the son's yeast vanish?"),
     [(L("Última escrita vence: a lista da mãe, enviada depois, apagou a do filho", "Last write wins: the mother's list, sent later, erased the son's"), True, L("Isso: substituir o todo descarta tudo o que o outro aparelho fez.", "Right: replacing the whole thing discards everything the other device did.")),
      (L("Porque o servidor estava fora do ar quando o filho acrescentou o fermento pelo celular", "Because the server was down when the son added the yeast from his phone"), False, L("O filho tinha sinal em casa e o fermento chegou ao servidor.", "The son had signal at home and the yeast reached the server.")),
      (L("Porque o banco local da Dona Lurdes perdeu a migração da coluna de data", "Because Dona Lurdes's local database missed the date column migration"), False, L("A migração não tem relação: o problema é a estratégia de mesclagem.", "The migration is unrelated: the problem is the merge strategy."))],
     L("Enviar o **estado inteiro** e substituir é \"última escrita vence\" no nível da lista: quem sincroniza por último apaga o que o outro fez. Sincronize **alterações por item** e mescle.", "Sending the **whole state** and replacing it is \"last write wins\" at list level: whoever syncs last erases what the other did. Sync **per-item changes** and merge."),
     [L("O que o servidor faz com a lista que chega?", "What does the server do with the list that arrives?"), L("Substituir o todo apaga o que o filho fez.", "Replacing the whole thing erases what the son did.")]),
   dart(L("Escreva `mesclar`, a mesclagem por item: para cada id, vence a alteração mais recente (empate: servidor); itens que só existem de um lado ficam; lápides também são itens e vencem pela hora como qualquer alteração. Devolva em ordem de id.",
          "Write `mesclar`, the per-item merge: for each id, the most recent change wins (tie: the server); items that exist on only one side stay; tombstones are items too and win by time like any change. Return them in id order."),
     MESCLAR_INI,
     [teste(L("o fermento do filho fica", "the son's yeast stays"), "mesclar([Item('a', 'Farinha', alteradoEm: 1)], [Item('a', 'Farinha', alteradoEm: 1), Item('b', 'Fermento', alteradoEm: 5)])", "[a:Farinha, b:Fermento]"),
      teste(L("a marcação da mãe, mais nova, vence", "the mother's newer tick wins"), "mesclar([Item('a', 'Farinha', comprado: true, alteradoEm: 9)], [Item('a', 'Farinha', alteradoEm: 3)])", "[a:Farinha (ok)]"),
      teste(L("a edição do filho, mais nova, vence", "the son's newer edit wins"), "mesclar([Item('a', 'Farinha', comprado: true, alteradoEm: 2)], [Item('a', 'Farinha integral', alteradoEm: 7)])", "[a:Farinha integral]"),
      teste(L("a remoção viaja como lápide", "the deletion travels as a tombstone"), "visiveis(mesclar([Item('a', 'Farinha', alteradoEm: 2)], [Item('a', 'Farinha', alteradoEm: 6, apagado: true)]))", "[]"),
      teste(L("item criado offline fica", "an item created offline stays"), "mesclar([Item('c', 'Ovos', alteradoEm: 4)], [])", "[c:Ovos]"),
      teste(L("ordem por id", "ordered by id"), "mesclar([Item('z', 'Sal', alteradoEm: 1), Item('a', 'Pão', alteradoEm: 1)], [Item('m', 'Leite', alteradoEm: 1)])", "[a:Pão, m:Leite, z:Sal]"),
      teste(L("empate: vence o servidor", "tie: the server wins"), "mesclar([Item('a', 'Pão', alteradoEm: 5)], [Item('a', 'Pão francês', alteradoEm: 5)])", "[a:Pão francês]")],
     MESCLAR_SOL,
     L("Um **mapa por id** resolve: começa com os itens locais e, para cada item remoto, fica com ele se o id é novo ou se a hora dele é **maior ou igual** (empate vai para o servidor, que é a referência comum dos aparelhos). A **lápide** é só um item com `apagado: true`: ela vence pela hora e a tela a esconde. Na vida real, a hora do aparelho mente (relógio errado): servidores sérios usam um contador de versão por item ou relógios lógicos, mas a forma da mesclagem é esta.", "A **map by id** solves it: start with the local items and, for each remote item, keep it if the id is new or its time is **greater or equal** (ties go to the server, the devices' common reference). The **tombstone** is just an item with `apagado: true`: it wins by time and the screen hides it. In real life the device clock lies (wrong time): serious servers use a per-item version counter or logical clocks, but the shape of the merge is this."),
     [L("Indexe os itens por id: comece pelo lado do aparelho e deixe o servidor sobrescrever quando a alteração dele for mais nova.", "Index the items by id: start with the device side and let the server overwrite when its change is newer."), L("Lembre o empate (servidor vence), os itens que só existem de um lado e a ordem final por id. Lápide é um item como outro qualquer.", "Remember the tie (server wins), items that exist on only one side and the final order by id. A tombstone is an item like any other.")]),
   dart(L("A atualização que apagou as quantidades: quem pulou da versão 1 direto para a 3 nunca recebeu o passo 2→3, e um \"dois\" escrito por extenso derrubou o app. Reescreva `migrar` como uma cadeia de passos que roda a partir de qualquer versão, sem quebrar com dado torto e sem alterar a linha original.",
          "The update that wiped the quantities: anyone who jumped from version 1 straight to 3 never got the 2→3 step, and a \"two\" written out in words crashed the app. Rewrite `migrar` as a chain of steps that runs from any version, without crashing on bad data and without changing the original row."),
     MIGRAR_INI,
     [teste(L("da versão 1 chega à 3", "from version 1 reaches 3"), "migrar({'nome': 'Farinha', 'qtd': '2'}, 1)", "{nome: Farinha, quantidade: 2, comprado: false}"),
      teste(L("quantidade por extenso vira 1", "a quantity in words becomes 1"), "migrar({'nome': 'Ovos', 'qtd': 'dois'}, 1)", "{nome: Ovos, quantidade: 1, comprado: false}"),
      teste(L("sem quantidade vira 1", "no quantity becomes 1"), "migrar({'nome': 'Sal'}, 1)", "{nome: Sal, quantidade: 1, comprado: false}"),
      teste(L("da versão 2 só acrescenta comprado", "from version 2 only adds comprado"), "migrar({'nome': 'Pão', 'quantidade': 6}, 2)", "{nome: Pão, quantidade: 6, comprado: false}"),
      teste(L("na versão 3 não muda nada", "on version 3 nothing changes"), "migrar({'nome': 'Leite', 'quantidade': 1, 'comprado': true}, 3)", "{nome: Leite, quantidade: 1, comprado: true}"),
      teste(L("a linha original fica intacta", "the original row stays intact"), "(() { final l = <String, Object?>{'nome': 'Pão', 'quantidade': 6}; migrar(l, 2); return l; })()", "{nome: Pão, quantidade: 6}")],
     MIGRAR_SOL,
     L("Migração boa é uma **escada**: um `if (de < 2)` para o passo 1→2, um `if (de < 3)` para o 2→3, e quem vem da 1 sobe os dois degraus. Escrever \"de 1 para 3\" à parte esquece casos e duplica regras a cada versão. **int.tryParse** com valor padrão aguenta o dado que o mundo real escreveu, e **copiar** antes de mexer evita estragar quem chamou. É exatamente isso que um teste de migração confere: uma linha de **cada versão antiga** chega certa à atual. No drift, a mesma escada fica em `onUpgrade` (ou nos `stepByStep` gerados pelo `drift_dev make-migrations`), com testes que abrem um banco de cada versão.", "A good migration is a **staircase**: one `if (de < 2)` for step 1→2, one `if (de < 3)` for 2→3, and anyone coming from 1 climbs both steps. Writing \"from 1 to 3\" separately misses cases and duplicates rules with every version. **int.tryParse** with a default copes with the data the real world wrote, and **copying** before changing avoids spoiling the caller's map. That is exactly what a migration test checks: a row from **every old version** arrives correct at the current one. In drift, the same staircase lives in `onUpgrade` (or the `stepByStep` generated by `drift_dev make-migrations`), with tests that open a database from each version."),
     [L("Escada: cada degrau leva da versão N para a N+1, e quem vem de longe sobe todos, sem return no meio.", "Staircase: each step goes from version N to N+1, and whoever comes from far away climbs them all, with no return in between."), L("Trabalhe numa cópia do mapa, e converta a quantidade de um jeito que não lance exceção com texto torto: com um valor padrão.", "Work on a copy of the map, and convert the quantity in a way that doesn't throw on bad text: with a default value.")]),
   tela(L("A tela da fila do mercado: depois de tocar em Sincronizar, os itens viram \"Enviada\", mas o aviso de cima continua dizendo \"3 alterações aguardando sinal\"; e a lista não rola. Faça o aviso dizer a verdade (\"Tudo enviado\" quando nada falta) e a lista caber na tela. O jogo vai tocar em Sincronizar antes de conferir.",
          "The market queue screen: after tapping Sincronizar, the items turn \"Enviada\", but the notice on top still says \"3 alterações aguardando sinal\"; and the list doesn't scroll. Make the notice tell the truth (\"Tudo enviado\" when nothing is left) and the list fit on screen. The game will tap Sincronizar before checking."),
     OFFLINE_INI, "ListaOffline",
     [{"tipo": "textos", "textos": ["Tudo enviado"]},
      {"tipo": "nao_existe", "filtro": {"w": "Text", "data": "Aguardando sinal"}, "rotulo": L("Nenhum item continua \"Aguardando sinal\" depois de sincronizar.", "No item is still \"Aguardando sinal\" after syncing.")},
      {"tipo": "rola"},
      {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 2}],
     OFFLINE_SOL,
     L("O aviso é **estado derivado**: ele sai da fila. Guardar uma cópia no `initState` congela o número do primeiro quadro, e o `setState` redesenha a tela com o texto velho. Calcule no **build** a partir da fonte (no app de verdade, a fila vem do banco por um Stream) e a tela não tem como mentir. E a lista dentro da Column precisa de **Expanded**: sem limite de altura, o ListView não sabe até onde ir.",
       "The notice is **derived state**: it comes from the queue. Keeping a copy in `initState` freezes the first frame's number, and `setState` redraws the screen with the old text. Compute it in **build** from the source (in a real app, the queue comes from the database through a Stream) and the screen can't lie. And the list inside the Column needs **Expanded**: with no height limit, the ListView doesn't know where to stop."),
     [L("O setState já roda. O que no build ainda mostra o número antigo?", "setState already runs. What in build still shows the old number?"), L("Tudo o que se calcula a partir da fila deve ser calculado de novo a cada desenho; e lista dentro de Column precisa receber um limite de altura.", "Everything computed from the queue should be recomputed on every draw; and a list inside a Column needs a height limit.")],
     proibe=[regra_codigo(r"late String _aviso", "Sem guardar o aviso num campo à parte.", "Without keeping the notice in a separate field.")],
     toques=["Sincronizar"]),
   multipla(L("Para mesclar a lista sem perder o trabalho de ninguém, o que cada item precisa ter?", "To merge the list without losing anyone's work, what does each item need?"),
     [(L("Um id único gerado no aparelho (por exemplo um UUID)", "A unique id generated on the device (for example a UUID)"), True),
      (L("A data e hora da última alteração daquele item", "The date and time of that item's last change"), True),
      (L("Uma marca de apagado em vez de sumir da tabela", "A deleted mark instead of disappearing from the table"), True),
      (L("A posição na lista como identificador", "Its position in the list as the identifier"), False),
      (L("O nome do item como chave única", "The item's name as the unique key"), False)],
     L("Com **id próprio**, dois aparelhos criam itens sem colidir; com **hora de alteração** por item, a mesclagem decide item a item; com **lápide**, a remoção também viaja. Posição muda quando alguém insere, e nome repete (\"pão\" duas vezes).", "With **its own id**, two devices create items without colliding; with a per-item **change time**, the merge decides item by item; with a **tombstone**, deletion travels too. Position changes when someone inserts, and names repeat (\"bread\" twice)."),
     [L("O que identifica um item para sempre, mesmo se a lista mudar?", "What identifies an item forever, even if the list changes?"), L("Se o item some da tabela, como o outro aparelho fica sabendo?", "If the item disappears from the table, how does the other device find out?")]),
   escolha(L("O app da padaria guarda no banco local o campo `desconto_funcionario = true` e, se estiver true, manda o pedido com 20% de desconto. O que está errado?", "The bakery app stores `desconto_funcionario = true` in the local database and, if true, sends the order with a 20% discount. What is wrong?"),
     [(L("Quem tem o aparelho pode editar o banco e se dar o desconto; o servidor decide", "Whoever holds the device can edit the database for the discount; the server decides"), True, L("Isso: dado local é do aparelho, não é prova de nada.", "Right: local data belongs to the device and proves nothing.")),
      (L("O SQLite não guarda bool, então o valor vira texto e o desconto nunca é aplicado", "SQLite has no bool type, so the value becomes text and the discount is never applied"), False, L("Drift guarda bool como inteiro 0/1 e lê de volta sem problema.", "Drift stores bools as integers 0/1 and reads them back fine.")),
      (L("O desconto devia ficar no shared_preferences, que o sistema protege melhor", "The discount should be in shared_preferences, which the system protects better"), False, L("Preferências são ainda mais fáceis de editar.", "Preferences are even easier to edit."))],
     L("Banco local, preferências e até o código do app estão **nas mãos de quem tem o aparelho** (root, backup, app modificado). Preço, desconto e permissão são decididos **no servidor**; o local serve para experiência, não para confiança.", "Local database, preferences and even the app's code are **in the hands of whoever holds the device** (root, backups, modified apps). Price, discount and permission are decided **on the server**; local data is for experience, not trust."),
     [L("Quem controla o arquivo do banco no celular?", "Who controls the database file on the phone?"), L("Regra de dinheiro não pode depender do aparelho.", "Money rules can't depend on the device.")])],
  escolha(L("Caso novo: o app de agendamento do posto funciona offline. Dois agentes, sem sinal, marcam pessoas diferentes para o mesmo horário das 9h com a única médica. Qual estratégia é honesta?", "New case: the health post booking app works offline. Two workers, with no signal, book different people into the same 9am slot with the only doctor. Which strategy is honest?"),
     [(L("Mesclar por item, como na lista de compras: vence a marcação mais recente", "Merge per item, as with the shopping list: the most recent booking wins"), False, L("Uma pessoa perde a consulta sem saber.", "One person loses the appointment without knowing.")),
      (L("Manter as duas marcações, porque mesclar nunca deve perder dados", "Keep both bookings, because merging must never lose data"), False, L("Mesclar aqui cria uma agenda impossível.", "Merging here creates an impossible schedule.")),
      (L("Deixar pendente e o servidor confirmar ou recusar, avisando quem perdeu", "Leave it pending; the server confirms or refuses and tells whoever lost"), True, L("Isso: recurso único exige um juiz central e aviso claro.", "Right: a single resource needs a central judge and a clear notice."))],
     L("Nem todo dado se mescla. Lista de compras aceita mesclar; **recurso único** (vaga, estoque, assento) precisa do **servidor como juiz**: offline, o app registra como **pendente**, e quem perde a disputa é **avisado** com alternativa.", "Not all data merges. A shopping list accepts merging; a **single resource** (slot, stock, seat) needs the **server as judge**: offline, the app records it as **pending**, and whoever loses the race is **told**, with an alternative."),
     [L("Duas pessoas podem ocupar a mesma vaga?", "Can two people take the same slot?"), L("Quem decide de verdade é o servidor, e alguém precisa ser avisado.", "The server truly decides, and someone must be told.")]),
  L("**Offline primeiro**: a tela observa o banco (Stream criado uma vez), alterações vão para uma **fila** confirmada pelo servidor, conflito se resolve **por item com lápides** (ou pelo servidor, se o recurso é único), migração é uma **escada testada** e **regra de confiança mora no servidor**.", "**Offline first**: the screen watches the database (a Stream created once), changes go to a **queue** confirmed by the server, conflicts are resolved **per item with tombstones** (or by the server, if the resource is unique), a migration is a **tested staircase** and **trust rules live on the server**."),
  [escolha(L("O filho apagou \"sal\" da lista em casa. Quando a Dona Lurdes sincroniza, o sal volta, vindo do celular dela. O app do Pipo apaga a linha da tabela na hora. Por quê?", "The son deleted \"salt\" from the list at home. When Dona Lurdes syncs, the salt comes back, from her phone. Pipo's app deletes the row from the table at once. Why?"),
     [(L("Sem lápide, a mesclagem vê o sal só do lado da mãe e o mantém como item novo", "With no tombstone, the merge sees the salt only on the mother's side and keeps it as new"), True, L("Isso: a remoção precisa viajar como um registro com apagado = true e a hora dela.", "Right: the deletion must travel as a record with deleted = true and its time.")),
      (L("O relógio do filho estava atrasado, e a remoção perdeu pela hora da alteração", "The son's clock was behind, and the deletion lost on the change time"), False, L("Sem registro da remoção não há hora para comparar: o item simplesmente sumiu de um lado.", "With no record of the deletion there is no time to compare: the item just vanished from one side.")),
      (L("O servidor desfez a remoção porque a lista pertence à conta da mãe", "The server undid the deletion because the list belongs to the mother's account"), False, L("A mesclagem não olha dono; olha os registros que existem de cada lado.", "The merge doesn't look at owners; it looks at the records on each side."))],
     L("Apagar a linha **apaga a notícia** da remoção. Para a mesclagem, um item que existe de um lado e não do outro é **item novo**. A **lápide** (apagado = true, com hora) faz a remoção vencer como qualquer alteração; depois de todos os aparelhos sincronizarem, ela pode ser limpa.", "Deleting the row **deletes the news** of the deletion. To the merge, an item that exists on one side and not the other is a **new item**. The **tombstone** (deleted = true, with a time) lets the deletion win like any change; once every device has synced, it can be cleaned up."),
     [L("Como o celular da mãe fica sabendo que o sal foi apagado?", "How does the mother's phone learn that the salt was deleted?"), L("Lembre o que a sua mesclagem faz com itens que só existem de um lado.", "Remember what your merge does with items that exist on only one side.")]),
   linha(L("A conexão caiu no meio da sincronização e duas alterações sumiram para sempre: o servidor nunca as recebeu e a fila já estava vazia. Qual linha causa isso?", "The connection dropped mid-sync and two changes vanished for good: the server never got them and the queue was already empty. Which line causes it?"),
     COD_FILA_APAGA, 4,
     L("A alteração sai da fila **antes** de o servidor confirmar. Se o envio falha, ninguém mais lembra dela. A ordem certa é enviar, receber a confirmação e só então remover; o medo de mandar duas vezes se resolve com **chave de idempotência**, assunto do próximo mundo.", "The change leaves the queue **before** the server confirms. If sending fails, nobody remembers it anymore. The right order is send, get confirmation and only then remove; the fear of sending twice is solved with an **idempotency key**, the next world's topic."),
     [L("Em que momento a alteração deixa de existir no aparelho?", "At what moment does the change stop existing on the device?"), L("Compare a ordem das duas linhas dentro do for.", "Compare the order of the two lines inside the for.")],
     porques={5: L("Enviar uma por vez, em ordem, está certo; o problema é o que acontece antes.", "Sending one at a time, in order, is right; the problem is what happens before it."),
              2: L("Ler os pendentes do banco está certo: a fila vive no banco.", "Reading the pending items from the database is right: the queue lives in the database.")})],
  resumo=L("A lista some no mercado sem sinal, a sincronização apaga o fermento do filho e a atualização perde quantidades.", "The list vanishes in the market with no signal, syncing erases the son's yeast and the update loses quantities.")))

# ======================= Mundo 9 · Network =======================
COD_ONIBUS = """import 'dart:convert';
import 'package:http/http.dart' as http;

// Exceção do próprio app: HttpException é do dart:io e não existe na web.
class ApiException implements Exception {
  final int status;
  const ApiException(this.status);
  @override
  String toString() => 'ApiException: HTTP $status';
}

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

Future<List<Horario>> buscarHorarios(http.Client cliente, String linha) async {
  final url = Uri.https('api.kora.app', '/onibus/$linha', {'dia': 'hoje'});
  final r = await cliente.get(url);
  if (r.statusCode != 200) throw ApiException(r.statusCode);
  final lista = jsonDecode(r.body) as List<Object?>;
  return [for (final j in lista) Horario.fromJson(j as Map<String, Object?>)];
}"""

COD_FUTURE_BUILD = """class _OnibusState extends State<Onibus> {
  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<Horario>>(
      future: buscarHorarios(cliente, '110'),
      builder: (context, snap) {
        if (!snap.hasData) return const CircularProgressIndicator();
        return ListaHorarios(snap.data!);
      },
    );
  }
}"""

HORARIOS_INI = """import 'dart:convert';

class ApiException implements Exception {
  final int status;
  const ApiException(this.status);
  @override
  String toString() => 'ApiException: HTTP $status';
}

class Horario {
  final String linha;
  final DateTime saida;
  const Horario(this.linha, this.saida);
  @override
  String toString() => '$linha ${saida.hour}:${saida.minute.toString().padLeft(2, '0')}';
}

// Recebe o status e o corpo da resposta da prefeitura e devolve os horários.
// Status fora de 200..299 → ApiException. Item torto → FormatException. Campos a mais: ignore.
List<Horario> lerHorarios(int status, String corpo) {
  final lista = jsonDecode(corpo) as List;
  return [for (final j in lista) Horario(j['linha'], DateTime.parse(j['saida']))];
}

// Usado pelos testes: mostra o resultado ou o tipo do erro.
String resultado(Object? Function() f) {
  try {
    return '${f()}';
  } on ApiException catch (e) {
    return '$e';
  } on FormatException {
    return 'FormatException';
  } catch (e) {
    return 'outro erro';
  }
}
"""
HORARIOS_SOL = HORARIOS_INI.replace("""List<Horario> lerHorarios(int status, String corpo) {
  final lista = jsonDecode(corpo) as List;
  return [for (final j in lista) Horario(j['linha'], DateTime.parse(j['saida']))];
}""", """List<Horario> lerHorarios(int status, String corpo) {
  if (status < 200 || status > 299) throw ApiException(status);
  final dados = jsonDecode(corpo);
  if (dados is! List) throw const FormatException('Esperava uma lista de horários');
  return [
    for (final j in dados)
      switch (j) {
        {'linha': String l, 'saida': String s} => Horario(l, DateTime.parse(s)),
        _ => throw FormatException('Horário inválido: $j'),
      }
  ];
}""")
HORARIOS_PREL, HORARIOS_INI, HORARIOS_SOL = _prel(HORARIOS_INI, HORARIOS_SOL, "// Recebe o status", fim="// Usado pelos testes")
_registrar("horarios", HORARIOS_PREL, HORARIOS_INI)

PAGINAS_INI = """class Pagina {
  final List<String> itens;
  final String? proxima;   // cursor da próxima página; null = acabou
  const Pagina(this.itens, this.proxima);
}

abstract interface class ApiEstoque {
  Future<Pagina> pagina(String? cursor);
}

// Servidor falso para os testes.
class ApiFalsa implements ApiEstoque {
  final Map<String, Pagina> paginas;   // a primeira página fica na chave 'inicio'
  int chamadas = 0;
  ApiFalsa(this.paginas);
  @override
  Future<Pagina> pagina(String? cursor) async {
    chamadas++;
    if (chamadas > 200) throw StateError('o servidor cansou');
    return paginas[cursor ?? 'inicio']!;
  }
}

// Junta todas as páginas do estoque da farmácia, na ordem.
// Se passar de maxPaginas, o servidor está em laço: lance StateError.
Future<List<String>> todoEstoque(ApiEstoque api, {int maxPaginas = 50}) async {
  final todos = <String>[];
  var p = await api.pagina(null);
  while (p.proxima != null) {
    todos.addAll(p.itens);
    p = await api.pagina(p.proxima);
  }
  return todos;
}
"""
PAGINAS_SOL = PAGINAS_INI.replace("""  final todos = <String>[];
  var p = await api.pagina(null);
  while (p.proxima != null) {
    todos.addAll(p.itens);
    p = await api.pagina(p.proxima);
  }
  return todos;""", """  final todos = <String>[];
  String? cursor;
  for (var n = 0; n < maxPaginas; n++) {
    final p = await api.pagina(cursor);
    todos.addAll(p.itens);
    cursor = p.proxima;
    if (cursor == null) return todos;
  }
  throw StateError('A paginação passou de $maxPaginas páginas');""")
PAGINAS_PREL, PAGINAS_INI, PAGINAS_SOL = _prel(PAGINAS_INI, PAGINAS_SOL, "// Junta todas as páginas")
_registrar("paginas", PAGINAS_PREL, PAGINAS_INI)

TRES_PAGINAS = "ApiFalsa({'inicio': const Pagina(['dipirona', 'soro'], 'p2'), 'p2': const Pagina(['gaze'], 'p3'), 'p3': const Pagina(['pomada'], null)})"

COD_FUTURE_ERRO = """class _OnibusState extends State<Onibus> {
  late final Future<List<Horario>> _horarios = buscarHorarios(cliente, '110');

  @override
  Widget build(BuildContext context) {
    return FutureBuilder<List<Horario>>(
      future: _horarios,
      builder: (context, snap) {
        if (!snap.hasData) return const CircularProgressIndicator();
        return ListaHorarios(snap.data!);
      },
    );
  }
}"""

M.append(missao("m09a", 9, L("Os horários do ônibus 110", "The number 110 bus times"), "pipo",
  L("O Pipo fez a tela de horários do ônibus 110 consumindo a API da prefeitura de Kora. Na mesa dele funciona. No ponto de ônibus, a Dona Lurdes vê uma bolinha girando para sempre quando a rede está ruim, uma tela branca quando a API sai do ar e, toda vez que ela gira o celular, o app faz outra requisição. Na farmácia, a busca de estoque mostra só os 20 primeiros remédios. A Koala sentou com ele para seguir o caminho do dado, do servidor até a tela.",
    "Pipo built the number 110 bus times screen using the Kora council's API. On his desk it works. At the bus stop, Dona Lurdes sees a spinner forever when the network is bad, a white screen when the API goes down and, every time she rotates her phone, the app makes another request. At the pharmacy, the stock search shows only the first 20 medicines. Koala sat down with him to follow the data's path, from the server to the screen."),
  L("Uma chamada de rede tem etapas e cada uma pode falhar. Monte a URL com **Uri.https** (escapa os parâmetros). O **http** devolve uma **Response**: confira o **statusCode** antes de ler o corpo, porque 404, 500 e 503 também chegam como resposta; para sinalizar erro, crie uma **exceção sua** (`ApiException`), já que `HttpException` vem do `dart:io` e não existe na web. **jsonDecode** devolve `Object?`: converta para tipos seus com **fromJson**; no Dart 3, um **switch com padrão de mapa** confere chaves e tipos de uma vez e falha com clareza. Com dezenas de modelos, **json_serializable** (ou **freezed**, que também gera `copyWith`, `==` e uniões) escreve esse código por você com **build_runner**. Listas grandes vêm em **páginas**: siga o **cursor** até ele acabar. Na tela, o **Future** de um **FutureBuilder** é criado **uma vez** (initState) e há **quatro estados**: carregando, erro, vazio e dados.",
    "A network call has stages and each can fail. Build the URL with **Uri.https** (it escapes the parameters). **http** returns a **Response**: check **statusCode** before reading the body, because 404, 500 and 503 arrive as responses too; to signal an error, create **your own exception** (`ApiException`), since `HttpException` comes from `dart:io` and doesn't exist on the web. **jsonDecode** returns `Object?`: turn it into your own types with **fromJson**; in Dart 3, a **switch with a map pattern** checks keys and types at once and fails clearly. With dozens of models, **json_serializable** (or **freezed**, which also generates `copyWith`, `==` and unions) writes that code for you with **build_runner**. Big lists come in **pages**: follow the **cursor** until it runs out. On screen, a **FutureBuilder**'s **Future** is created **once** (initState) and there are **four states**: loading, error, empty and data."),
  [termo(L("statusCode", "statusCode"), L("Número da resposta HTTP: 2xx sucesso, 4xx erro do pedido, 5xx erro do servidor.", "The HTTP response number: 2xx success, 4xx request error, 5xx server error.")),
   termo(L("Padrão de mapa", "Map pattern"), L("No Dart 3, `{'chave': String x}` confere a chave e o tipo e já extrai o valor.", "In Dart 3, `{'key': String x}` checks the key and type and extracts the value.")),
   termo(L("Cursor de paginação", "Pagination cursor"), L("Marcador que o servidor devolve para pedir a próxima página; null quando acabou.", "A marker the server returns to ask for the next page; null when it's over."))],
  [escolha(L("A API respondeu 503 (servidor fora). O que este código faz?", "The API answered 503 (server down). What does this code do?"),
     [(L("Lança ApiException(503) antes de tentar ler o corpo como JSON", "Throws ApiException(503) before trying to read the body as JSON"), True, L("Isso: o if do statusCode barra a resposta de erro.", "Right: the statusCode check stops the error response.")),
      (L("O cliente http lança uma exceção sozinho, porque 503 não é sucesso", "The http client throws an exception on its own, because 503 isn't success"), False, L("O pacote http não lança por status: 503 chega como Response normal.", "The http package doesn't throw on status: 503 arrives as a normal Response.")),
      (L("Devolve uma lista vazia, porque o corpo do 503 não traz horários", "Returns an empty list, because the 503 body has no bus times"), False, L("O código nunca chega ao jsonDecode com status diferente de 200.", "The code never reaches jsonDecode with a status other than 200."))],
     L("O pacote **http** só lança erro quando **não há resposta** (sem rede, DNS): um `ClientException`. Um **503** é uma resposta: quem decide que é erro é o seu **if (r.statusCode != 200)**. Sem esse if, o app tentaria decodificar uma página de erro como JSON.", "The **http** package only throws when there is **no response** (no network, DNS): a `ClientException`. A **503** is a response: your **if (r.statusCode != 200)** decides it is an error. Without that if, the app would try to decode an error page as JSON."),
     [L("O cliente lança exceção por causa do número do status?", "Does the client throw because of the status number?"), L("Veja o que vem logo depois do await.", "See what comes right after the await.")],
     contexto=codigo(COD_ONIBUS, L("Buscando os horários", "Fetching the times"), "onibus_api.dart")),
   escolha(L("A prefeitura mudou a API e agora manda `{\"linha\": 110, \"saida\": \"...\"}`, com a linha como número. O que o fromJson com switch faz?", "The council changed the API and now sends `{\"linha\": 110, \"saida\": \"...\"}`, with the line as a number. What does the switch-based fromJson do?"),
     [(L("Converte 110 para \"110\" automaticamente e segue normal", "Converts 110 to \"110\" automatically and carries on"), False, L("Dart não converte tipos sozinho; o padrão exige String.", "Dart doesn't convert types on its own; the pattern requires a String.")),
      (L("Cai no ramo _ e lança FormatException com o JSON recebido", "Falls into the _ branch and throws a FormatException with the JSON received"), True, L("Isso: o padrão {'linha': String l} não casa com um int.", "Right: the pattern {'linha': String l} doesn't match an int.")),
      (L("Cria o Horario com linha nula, porque a chave existe mas o tipo não bate", "Creates the Horario with a null line, because the key exists but the type doesn't match"), False, L("O campo é String não anulável; o padrão simplesmente não casa.", "The field is a non-nullable String; the pattern just doesn't match."))],
     L("O padrão de mapa confere **chave e tipo**. 110 é int, não String: nenhum caso casa, e o **_** lança **FormatException** com o JSON recebido. Falhar alto e cedo é melhor que gravar um horário torto.", "The map pattern checks **key and type**. 110 is an int, not a String: no case matches, and **_** throws a **FormatException** with the JSON received. Failing loudly and early beats storing a crooked time."),
     [L("O padrão diz String l. O que chegou?", "The pattern says String l. What arrived?"), L("Quando nenhum caso casa, qual ramo roda?", "When no case matches, which branch runs?")],
     contexto=codigo(COD_ONIBUS, L("Buscando os horários", "Fetching the times"), "onibus_api.dart")),
   dart(L("Escreva `lerHorarios`: status fora de 2xx vira `ApiException`; corpo que não é lista ou item sem `linha` e `saida` em texto vira `FormatException`; campos a mais são ignorados. Use padrões do Dart 3 em vez de `j['linha']` solto.",
          "Write `lerHorarios`: a status outside 2xx becomes an `ApiException`; a body that isn't a list or an item without text `linha` and `saida` becomes a `FormatException`; extra fields are ignored. Use Dart 3 patterns instead of a loose `j['linha']`."),
     HORARIOS_INI,
     [teste(L("dois horários", "two times"), "resultado(() => lerHorarios(200, '[{\"linha\": \"110\", \"saida\": \"2026-12-24T07:30:00\"}, {\"linha\": \"110\", \"saida\": \"2026-12-24T08:05:00\"}]'))", "[110 7:30, 110 8:05]"),
      teste(L("servidor fora", "server down"), "resultado(() => lerHorarios(503, '<html>Manutenção</html>'))", "ApiException: HTTP 503"),
      teste(L("linha como número", "line as a number"), "resultado(() => lerHorarios(200, '[{\"linha\": 110, \"saida\": \"2026-12-24T07:30:00\"}]'))", "FormatException"),
      teste(L("campo a mais é ignorado", "an extra field is ignored"), "resultado(() => lerHorarios(200, '[{\"linha\": \"110\", \"saida\": \"2026-12-24T09:00:00\", \"motorista\": \"Zé\"}]'))", "[110 9:00]"),
      teste(L("feriado sem ônibus", "a holiday with no buses"), "resultado(() => lerHorarios(200, '[]'))", "[]"),
      teste(L("erro disfarçado de 200", "an error disguised as 200"), "resultado(() => lerHorarios(200, '{\"erro\": \"linha suspensa\"}'))", "FormatException"),
      teste(L("201 também é sucesso", "201 is success too"), "resultado(() => lerHorarios(201, '[]'))", "[]")],
     HORARIOS_SOL,
     L("Três barreiras, na ordem em que o dado chega: **status** (2xx ou ApiException, antes de tocar no corpo), **forma** (`dados is! List`: há APIs que respondem 200 com um objeto de erro) e **cada item** (o padrão `{'linha': String l, 'saida': String s}` casa só com o tipo certo e ignora campos a mais). `j['linha']` solto passaria um int para um campo String e quebraria longe dali, com uma mensagem que ninguém entende. Com 40 modelos, o **json_serializable** gera esse fromJson, mas a ideia é a mesma: o tipo errado falha **na fronteira**.", "Three barriers, in the order the data arrives: **status** (2xx or ApiException, before touching the body), **shape** (`dados is! List`: some APIs answer 200 with an error object) and **each item** (the pattern `{'linha': String l, 'saida': String s}` only matches the right types and ignores extra fields). A loose `j['linha']` would pass an int into a String field and break far away, with a message nobody understands. With 40 models, **json_serializable** generates this fromJson, but the idea is the same: the wrong type fails **at the border**."),
     [L("Três barreiras, na ordem em que o dado chega: o status, a forma do corpo e cada item.", "Three barriers, in the order the data arrives: the status, the shape of the body and each item."), L("Um padrão de mapa só casa quando a chave existe e o tipo bate; o ramo que sobra é o lugar de lançar o erro de formato.", "A map pattern only matches when the key exists and the type fits; the leftover branch is where you throw the format error.")],
     exige=[regra_codigo(r"'linha'\s*:\s*String", "Usa um padrão de mapa ({'linha': String ...}).", "Uses a map pattern ({'linha': String ...}).")],
     proibe=[regra_codigo(r"\[\s*'linha'\s*\]", "Sem ler j['linha'] solto.", "Without reading a loose j['linha'].")]),
   dart(L("A busca da farmácia mostra só 20 remédios porque a API devolve páginas. Escreva `todoEstoque`: siga o cursor até ele ser null, sem perder a última página, e, se o servidor entrar em laço e passar de `maxPaginas`, lance `StateError`.",
          "The pharmacy search shows only 20 medicines because the API returns pages. Write `todoEstoque`: follow the cursor until it is null, without losing the last page, and, if the server loops and goes past `maxPaginas`, throw a `StateError`."),
     PAGINAS_INI,
     [teste(L("três páginas, na ordem", "three pages, in order"), f"await todoEstoque({TRES_PAGINAS})", "[dipirona, soro, gaze, pomada]"),
      teste(L("uma página só", "a single page"), "await todoEstoque(ApiFalsa({'inicio': const Pagina(['soro'], null)}))", "[soro]"),
      teste(L("estoque vazio", "empty stock"), "await todoEstoque(ApiFalsa({'inicio': const Pagina([], null)}))", "[]"),
      teste(L("não pede página depois do fim", "doesn't ask for a page after the end"), f"await (() async {{ final api = {TRES_PAGINAS}; await todoEstoque(api); return api.chamadas; }})()", "3"),
      teste(L("servidor em laço vira StateError", "a looping server becomes a StateError"), "await (() async { try { await todoEstoque(ApiFalsa({'inicio': const Pagina(['a'], 'x'), 'x': const Pagina(['b'], 'x')}), maxPaginas: 5); return 'terminou'; } on StateError { return 'StateError'; } })()", "StateError")],
     PAGINAS_SOL,
     L("O erro clássico é o `while (p.proxima != null)` que soma a página **antes** de olhar o cursor e por isso **esquece a última**. Somar sempre e só então decidir resolve. O limite de páginas é cinto de segurança: servidor com defeito que repete o cursor não pode prender o app num laço. Na tela, não junte tudo de uma vez: carregue a próxima página quando a pessoa chega perto do fim (ListView.builder), e prefira **cursor** a **offset**, que duplica ou pula itens quando alguém insere um remédio no meio.", "The classic mistake is the `while (p.proxima != null)` that adds the page **before** looking at the cursor and so **forgets the last one**. Always adding and only then deciding fixes it. The page limit is a seat belt: a buggy server repeating the cursor mustn't trap the app in a loop. On screen, don't gather everything at once: load the next page when the person nears the end (ListView.builder), and prefer a **cursor** to an **offset**, which duplicates or skips items when someone inserts a medicine in the middle."),
     [L("O defeito é olhar o cursor antes de guardar a página. Guarde sempre e só depois decida se continua.", "The bug is looking at the cursor before keeping the page. Always keep it, then decide whether to go on."), L("Conte as voltas: um laço com limite fixo resolve o servidor em laço, e o erro fica depois do laço.", "Count the turns: a loop with a fixed limit handles the looping server, and the error goes after the loop.")]),
   linha(L("Cada vez que a Dona Lurdes gira o celular, o app chama a API de novo. Qual linha causa isso?", "Every time Dona Lurdes rotates her phone, the app calls the API again. Which line causes it?"),
     COD_FUTURE_BUILD, 5,
     L("O Future é criado **dentro do build**: girar a tela, abrir o teclado ou qualquer setState redesenha, cria um **Future novo** e o FutureBuilder recomeça a requisição. Crie no **initState** (`_horarios = buscarHorarios(cliente, '110');`) e passe o campo.", "The Future is created **inside build**: rotating, opening the keyboard or any setState rebuilds, creates a **new Future** and the FutureBuilder restarts the request. Create it in **initState** (`_horarios = buscarHorarios(cliente, '110');`) and pass the field."),
     [L("Quantas vezes o build roda na vida de uma tela?", "How many times does build run in a screen's life?"), L("Procure onde buscarHorarios é chamado.", "Find where buscarHorarios is called.")],
     porques={7: L("Essa linha trata o carregamento (de um jeito incompleto: um erro também deixa hasData falso para sempre), mas não cria requisições.", "This line handles loading (incompletely: an error also leaves hasData false forever), but creates no requests.")}),
   lab(L("Deixe a tela dos horários honesta nos quatro casos: resposta ok, rede lenta, servidor fora e dia sem ônibus.", "Make the bus times screen honest in all four cases: ok answer, slow network, server down and a day with no buses."),
     "rede", ["carregando", "erro", "limite", "vazio"], {"carregando": False, "erro": "ignora", "limite": "sem", "vazio": False},
     ["trata_carregando", "trata_erro", "trata_lenta", "trata_vazio"], {"carregando": True, "erro": "amigavel", "limite": "dez", "vazio": True},
     L("Quatro estados, quatro respostas: **indicador** enquanto espera, **timeout de 10 s** para a rede lenta virar erro, **mensagem clara com Tentar de novo** no erro e **estado vazio** que explica o feriado. A exceção crua assusta e não diz o que fazer.", "Four states, four answers: an **indicator** while waiting, a **10 s timeout** so a slow network becomes an error, a **clear message with Try again** on error and an **empty state** explaining the holiday. The raw exception scares and doesn't say what to do."),
     [L("Olhe as quatro prévias lado a lado; cada uma pede um ajuste.", "Look at the four previews side by side; each asks for a setting."), L("Sem timeout, a rede lenta nunca vira erro.", "Without a timeout, a slow network never becomes an error.")]),
   escolha(L("A API da prefeitura tem 40 modelos, todos com nomes em snake_case (`saida_em`, `numero_linha`). O Pipo escreve cada fromJson à mão e já errou três chaves. O que faz sentido?", "The council API has 40 models, all with snake_case names (`saida_em`, `numero_linha`). Pipo writes every fromJson by hand and has already got three keys wrong. What makes sense?"),
     [(L("json_serializable com build_runner e fieldRename: FieldRename.snake", "json_serializable with build_runner and fieldRename: FieldRename.snake"), True, L("Isso: o gerador escreve fromJson e toJson a partir da classe e converte os nomes.", "Right: the generator writes fromJson and toJson from the class and converts the names.")),
      (L("Trocar as classes por Map<String, dynamic> em todo o app, sem fromJson", "Replace the classes with Map<String, dynamic> across the app, with no fromJson"), False, L("Isso tira os tipos e espalha o erro de chave pelo app inteiro.", "That removes the types and spreads key mistakes across the whole app.")),
      (L("Usar dart:mirrors para ler os campos de cada classe em tempo de execução", "Use dart:mirrors to read each class's fields at run time, automatically"), False, L("dart:mirrors não está disponível no Flutter.", "dart:mirrors isn't available in Flutter."))],
     L("Com muitos modelos, **geração de código** evita erro de digitação: `@JsonSerializable(fieldRename: FieldRename.snake)` e `dart run build_runner build` geram o `_$HorarioFromJson`. O **freezed** vai além: classes imutáveis com `copyWith`, `==` e uniões seladas. Para um ou dois modelos, o fromJson à mão com padrões continua ótimo.", "With many models, **code generation** avoids typos: `@JsonSerializable(fieldRename: FieldRename.snake)` and `dart run build_runner build` generate `_$HorarioFromJson`. **freezed** goes further: immutable classes with `copyWith`, `==` and sealed unions. For one or two models, a hand-written fromJson with patterns is still great."),
     [L("Flutter não tem reflexão em tempo de execução.", "Flutter has no run-time reflection."), L("Quem escreve o código repetitivo por você?", "Who writes the repetitive code for you?")])],
  escolha(L("Caso novo: a farmácia busca o estoque com `http.get(Uri.parse('https://api.kora.app/estoque?busca=' + termo))`. A Dona Lurdes busca \"pomada & curativo\". O que acontece?", "New case: the pharmacy fetches stock with `http.get(Uri.parse('https://api.kora.app/estoque?busca=' + termo))`. Dona Lurdes searches \"ointment & plaster\". What happens?"),
     [(L("O & corta a busca em dois e o servidor recebe só \"pomada \"", "The & splits the search and the server only gets \"ointment \""), True, L("Isso: & separa parâmetros na query string; concatenar não escapa.", "Right: & separates parameters in the query string; concatenation doesn't escape.")),
      (L("Uri.parse escapa o & sozinho e o servidor recebe o termo completo", "Uri.parse escapes the & by itself and the server gets the full term"), False, L("Uri.parse lê o texto como já é: o & vira separador.", "Uri.parse reads the text as it is: the & becomes a separator.")),
      (L("O http.get lança FormatException por causa do espaço no endereço", "http.get throws a FormatException because of the space in the address"), False, L("O espaço é tolerado; o problema silencioso é o &.", "The space is tolerated; the silent problem is the &."))],
     L("Concatenar texto em URL é bug à espera: **&**, **#** e **?** mudam o sentido. `Uri.https('api.kora.app', '/estoque', {'busca': termo})` escapa cada valor (& vira %26) e o servidor recebe o termo inteiro.", "Concatenating text into a URL is a bug waiting to happen: **&**, **#** and **?** change the meaning. `Uri.https('api.kora.app', '/estoque', {'busca': termo})` escapes each value (& becomes %26) and the server gets the whole term."),
     [L("Que papel o & tem numa query string?", "What role does & play in a query string?"), L("Concatenação não escapa nada.", "Concatenation escapes nothing.")]),
  L("Rede tem barreiras e estados: confira o **status** com uma exceção **sua**, valide a **forma** com padrões, siga o **cursor** até o fim com limite, crie o **Future uma vez** e mostre carregando, erro, vazio e dados.", "The network has barriers and states: check the **status** with **your own** exception, validate the **shape** with patterns, follow the **cursor** to the end with a limit, create the **Future once** and show loading, error, empty and data."),
  [escolha(L("No ponto de ônibus, o celular está sem rede nenhuma. O Pipo esperava ver ApiException no log, mas viu outra coisa. O quê?", "At the bus stop, the phone has no network at all. Pipo expected to see ApiException in the log, but saw something else. What?"),
     [(L("Um ClientException lançado pelo http, porque nem houve resposta", "A ClientException thrown by http, because there was no response at all"), True, L("Isso: sem resposta não há status; o http lança e o seu if nem roda.", "Right: with no response there's no status; http throws and your if never runs.")),
      (L("ApiException(0), porque o status de quem está sem rede é zero", "ApiException(0), because the status of someone offline is zero"), False, L("Não existe status sem resposta; o código nem chega ao if.", "There's no status without a response; the code never reaches the if.")),
      (L("Um SocketException do dart:io, igual no celular e na web", "A SocketException from dart:io, the same on phone and web"), False, L("SocketException não existe na web; o http embrulha a falha em ClientException.", "SocketException doesn't exist on the web; http wraps the failure in ClientException."))],
     L("Duas famílias de falha: **sem resposta** (o http lança `ClientException`) e **resposta de erro** (status que o seu código transforma em `ApiException`). Trate as duas.", "Two families of failure: **no response** (http throws `ClientException`) and **error response** (a status your code turns into `ApiException`). Handle both."),
     [L("Houve resposta?", "Was there a response?"), L("Qual exceção o pacote http usa para falha de conexão?", "Which exception does the http package use for connection failures?")]),
   linha(L("O Future já nasce uma vez só, mas, quando a API da prefeitura cai, a bolinha gira para sempre. Qual linha?", "The Future is now created only once, but when the council API goes down, the spinner turns forever. Which line?"),
     COD_FUTURE_ERRO, 9,
     L("`!snap.hasData` é verdade **também no erro**: sem dados, a tela mostra o indicador para sempre. Trate os quatro estados em ordem: `snap.hasError` (mensagem e Tentar de novo), `connectionState != done` (carregando), lista vazia (estado vazio) e dados.", "`!snap.hasData` is true **on error too**: with no data, the screen shows the indicator forever. Handle the four states in order: `snap.hasError` (message and Try again), `connectionState != done` (loading), empty list (empty state) and data."),
     [L("Quando a API cai, o snapshot tem dados?", "When the API goes down, does the snapshot have data?"), L("Procure a condição que decide mostrar o indicador.", "Find the condition that decides to show the indicator.")],
     porques={2: L("Criar o Future uma vez, no State, está certo: girar a tela não refaz a chamada.", "Creating the Future once, in the State, is right: rotating doesn't redo the call."),
              10: L("Falta o caso vazio também, mas o que gira para sempre é outra linha.", "The empty case is missing too, but what spins forever is another line.")})],
  resumo=L("A tela do ônibus gira para sempre, fica branca no erro e chama a API a cada giro; a farmácia mostra só a primeira página.", "The bus screen spins forever, goes white on error and calls the API on every rotation; the pharmacy shows only the first page.")))

COD_RETRY_BUG = """Future<http.Response> comRetentativas(Future<http.Response> Function() pedido) async {
  for (var tentativa = 0; ; tentativa++) {
    try {
      return await pedido().timeout(const Duration(seconds: 10));
    } on TimeoutException {
      if (tentativa == 3) rethrow;
    } on SocketException {
      if (tentativa == 3) rethrow;
    }
    await Future.delayed(Duration(seconds: 1 << tentativa));
  }
}"""

COD_PEDIDO = """Future<void> pagarEncomenda(Encomenda e) async {
  final chave = e.chaveIdempotencia; // UUID criado quando a encomenda nasceu
  await comRetentativas(() => cliente.post(
    Uri.https('api.kora.app', '/pagamentos'),
    headers: {
      'Content-Type': 'application/json',
      'Idempotency-Key': chave,
    },
    body: jsonEncode({'encomenda': e.id, 'valor_centavos': e.totalCentavos}),
  ));
}"""

REPETIR_INI = """sealed class Resultado {}

class Resposta extends Resultado {     // o servidor respondeu, com algum status
  final int status;
  Resposta(this.status);
}

class SemResposta extends Resultado {  // ClientException ou timeout: não se sabe se o servidor recebeu
  final String motivo;                 // 'conexao' ou 'timeout'
  SemResposta(this.motivo);
}

// Decide se o app tenta de novo SOZINHO.
// Seguro repetir: GET, HEAD, PUT, DELETE, ou qualquer método com chave de idempotência.
// Vale a pena repetir: sem resposta, 408, 429, 500, 502, 503 e 504.
bool deveRepetir(String metodo, Resultado r, {bool temChave = false}) {
  return r is SemResposta;
}
"""
REPETIR_SOL = REPETIR_INI.replace("""bool deveRepetir(String metodo, Resultado r, {bool temChave = false}) {
  return r is SemResposta;
}""", """bool deveRepetir(String metodo, Resultado r, {bool temChave = false}) {
  final seguro = temChave || const {'GET', 'HEAD', 'PUT', 'DELETE'}.contains(metodo);
  final temporario = switch (r) {
    SemResposta() => true,
    Resposta(status: 408 || 429 || 500 || 502 || 503 || 504) => true,
    Resposta() => false,
  };
  return seguro && temporario;
}""")
REPETIR_PREL, REPETIR_INI, REPETIR_SOL = _prel(REPETIR_INI, REPETIR_SOL, "// Decide se o app")
_registrar("repetir", REPETIR_PREL, REPETIR_INI)

ATRASO_INI = """import 'dart:math';

// Quanto esperar antes de tentar de novo (tentativa 0 = depois da primeira falha).
// base = 500 ms × 2^tentativa, sem passar de 8000 ms.
// Jitter: metade da base fixa + metade sorteada (sorteio vem de Random().nextDouble(), de 0 a 1).
// Se o servidor mandou Retry-After, espere pelo menos isso.
Duration atraso(int tentativa, double sorteio, {Duration? retryAfter}) {
  return Duration(milliseconds: 1000 * pow(2, tentativa).toInt());
}
"""
ATRASO_SOL = """import 'dart:math';

const _inicio = 500;
const _teto = 8000;

Duration atraso(int tentativa, double sorteio, {Duration? retryAfter}) {
  final expoente = min(tentativa, 10);          // 500 × 2^62 estoura o int
  final base = min(_teto, _inicio * (1 << expoente));
  final metade = base ~/ 2;
  final calculado = Duration(milliseconds: metade + (sorteio * metade).floor());
  if (retryAfter != null && retryAfter > calculado) return retryAfter;
  return calculado;
}
"""

COD_CHAVE_NOVA = """Future<void> pagar(Encomenda e) async {
  await comRetentativas(() => cliente.post(
    Uri.https('api.kora.app', '/pagamentos'),
    headers: {'Idempotency-Key': const Uuid().v4()},
    body: jsonEncode({'encomenda': e.id, 'valor_centavos': e.totalCentavos}),
  ));
}"""

M.append(missao("m09b", 9, L("Quando a rede falha de verdade", "When the network really fails"), "koala",
  L("Sexta à noite, véspera de feriado. O app da padaria recebe 300 encomendas de pão de queijo e a rede da vila oscila. A Dona Lurdes recebe três reclamações: uma cliente foi cobrada duas vezes; outro viu o cardápio carregando por um minuto antes de o app desistir; e, quando o servidor respondeu 503 por dois minutos, o app nem tentou de novo e mostrou \"pedido feito\" para quem não tinha pedido nada. A Koala quer cada escolha explicada: rede ruim não é exceção, é o normal da vila.",
    "Friday night, eve of a holiday. The bakery app receives 300 orders for cheese bread and the village network wobbles. Dona Lurdes gets three complaints: one customer was charged twice; another saw the menu loading for a minute before the app gave up; and, when the server answered 503 for two minutes, the app didn't even retry and showed \"order placed\" to people who had ordered nothing. Koala wants every choice explained: a bad network isn't the exception, it's normal in the village."),
  L("Rede de verdade falha de jeitos diferentes. **Sem resposta** (o http lança `ClientException`; na web não existe `SocketException`, que é do `dart:io`) e **timeout** são incerteza: o servidor pode ter recebido. **Resposta de erro** chega como Response: 503 só é repetido se o seu código olhar o status. Repita só o que é **temporário** (sem resposta, 408, 429, 5xx de sobrecarga) e **seguro** (GET, PUT, DELETE, ou POST com **chave de idempotência**, criada uma vez por operação). Espere com **backoff exponencial**, com **teto** e **jitter**, e respeite o **Retry-After**. Lembre que `.timeout()` **para de esperar, mas não cancela** a requisição (cancelar de verdade: `AbortableRequest` no http, `CancelToken` no dio). O **connectivity_plus** diz o tipo de rede, não se há internet. Login com conta externa usa **OAuth 2.0 com PKCE** no navegador do sistema, sem segredo no app; o token de acesso vence e é renovado com o **refresh token** quando chega um **401**. E trabalho pesado de CPU vai para **Isolate.run**.",
    "A real network fails in different ways. **No response** (http throws `ClientException`; on the web there's no `SocketException`, which is from `dart:io`) and a **timeout** are uncertainty: the server may have received it. An **error response** arrives as a Response: a 503 is only retried if your code looks at the status. Retry only what is **temporary** (no response, 408, 429, overload 5xx) and **safe** (GET, PUT, DELETE, or a POST with an **idempotency key**, created once per operation). Wait with **exponential backoff**, with a **cap** and **jitter**, and respect **Retry-After**. Remember that `.timeout()` **stops waiting but doesn't cancel** the request (to really cancel: `AbortableRequest` in http, `CancelToken` in dio). **connectivity_plus** tells you the network type, not whether there's internet. Logging in with an external account uses **OAuth 2.0 with PKCE** in the system browser, with no secret in the app; the access token expires and is renewed with the **refresh token** when a **401** arrives. And heavy CPU work goes to **Isolate.run**."),
  [termo(L("Idempotente", "Idempotent"), L("Operação que, repetida, tem o mesmo efeito de uma vez só.", "An operation that, repeated, has the same effect as doing it once.")),
   termo(L("Backoff com jitter", "Backoff with jitter"), L("Esperas que dobram a cada tentativa, até um teto, com uma parte sorteada.", "Waits that double on each attempt, up to a cap, with a random part.")),
   termo(L("PKCE", "PKCE"), L("Extensão do OAuth: o app prova, com um segredo de uso único que ele mesmo gerou, que foi ele quem pediu o código de login.", "An OAuth extension: the app proves, with a one-time secret it generated itself, that it was the one that asked for the login code."))],
  [linha(L("O servidor respondeu 503 por dois minutos e o app não tentou de novo nenhuma vez: tratou o 503 como sucesso. Qual linha explica isso?", "The server answered 503 for two minutes and the app didn't retry once: it treated the 503 as success. Which line explains it?"),
     COD_RETRY_BUG, 4,
     L("A linha 4 **devolve qualquer Response**, inclusive 503: retentativa só acontece quando há **exceção**, e status de erro não é exceção. Olhe o status antes de devolver (`if (deveRepetir(...))`). De quebra, a linha 7 só compila no celular: na web, `SocketException` não existe; o http lança `ClientException` nos dois.", "Line 4 **returns any Response**, including 503: retries only happen on an **exception**, and an error status isn't one. Check the status before returning (`if (deveRepetir(...))`). Also, line 7 only compiles on mobile: on the web, `SocketException` doesn't exist; http throws `ClientException` on both."),
     [L("O que acontece com uma Response 503 dentro do try?", "What happens to a 503 Response inside the try?"), L("Procure o return.", "Find the return.")],
     porques={7: L("É um problema (não existe na web; use ClientException), mas não é por isso que o 503 passou.", "It is a problem (it doesn't exist on the web; use ClientException), but it isn't why the 503 got through."),
              10: L("Falta jitter e teto, mas o laço nem chega aqui com um 503.", "Jitter and a cap are missing, but with a 503 the loop never gets here.")}),
   dart(L("Escreva `deveRepetir`, a regra que decide se o app tenta de novo sozinho. Use o `switch` com padrões no `Resultado` selado: só repete o que é **temporário** e **seguro** (as listas estão no comentário).",
          "Write `deveRepetir`, the rule that decides whether the app retries on its own. Use a `switch` with patterns on the sealed `Resultado`: only retry what is **temporary** and **safe** (the lists are in the comment)."),
     REPETIR_INI,
     [teste(L("GET sem resposta", "GET with no response"), "deveRepetir('GET', SemResposta('timeout'))", "true"),
      teste(L("POST sem chave, sem resposta", "POST without a key, no response"), "deveRepetir('POST', SemResposta('timeout'))", "false"),
      teste(L("POST com chave, sem resposta", "POST with a key, no response"), "deveRepetir('POST', SemResposta('conexao'), temChave: true)", "true"),
      teste(L("GET com 503", "GET with 503"), "deveRepetir('GET', Resposta(503))", "true"),
      teste(L("PUT com 429", "PUT with 429"), "deveRepetir('PUT', Resposta(429))", "true"),
      teste(L("GET com 404", "GET with 404"), "deveRepetir('GET', Resposta(404))", "false"),
      teste(L("POST com chave e 422", "POST with a key and 422"), "deveRepetir('POST', Resposta(422), temChave: true)", "false"),
      teste(L("GET com 401", "GET with 401"), "deveRepetir('GET', Resposta(401))", "false"),
      teste(L("GET com 200", "GET with 200"), "deveRepetir('GET', Resposta(200))", "false")],
     REPETIR_SOL,
     L("Duas perguntas independentes: **vale a pena?** (o problema pode passar sozinho: sem resposta, 408, 429, 500, 502, 503, 504) e **é seguro?** (repetir não soma efeito: GET, HEAD, PUT, DELETE ou chave de idempotência). Só repete com **as duas**. 404 e 422 não mudam tentando de novo; **401** pede outra coisa, renovar o token, como você fará na integradora do ato. O `switch` sobre a classe **selada** obriga a tratar `SemResposta` e `Resposta`: se alguém criar um terceiro tipo, o compilador avisa.", "Two independent questions: **is it worth it?** (the problem may clear by itself: no response, 408, 429, 500, 502, 503, 504) and **is it safe?** (repeating doesn't add an effect: GET, HEAD, PUT, DELETE or an idempotency key). Only retry with **both**. 404 and 422 won't change by trying again; **401** calls for something else, renewing the token, as you'll do in the act's final challenge. The `switch` over the **sealed** class forces you to handle `SemResposta` and `Resposta`: if someone adds a third type, the compiler warns."),
     [L("São duas perguntas independentes: é seguro repetir? Vale a pena repetir? Só repete com as duas.", "There are two independent questions: is it safe to repeat? Is it worth repeating? Only retry with both."), L("Num switch sobre a classe selada, um padrão de objeto pode olhar o campo status e aceitar vários valores com ||.", "In a switch over the sealed class, an object pattern can look at the status field and accept several values with ||.")],
     exige=[regra_codigo(r"switch\s*\(", "Usa um switch sobre o Resultado.", "Uses a switch over the Resultado.")]),
   dart(L("Agora o tempo de espera. Escreva `atraso` com backoff exponencial (500 ms dobrando), teto de 8 s, jitter de meia base e respeito ao Retry-After. Cuidado com a tentativa 62: 500 × 2^62 não cabe num int.",
          "Now the waiting time. Write `atraso` with exponential backoff (500 ms doubling), an 8 s cap, half-base jitter and respect for Retry-After. Watch out for attempt 62: 500 × 2^62 doesn't fit in an int."),
     ATRASO_INI,
     [teste(L("primeira espera, sorteio 0", "first wait, draw 0"), "atraso(0, 0)", "0:00:00.250000"),
      teste(L("primeira espera, sorteio quase 1", "first wait, draw almost 1"), "atraso(0, 0.999)", "0:00:00.499000"),
      teste(L("quarta espera, sorteio no meio", "fourth wait, draw in the middle"), "atraso(3, 0.5)", "0:00:03.000000"),
      teste(L("chegou ao teto", "reached the cap"), "atraso(4, 0.5)", "0:00:06.000000"),
      teste(L("tentativa 62 não estoura", "attempt 62 doesn't overflow"), "atraso(62, 0)", "0:00:04.000000"),
      teste(L("Retry-After maior manda", "a longer Retry-After rules"), "atraso(1, 0, retryAfter: const Duration(seconds: 30))", "0:00:30.000000"),
      teste(L("Retry-After menor não encurta", "a shorter Retry-After doesn't shorten"), "atraso(5, 0.9, retryAfter: const Duration(seconds: 1))", "0:00:07.600000")],
     ATRASO_SOL,
     L("Dobrar a espera dá tempo para a rede voltar; o **teto** impede esperas absurdas; o **jitter** espalha os 300 celulares que falharam juntos, para não voltarem todos no mesmo milissegundo e derrubarem de novo o servidor que acabou de levantar. O **Retry-After** é o servidor dizendo quanto aguentar: obedeça, mas sem encurtar a sua conta. E limitar o expoente **antes** de multiplicar evita o estouro silencioso de inteiro, que transformaria a espera num número negativo.", "Doubling the wait gives the network time to recover; the **cap** prevents absurd waits; **jitter** spreads out the 300 phones that failed together, so they don't all come back in the same millisecond and knock over the server that just got back up. **Retry-After** is the server saying how long to hold off: obey it, but without shortening your own figure. And limiting the exponent **before** multiplying avoids silent integer overflow, which would turn the wait into a negative number."),
     [L("Calcule a base, corte no teto e divida em metade fixa e metade sorteada.", "Work out the base, cut it at the cap and split it into a fixed half and a random half."), L("O estouro acontece antes do teto: limite o expoente antes de multiplicar. E o Retry-After só pode alongar a espera.", "The overflow happens before the cap: limit the exponent before multiplying. And Retry-After can only lengthen the wait.")]),
   escolha(L("A cliente foi cobrada duas vezes: o POST de pagamento chegou ao servidor, a resposta se perdeu no caminho e a retentativa enviou de novo. O que o código novo faz para impedir isso?", "The customer was charged twice: the payment POST reached the server, the answer got lost on the way and the retry sent it again. What does the new code do to prevent that?"),
     [(L("Gera um UUID novo a cada tentativa, para o servidor nunca confundir pedidos", "Generates a new UUID on every try, so the server never mixes up requests"), False, L("Chave nova a cada tentativa é o oposto: o servidor veria pedidos diferentes.", "A new key per attempt is the opposite: the server would see different requests.")),
      (L("Manda a mesma Idempotency-Key, criada com a encomenda, em toda tentativa", "Sends the same Idempotency-Key, created with the order, on every try"), True, L("Isso: a chave nasce com a encomenda e identifica a operação, não a tentativa; o servidor reconhece a repetição.", "Right: the key is born with the order and identifies the operation, not the attempt; the server recognises the repeat.")),
      (L("Desliga as retentativas para POST e mostra erro quando a resposta não chega", "Turns off retries for POST and shows an error when the answer doesn't arrive"), False, L("Seguro, mas a cliente nem saberia se pagou ou não.", "Safe, but the customer wouldn't even know whether she paid."))],
     L("A **chave de idempotência** é criada **uma vez por operação** (quando a encomenda nasce, e guardada com ela no banco) e vai em **todas** as tentativas. O servidor guarda a chave com o resultado: se ela aparecer de novo, devolve a mesma resposta sem cobrar outra vez. Assim, repetir vira seguro.", "The **idempotency key** is created **once per operation** (when the order is born, and stored with it in the database) and goes in **every** attempt. The server stores the key with the result: if it shows up again, it returns the same answer without charging again. So retrying becomes safe."),
     [L("A chave identifica a tentativa ou a encomenda?", "Does the key identify the attempt or the order?"), L("Veja onde a chave é criada no código.", "See where the key is created in the code.")],
     contexto=codigo(COD_PEDIDO, L("Pagando a encomenda", "Paying for the order"), "pagamento.dart")),
   escolha(L("O Pipo pôs `.timeout(Duration(seconds: 10))` no POST da encomenda. Aos 10 s o app mostra erro e a cliente toca em Tentar de novo. O que aconteceu com a primeira requisição?", "Pipo added `.timeout(Duration(seconds: 10))` to the order POST. At 10 s the app shows an error and the customer taps Try again. What happened to the first request?"),
     [(L("Foi cancelada: o timeout fecha a conexão e o servidor nunca a recebe", "It was cancelled: the timeout closes the connection and the server never gets it"), False, L("O timeout só completa o Future com erro; a conexão segue.", "The timeout only completes the Future with an error; the connection carries on.")),
      (L("Continua viva: o app parou de esperar, e o servidor pode gravá-la", "It's still alive: the app stopped waiting, and the server may save it"), True, L("Isso: por isso a segunda tentativa precisa da mesma chave.", "Right: that's why the second attempt needs the same key.")),
      (L("O servidor descarta sozinho os pedidos que demoram mais de 10 s", "The server discards on its own requests that take over 10 s"), False, L("O servidor não sabe do seu timeout.", "The server doesn't know about your timeout."))],
     L("`.timeout()` é sobre o **Future**, não sobre a rede: ele para de esperar e lança `TimeoutException`, mas a requisição continua e pode chegar. Para cancelar de verdade, use **AbortableRequest** (com `abortTrigger`) no http ou **CancelToken** no dio, por exemplo quando a pessoa sai da tela. Mesmo cancelada, ela pode já ter chegado: a **chave de idempotência** continua necessária.", "`.timeout()` is about the **Future**, not the network: it stops waiting and throws `TimeoutException`, but the request carries on and may arrive. To really cancel, use **AbortableRequest** (with `abortTrigger`) in http or **CancelToken** in dio, for example when the person leaves the screen. Even cancelled, it may already have arrived: the **idempotency key** is still needed."),
     [L("O timeout mexe na conexão ou no Future?", "Does the timeout touch the connection or the Future?"), L("O servidor sabe que você desistiu?", "Does the server know you gave up?")]),
   escolha(L("O app mostra \"Sem internet\" com base no connectivity_plus. No wifi da padaria, que pede login num portal, ele diz \"conectado\" e tudo falha; no 4G fraco do ponto, diz \"mobile\" e nada carrega. O que está errado?", "The app shows \"No internet\" based on connectivity_plus. On the bakery wifi, which asks for a portal login, it says \"connected\" and everything fails; on the weak 4G at the bus stop, it says \"mobile\" and nothing loads. What's wrong?"),
     [(L("O pacote só informa o tipo de rede; quem diz se há internet é a requisição", "It only reports the network type; the request itself shows if there's internet"), True, L("Isso: trate timeout e erro em cada chamada; use o pacote, no máximo, para tentar de novo quando a rede muda.", "Right: handle timeouts and errors on every call; use the package, at most, to retry when the network changes.")),
      (L("Falta pedir a permissão de rede do Android para o pacote funcionar direito", "The Android network permission is missing for the package to work properly"), False, L("Com a permissão, ele continua dizendo só wifi ou mobile.", "With the permission, it still only says wifi or mobile.")),
      (L("O pacote só atualiza o estado da rede quando o app volta do segundo plano", "The package only refreshes the network state when the app comes back to the foreground"), False, L("Ele avisa mudanças na hora; o problema é que tipo de rede não é o mesmo que internet.", "It reports changes right away; the problem is that network type isn't the same as internet."))],
     L("A própria documentação do **connectivity_plus** avisa: o estado da rede **não garante** que uma requisição vai funcionar. Wifi com portal, 4G sem dados, servidor fora: só a chamada sabe. Use o sinal de mudança de rede como gatilho para **tentar a fila de novo**, nunca como porteiro.", "**connectivity_plus**'s own documentation warns: the network state **doesn't guarantee** a request will work. Wifi with a portal, 4G with no data, a server that's down: only the call knows. Use the network-change signal as a trigger to **retry the queue**, never as a gatekeeper."),
     [L("\"Conectado ao wifi\" quer dizer \"tem internet\"?", "Does \"connected to wifi\" mean \"has internet\"?"), L("Quem sabe se a API respondeu?", "Who knows whether the API answered?")]),
   escolha(L("O app vai entrar com a conta da prefeitura (OAuth 2.0). O Pipo pôs o client_secret numa constante e abriu a página de login num WebView dentro do app. Qual é o desenho certo?", "The app will sign in with the council account (OAuth 2.0). Pipo put the client_secret in a constant and opened the login page in a WebView inside the app. What is the right design?"),
     [(L("Manter o WebView, mas cifrar o client_secret dentro do pacote do app instalado", "Keep the WebView, but encrypt the client_secret inside the installed app package"), False, L("Cifrado no pacote, a chave de decifrar também está lá.", "Encrypted in the package, the decryption key is there too.")),
      (L("Código de autorização com PKCE, no navegador do sistema, sem segredo no app", "Authorisation code with PKCE, in the system browser, with no secret in the app"), True, L("Isso: o app é cliente público; PKCE protege o código e o navegador protege a senha.", "Right: the app is a public client; PKCE protects the code and the browser protects the password.")),
      (L("Pedir usuário e senha da prefeitura num formulário do próprio app", "Ask for the council username and password in the app's own form"), False, L("O app veria a senha de outro serviço; é o que o OAuth existe para evitar.", "The app would see another service's password; that's what OAuth exists to avoid."))],
     L("App instalado não guarda segredo: é **cliente público**. O fluxo certo é **authorization code + PKCE** (o app gera um `code_verifier`, manda o hash `code_challenge` e só quem tem o verifier troca o código por tokens), aberto no **navegador do sistema** (AppAuth, `flutter_appauth`), como manda a RFC 8252: no WebView, o app poderia ler a senha digitada. O **refresh token** vai para o cofre; o **access token** vence logo e é renovado num 401.", "An installed app can't keep a secret: it's a **public client**. The right flow is **authorization code + PKCE** (the app generates a `code_verifier`, sends its hash `code_challenge`, and only whoever holds the verifier can swap the code for tokens), opened in the **system browser** (AppAuth, `flutter_appauth`), as RFC 8252 says: in a WebView, the app could read the typed password. The **refresh token** goes in the vault; the **access token** expires soon and is renewed on a 401."),
     [L("Dá para esconder um segredo num app que qualquer um baixa?", "Can you hide a secret in an app anyone can download?"), L("Quem deve ver a senha da prefeitura: o app ou o navegador?", "Who should see the council password: the app or the browser?")]),
   escolha(L("O histórico de 5.000 pedidos chega num JSON de 4 MB e o celular velho trava 2 s ao decodificar. Qual mudança resolve sem mudar a API?", "The 5,000-order history arrives in a 4 MB JSON and the old phone freezes for 2 s while decoding. Which change fixes it without changing the API?"),
     [(L("Pôr o jsonDecode depois de um await, para esperar a tela terminar de desenhar", "Put the jsonDecode after an await, to wait for the screen to finish drawing"), False, L("await não muda de thread: o decode continua travando a mesma thread da tela.", "await doesn't change threads: decoding still blocks the screen's thread.")),
      (L("Decodificar dentro de Isolate.run e devolver a lista pronta", "Decode inside Isolate.run and return the ready list"), True, L("Isso: o trabalho pesado roda em outro isolate, e a tela segue respondendo.", "Right: the heavy work runs on another isolate, and the screen keeps responding.")),
      (L("Envolver o jsonDecode num Future.microtask para ele rodar mais tarde", "Wrap jsonDecode in a Future.microtask so it runs later"), False, L("Microtask roda na mesma thread: só adia o travamento.", "A microtask runs on the same thread: it only postpones the freeze."))],
     L("**async/await não cria paralelismo**: um jsonDecode de 4 MB ocupa a thread da tela. **Isolate.run** (ou **compute**) leva o trabalho para outro isolate com memória própria. Na web não há isolates: lá o `compute` roda na mesma thread, e a saída é **paginar** a API, que também é a melhor solução a longo prazo.", "**async/await doesn't create parallelism**: a 4 MB jsonDecode occupies the screen's thread. **Isolate.run** (or **compute**) moves the work to another isolate with its own memory. The web has no isolates: there `compute` runs on the same thread, and the way out is to **paginate** the API, which is also the best long-term fix."),
     [L("await muda o código de thread?", "Does await move code to another thread?"), L("Qual opção leva o trabalho para fora da thread da tela?", "Which option moves the work off the screen's thread?")])],
  escolha(L("Caso novo: o posto de saúde envia a confirmação de vacina com um POST, sem chave, e o app tenta de novo até 5 vezes quando dá timeout. Qual explicação e qual correção você levaria à Koala?", "New case: the health post sends vaccine confirmations with a POST, no key, and the app retries up to 5 times on timeout. Which explanation and fix would you bring to Koala?"),
     [(L("Timeout não é falha: pode ter gravado. Uma chave por confirmação, reenviada", "A timeout isn't failure: it may have saved. One key per confirmation, resent"), True, L("Isso: a dúvida do timeout é exatamente o caso que a chave resolve.", "Right: the timeout's uncertainty is exactly the case the key solves.")),
      (L("O problema são as 5 tentativas: baixar para 2 resolve, porque duplicar duas vezes é raro", "The problem is the 5 attempts: dropping to 2 fixes it, because duplicating twice is rare"), False, L("Com 2 tentativas ainda pode duplicar; o defeito é repetir sem chave.", "With 2 attempts it can still duplicate; the defect is retrying without a key.")),
      (L("Trocar o POST por GET com os dados na URL, porque GET é idempotente", "Swap the POST for a GET with the data in the URL, because GET is idempotent"), False, L("GET que grava viola o protocolo e expõe dado de saúde em logs e URLs.", "A GET that writes breaks the protocol and exposes health data in logs and URLs."))],
     L("**Timeout é incerteza**, não fracasso: o servidor pode ter gravado e só a resposta se perdeu. Repetir sem chave duplica vacinas no histórico, e no seu `deveRepetir` esse caso dá **false**. A correção é a do pagamento: **uma chave por operação**, mantida em todas as tentativas, e um servidor que **reconhece a repetição**.", "**A timeout is uncertainty**, not failure: the server may have saved it and only the answer was lost. Retrying without a key duplicates vaccines in the history, and in your `deveRepetir` this case gives **false**. The fix is the payment one: **one key per operation**, kept across attempts, and a server that **recognises the repeat**."),
     [L("Quando dá timeout, o servidor gravou ou não?", "On a timeout, did the server save it or not?"), L("O que fez o pagamento duplicado parar de acontecer?", "What stopped the duplicate payment from happening?")]),
  L("Rede falha: repita só o que é **temporário e seguro**, com **backoff, teto e jitter**; **chave de idempotência** em toda operação que cria ou cobra; `.timeout()` **não cancela**; conectividade **não garante** internet; login com **PKCE** no navegador; trabalho pesado em **outro isolate**.", "Networks fail: retry only what is **temporary and safe**, with **backoff, a cap and jitter**; an **idempotency key** on every operation that creates or charges; `.timeout()` **doesn't cancel**; connectivity **doesn't guarantee** internet; login with **PKCE** in the browser; heavy work on **another isolate**."),
  [escolha(L("Cinco requisições saem juntas com o token de acesso vencido. Cada uma recebe 401 e chama \"renovar token\" por conta própria. O servidor de login troca o refresh token a cada uso (rotação). O que acontece?", "Five requests go out together with an expired access token. Each gets a 401 and calls \"renew token\" on its own. The login server swaps the refresh token on every use (rotation). What happens?"),
     [(L("Uma renovação dá certo e as outras usam um refresh já gasto: a pessoa cai do login", "One renewal works and the others use a spent refresh token: the person gets logged out"), True, L("Isso: a renovação precisa ser uma só, compartilhada por quem está esperando.", "Right: the renewal must be a single one, shared by everyone waiting.")),
      (L("Todas renovam e recebem tokens novos, só gastando um pouco mais de rede e bateria", "They all renew and get new tokens, just using a bit more network and battery"), False, L("Com rotação, o refresh token vale uma vez só.", "With rotation, the refresh token is valid only once.")),
      (L("O servidor junta as cinco renovações numa só, por conta própria", "The server merges the five renewals into one by itself"), False, L("O servidor vê cinco pedidos; quem precisa coordenar é o app.", "The server sees five requests; the app has to coordinate."))],
     L("Renovar token é um **recurso compartilhado**: a primeira requisição que recebe 401 inicia a renovação e as outras **esperam o mesmo Future**. Você vai escrever isso na integradora do ato.", "Renewing the token is a **shared resource**: the first request that gets a 401 starts the renewal and the others **await the same Future**. You'll write that in the act's final challenge."),
     [L("O que é rotação de refresh token?", "What is refresh token rotation?"), L("Quantas renovações deveriam acontecer?", "How many renewals should happen?")]),
   linha(L("A cliente foi cobrada duas vezes de novo, mesmo com a chave de idempotência no código. Qual linha anula a proteção?", "The customer was charged twice again, even with the idempotency key in the code. Which line cancels the protection?"),
     COD_CHAVE_NOVA, 4,
     L("A chave é criada **dentro da função que a retentativa chama**: cada tentativa leva um UUID novo e o servidor vê pagamentos diferentes. A chave nasce **uma vez**, com a encomenda, e a mesma vai em todas as tentativas.", "The key is created **inside the function the retry calls**: each attempt carries a new UUID and the server sees different payments. The key is born **once**, with the order, and the same one goes in every attempt."),
     [L("Quantas vezes essa função anônima roda quando há três tentativas?", "How many times does that anonymous function run when there are three attempts?"), L("Procure onde o UUID é criado.", "Find where the UUID is created.")],
     porques={2: L("Repetir com backoff está certo; o problema é o que muda a cada tentativa.", "Retrying with backoff is right; the problem is what changes on each attempt."),
              5: L("Valor em centavos inteiros está certo.", "A value in whole cents is right.")})],
  resumo=L("Cobrança em dobro, cardápio que nunca desiste e um 503 tratado como sucesso.", "A double charge, a menu that never gives up and a 503 treated as success.")))

# ----- m09c: identidade e segurança -----
PROVA_INI = """// Antes de pagar com o saldo da padaria, o app decide que prova pedir.
// 1. Acima de R$ 500,00 (50000 centavos): sempre 'senha' (senha ou passkey, conferida no servidor).
// 2. Autenticou há mais de 24 h: 'senha' (a biometria destrava o aparelho, não renova a confiança para sempre).
// 3. Até R$ 50,00 (5000 centavos) e autenticou há no máximo 15 min: 'segue'.
// 4. Fora isso: 'biometria' se o aparelho tem biometria cadastrada; senão 'senha'.
String provaPedida({required int valorCentavos, required Duration desdeAutenticacao, required bool temBiometria}) {
  return temBiometria ? 'biometria' : 'segue';
}
"""
PROVA_SOL = """String provaPedida({required int valorCentavos, required Duration desdeAutenticacao, required bool temBiometria}) {
  if (valorCentavos > 50000) return 'senha';
  if (desdeAutenticacao > const Duration(hours: 24)) return 'senha';
  if (valorCentavos <= 5000 && desdeAutenticacao <= const Duration(minutes: 15)) return 'segue';
  return temBiometria ? 'biometria' : 'senha';
}
"""
def _prova(v, d, b):
    return f"provaPedida(valorCentavos: {v}, desdeAutenticacao: const Duration({d}), temBiometria: {b})"

PIN_INI = """// Cada certificado da cadeia vira um hash da chave pública (SPKI, sha256 em base64).
// O app guarda os pins aceitos, cada um com validade. O pin do certificado NOVO entra
// numa versão do app ANTES da troca no servidor: é assim que a rotação não derruba ninguém.
class Pin {
  final String hash;
  final DateTime validoAte;
  Pin(this.hash, this.validoAte);
}

// true se ALGUM hash da cadeia bate com um pin ainda válido em `agora`
// (o pin vale até o instante validoAte, inclusive).
// Se TODOS os pins já venceram, não trave o app: devolva true (é o que o `expiration`
// do pin-set faz no Android; no Flutter, essa regra é sua, porque o HttpClient do Dart não lê esse arquivo).
bool aceitar(List<String> cadeia, List<Pin> pins, DateTime agora) {
  return cadeia.contains(pins.first.hash);
}
"""
PIN_SOL = """class Pin {
  final String hash;
  final DateTime validoAte;
  Pin(this.hash, this.validoAte);
}

bool aceitar(List<String> cadeia, List<Pin> pins, DateTime agora) {
  final validos = [for (final p in pins) if (!agora.isAfter(p.validoAte)) p.hash];
  if (validos.isEmpty) return true; // pins vencidos: o app não vira tijolo
  return cadeia.any((h) => validos.contains(h));
}
"""
PIN_PREL, PIN_INI, PIN_SOL = _prel(PIN_INI, PIN_SOL, "// true se ALGUM", "bool aceitar")
_registrar("pin", PIN_PREL, PIN_INI)
HOJE = "DateTime(2026, 12, 23)"

COD_BIOMETRIA = """Future<void> pagarComSaldo(int centavos) async {
  final ok = await auth.authenticate(localizedReason: 'Confirme para pagar');
  if (!ok) return;
  await api.post('/saldo/pagar', {'centavos': centavos, 'biometria_ok': true});
}"""

COD_GATEWAY = """const chaveGateway = String.fromEnvironment('GATEWAY_KEY');

Future<void> cobrar(int centavos) async {
  await http.post(
    Uri.https('api.gateway.com', '/cobrancas'),
    headers: {'Authorization': 'Bearer $chaveGateway'},
    body: jsonEncode({'valor': centavos}),
  );
}"""

M.append(missao("m09c", 9, L("Quem é você, e este app é mesmo o app?", "Who are you, and is this app really the app?"), "lurdes",
  L("A padaria vai lançar o \"saldo da padaria\": a cliente põe dinheiro e paga o pão com um toque. Antes do lançamento, quatro sustos. A Apple recusou a versão do iPhone por causa do botão \"Entrar com Google\". O gateway de pagamento avisou que a chave secreta da padaria está sendo usada por outro app. Um app clone, modificado, chama a API e se dá desconto. E o neto da Dona Lurdes pegou o celular dela, já desbloqueado, e transferiu R$ 80 de saldo para ele mesmo. \"Eu achava que senha era o suficiente\", diz ela.",
    "The bakery is launching \"bakery credit\": the customer tops up and pays for bread with one tap. Before launch, four scares. Apple rejected the iPhone build because of the \"Sign in with Google\" button. The payment gateway warned that the bakery's secret key is being used by another app. A cloned, modified app calls the API and gives itself discounts. And Dona Lurdes's grandson took her phone, already unlocked, and moved R$ 80 of credit to himself. \"I thought a password was enough\", she says."),
  L("Segurança mobile parte de uma verdade: **o app está nas mãos de quem tem o aparelho**. Tudo o que vai no pacote, inclusive `--dart-define` e assets, pode ser extraído; ofuscar só atrapalha. **Segredo de verdade mora no servidor**: o app fala com o seu backend, que guarda a chave e fala com o gateway. Para **quem é a pessoa**, as **passkeys** (WebAuthn) trocam a senha por um par de chaves preso ao domínio, que não vaza em página falsa; no Android, o **Credential Manager** junta passkeys, senhas salvas e o login com Google; no iOS, o AuthenticationServices. Se o app oferece login social como conta principal, a diretriz **4.8** da App Store pede também uma opção equivalente com privacidade (nome e e-mail só, e-mail oculto, sem rastreio), como **Entrar com a Apple**. A **biometria** (`local_auth`) só prova que alguém destravou o aparelho; para operação de risco, peça prova **de novo** (step-up), conferida no servidor. Para **este app é o app**, **Play Integrity** e **App Check** (App Attest no iOS) entregam ao servidor um token assinado sobre o app e o aparelho: é um **sinal** para o servidor decidir, assim como **root ou jailbreak**, nunca uma garantia. **Certificate pinning** amarra o app a chaves conhecidas do servidor e barra proxies de interceptação, mas exige **pin reserva e plano de rotação**, senão vira tijolo; e no Flutter ele mora no código Dart (`SecurityContext` sem as raízes do sistema, ou `cronet_http`/`cupertino_http`), porque o `HttpClient` do Dart ignora o Network Security Config do Android e o ATS do iOS. A régua do mercado é o **OWASP MASVS** (STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, RESILIENCE, PRIVACY), com o guia de testes MASTG.",
    "Mobile security starts from one truth: **the app is in the hands of whoever holds the device**. Everything in the package, including `--dart-define` and assets, can be extracted; obfuscation only slows people down. **Real secrets live on the server**: the app talks to your backend, which keeps the key and talks to the gateway. For **who the person is**, **passkeys** (WebAuthn) replace the password with a key pair bound to the domain, which doesn't leak on a fake page; on Android, **Credential Manager** brings together passkeys, saved passwords and Sign in with Google; on iOS, AuthenticationServices. If the app offers social login for the main account, App Store guideline **4.8** also requires an equivalent privacy-focused option (name and email only, hidden email, no tracking), such as **Sign in with Apple**. **Biometrics** (`local_auth`) only prove someone unlocked the device; for a risky operation, ask for proof **again** (step-up), checked on the server. For **this app is the app**, **Play Integrity** and **App Check** (App Attest on iOS) hand the server a signed token about the app and device: a **signal** for the server to decide on, like **root or jailbreak**, never a guarantee. **Certificate pinning** ties the app to known server keys and blocks interception proxies, but requires a **backup pin and a rotation plan**, or the app turns into a brick; and in Flutter it lives in Dart code (`SecurityContext` without the system roots, or `cronet_http`/`cupertino_http`), because Dart's `HttpClient` ignores Android's Network Security Config and iOS ATS. The industry yardstick is **OWASP MASVS** (STORAGE, CRYPTO, AUTH, NETWORK, PLATFORM, CODE, RESILIENCE, PRIVACY), with the MASTG testing guide."),
  [termo(L("Passkey", "Passkey"), L("Credencial com par de chaves: a privada fica no aparelho ou no gerenciador de senhas e só assina para o domínio verdadeiro.", "A key-pair credential: the private key stays on the device or password manager and only signs for the real domain.")),
   termo(L("Atestação (Play Integrity, App Check)", "Attestation (Play Integrity, App Check)"), L("Token assinado que diz ao servidor se o pedido veio do app original num aparelho confiável. É sinal, não garantia.", "A signed token telling the server whether the request came from the genuine app on a trustworthy device. A signal, not a guarantee.")),
   termo(L("Certificate pinning", "Certificate pinning"), L("O app só aceita o servidor se a cadeia tiver uma chave pública que ele já conhece.", "The app only accepts the server if the chain has a public key it already knows."))],
  [escolha(L("A Apple recusou a versão do iPhone citando a diretriz 4.8: o app cria a conta pelo botão \"Entrar com Google\". O que resolve?", "Apple rejected the iPhone build citing guideline 4.8: the app creates the account through the \"Sign in with Google\" button. What fixes it?"),
     [(L("Oferecer também uma opção equivalente com privacidade, como Entrar com a Apple", "Also offer an equivalent privacy-focused option, such as Sign in with Apple"), True, L("Isso: a 4.8 pede uma opção que limite os dados a nome e e-mail, permita esconder o e-mail e não rastreie.", "Right: 4.8 asks for an option that limits data to name and email, lets people hide their email and doesn't track.")),
      (L("Trocar o botão do Google por um WebView com a página de login do Google", "Replace the Google button with a WebView showing Google's own login page"), False, L("O Google bloqueia login em WebView embutido, e continua sendo login social: a regra vale igual.", "Google blocks sign-in inside embedded WebViews, and it's still social login: the rule applies the same.")),
      (L("Explicar na resposta à revisão que o Google é só um atalho opcional", "Explain in the review reply that Google is just an optional shortcut"), False, L("Se a conta principal pode nascer pelo Google, a regra vale; explicação não muda isso.", "If the main account can be created through Google, the rule applies; an explanation doesn't change that."))],
     L("A diretriz **4.8 (Login Services)** vale quando um login de terceiros cria ou autentica a **conta principal**: o app precisa oferecer também uma opção **equivalente** que limite os dados a **nome e e-mail**, deixe a pessoa **esconder o e-mail** e **não rastreie** para anúncios sem consentimento. **Entrar com a Apple** cumpre isso. Apps só com conta própria (e-mail e senha, passkey) não caem na regra.", "Guideline **4.8 (Login Services)** applies when a third-party login creates or authenticates the **main account**: the app must also offer an **equivalent** option that limits data to **name and email**, lets the person **hide their email** and **doesn't track** for ads without consent. **Sign in with Apple** meets that. Apps with only their own accounts (email and password, passkey) aren't covered."),
     [L("A regra proíbe o login com Google?", "Does the rule ban Google sign-in?"), L("Ela pede uma alternativa com certas garantias de privacidade.", "It asks for an alternative with certain privacy guarantees.")]),
   dart(L("O neto pagou com o celular desbloqueado da avó. Escreva `provaPedida`, que decide a prova antes de pagar com o saldo, seguindo as quatro regras do comentário, na ordem.",
          "The grandson paid with his grandmother's unlocked phone. Write `provaPedida`, which decides the proof before paying with credit, following the four rules in the comment, in order."),
     PROVA_INI,
     [teste(L("pãozinho logo depois do login", "a bread roll right after login"), _prova(3000, "minutes: 5", "true"), "segue"),
      teste(L("pãozinho 20 min depois", "a bread roll 20 min later"), _prova(3000, "minutes: 20", "true"), "biometria"),
      teste(L("sem biometria cadastrada", "no biometrics enrolled"), _prova(3000, "minutes: 20", "false"), "senha"),
      teste(L("R$ 50,00 aos 15 min ainda segue", "R$ 50.00 at 15 min still goes"), _prova(5000, "minutes: 15", "true"), "segue"),
      teste(L("R$ 50,01 pede biometria", "R$ 50.01 asks for biometrics"), _prova(5001, "minutes: 1", "true"), "biometria"),
      teste(L("R$ 500,00 ainda é biometria", "R$ 500.00 is still biometrics"), _prova(50000, "minutes: 1", "true"), "biometria"),
      teste(L("acima de R$ 500,00: senha", "above R$ 500.00: password"), _prova(50001, "minutes: 1", "true"), "senha"),
      teste(L("login de ontem, mais de 24 h", "yesterday's login, over 24 h"), _prova(1000, "hours: 25", "true"), "senha"),
      teste(L("exatamente 24 h ainda aceita biometria", "exactly 24 h still accepts biometrics"), _prova(1000, "hours: 24", "true"), "biometria")],
     PROVA_SOL,
     L("A ordem das regras é a política: primeiro o que **sempre** pede a prova forte (valor alto, sessão velha), depois a **exceção** barata (valor pequeno logo após autenticar), e por último o caso comum. Os limites (`>` contra `>=`) são decisões de produto que o teste fixa. O detalhe que mais importa: a resposta \"senha\" só vale se o **servidor** conferir. No app de verdade, a biometria destrava uma chave no Keystore ou Keychain que **assina um desafio** do servidor, ou se usa uma passkey; um `true` mandado pelo app não prova nada, como você verá a seguir.",
       "The order of the rules is the policy: first what **always** asks for strong proof (high value, old session), then the cheap **exception** (small value right after authenticating), and finally the common case. The boundaries (`>` versus `>=`) are product decisions the test pins down. The detail that matters most: the \"senha\" answer only counts if the **server** checks it. In a real app, biometrics unlock a key in the Keystore or Keychain that **signs a server challenge**, or a passkey is used; a `true` sent by the app proves nothing, as you'll see next."),
     [L("Siga as regras do comentário exatamente na ordem: as duas que sempre pedem senha vêm antes da exceção barata.", "Follow the comment's rules exactly in order: the two that always ask for a password come before the cheap exception."), L("Duration também se compara com > e <=. Cuidado com as fronteiras: \"acima de\" não inclui o valor, \"no máximo\" inclui.", "Durations also compare with > and <=. Mind the boundaries: \"above\" excludes the value, \"at most\" includes it.")]),
   escolha(L("O gateway avisou que a chave secreta da padaria está sendo usada por outro app. Ela ia num --dart-define do build. Qual é a correção?", "The gateway warned that the bakery's secret key is being used by another app. It went in a --dart-define at build time. What is the fix?"),
     [(L("Tirar a chave do app: o servidor da padaria guarda a chave e fala com o gateway", "Take the key out of the app: the bakery's server keeps it and talks to the gateway"), True, L("Isso: e a chave vazada precisa ser revogada e trocada no gateway hoje.", "Right: and the leaked key must be revoked and replaced at the gateway today.")),
      (L("Ofuscar o build com --obfuscate e --split-debug-info para esconder a chave", "Obfuscate the build with --obfuscate and --split-debug-info to hide the key"), False, L("Ofuscar renomeia classes e funções; textos constantes continuam legíveis no binário.", "Obfuscation renames classes and functions; constant strings stay readable in the binary.")),
      (L("Gravar a chave no flutter_secure_storage na primeira vez que o app abrir", "Write the key to flutter_secure_storage the first time the app opens"), False, L("A chave ainda precisa chegar ao app, no binário ou pela rede; quem controla o aparelho a lê.", "The key still has to reach the app, in the binary or over the network; whoever controls the device reads it."))],
     L("`--dart-define` vira uma **constante dentro do binário**; um `strings` no APK ou no IPA acha. Nenhum truque no aparelho segura um segredo de quem controla o aparelho. O desenho certo: o app chama o **seu servidor** (com o token da pessoa), e o servidor, que guarda a chave, fala com o gateway. `--dart-define` serve para **configuração** (endereço da API, ambiente), não para segredo. E o vazamento pede ação imediata: **revogar** a chave.", "`--dart-define` becomes a **constant inside the binary**; running `strings` on the APK or IPA finds it. No trick on the device keeps a secret from whoever controls the device. The right design: the app calls **your server** (with the person's token), and the server, which keeps the key, talks to the gateway. `--dart-define` is for **configuration** (API address, environment), not secrets. And the leak calls for immediate action: **revoke** the key."),
     [L("Dá para esconder alguma coisa dentro de um app que qualquer um baixa e abre?", "Can you hide anything inside an app anyone can download and open?"), L("Quem deveria ser o único a ver a chave do gateway?", "Who should be the only one to see the gateway key?")]),
   linha(L("O app clone paga com saldo sem biometria nenhuma, chamando a API direto. Qual linha deixa isso acontecer?", "The cloned app pays with credit without any biometrics, calling the API directly. Which line lets this happen?"),
     COD_BIOMETRIA, 4,
     L("O servidor confia num **`'biometria_ok': true`** que o próprio app manda: qualquer um escreve esse campo. A biometria acontece **no aparelho** e não prova nada ao servidor sozinha. O desenho certo: o servidor manda um **desafio**, a biometria destrava uma chave no Keystore ou Keychain (ou uma passkey) que **assina** o desafio, e o servidor confere a assinatura.", "The server trusts a **`'biometria_ok': true`** that the app itself sends: anyone can write that field. Biometrics happen **on the device** and prove nothing to the server on their own. The right design: the server sends a **challenge**, biometrics unlock a key in the Keystore or Keychain (or a passkey) that **signs** the challenge, and the server checks the signature."),
     [L("Quem consegue mandar esse mesmo pedido sem passar pela biometria?", "Who can send this same request without going through biometrics?"), L("Procure o que o servidor recebe como prova.", "Look for what the server receives as proof.")],
     porques={2: L("authenticate está certo para provar presença no aparelho; o problema é como isso chega ao servidor.", "authenticate is right for proving presence on the device; the problem is how that reaches the server."),
              3: L("Parar quando a biometria falha está certo.", "Stopping when biometrics fail is right.")}),
   dart(L("A padaria vai fixar a chave do servidor de pagamento. Escreva `aceitar`, que confere a cadeia contra os pins com validade, aceita a rotação (pin novo já no app) e não trava o app quando todos os pins venceram.",
          "The bakery will pin the payment server's key. Write `aceitar`, which checks the chain against pins with expiry, accepts rotation (the new pin already in the app) and doesn't lock the app up when every pin has expired."),
     PIN_INI,
     [teste(L("intermediário fixado", "pinned intermediate"), f"aceitar(['folha1', 'inter1'], [Pin('inter1', DateTime(2027, 6, 30))], {HOJE})", "true"),
      teste(L("proxy de interceptação no meio", "an interception proxy in the middle"), f"aceitar(['proxy', 'raiz-proxy'], [Pin('inter1', DateTime(2027, 6, 30))], {HOJE})", "false"),
      teste(L("rotação: o pin novo já estava no app", "rotation: the new pin was already in the app"), f"aceitar(['folha2', 'inter2'], [Pin('inter1', DateTime(2027, 6, 30)), Pin('inter2', DateTime(2028, 6, 30))], {HOJE})", "true"),
      teste(L("pin vencido não vale", "an expired pin doesn't count"), f"aceitar(['folha1', 'inter1'], [Pin('inter1', DateTime(2026, 1, 31)), Pin('inter2', DateTime(2028, 6, 30))], {HOJE})", "false"),
      teste(L("todos vencidos: o app não trava", "all expired: the app doesn't lock up"), f"aceitar(['folha3', 'inter3'], [Pin('inter1', DateTime(2026, 1, 31))], {HOJE})", "true"),
      teste(L("vale até o último instante", "valid up to the last instant"), f"aceitar(['inter1'], [Pin('inter1', DateTime(2026, 12, 23)), Pin('x', DateTime(2027, 1, 1))], {HOJE})", "true")],
     PIN_SOL,
     L("Pinning é uma **lista**, não um valor: o pin do certificado atual e o do **próximo**, que entra numa versão do app **antes** da troca no servidor. Com validade em cada pin, um pin velho para de valer sozinho; e quando **todos** vencem (app esquecido sem atualizar), o app volta a confiar só no TLS comum em vez de virar tijolo, como faz o `expiration` do pin-set no Android. Atenção ao Flutter: o `HttpClient` do Dart (e o `package:http` com `IOClient`) **não lê** o Network Security Config do Android nem o ATS do iOS, então o pin-set do manifesto não protege as chamadas feitas em Dart. Pinning em Flutter se faz no próprio Dart, com `SecurityContext(withTrustedRoots: false)` e `setTrustedCertificatesBytes` com os certificados aceitos (ou `badCertificateCallback`, com muito cuidado), ou trocando o cliente por `cronet_http` (Android) e `cupertino_http` (iOS), que usam a pilha de rede da plataforma e respeitam a configuração dela. Fixar a chave do **intermediário** ou a sua própria chave pública (mantida nas renovações) muda menos do que fixar o certificado folha. Na web não há pinning: quem decide é o navegador.",
       "Pinning is a **list**, not a value: the current certificate's pin and the **next** one's, which ships in an app version **before** the server switches. With an expiry on each pin, an old pin stops counting on its own; and when **all** have expired (an app left un-updated), the app falls back to ordinary TLS trust instead of turning into a brick, as the pin-set `expiration` does on Android. Careful with Flutter: Dart's `HttpClient` (and `package:http` with `IOClient`) **doesn't read** Android's Network Security Config or iOS ATS, so the manifest's pin-set doesn't protect calls made in Dart. Pinning in Flutter is done in Dart itself, with `SecurityContext(withTrustedRoots: false)` and `setTrustedCertificatesBytes` holding the accepted certificates (or `badCertificateCallback`, very carefully), or by swapping the client for `cronet_http` (Android) and `cupertino_http` (iOS), which use the platform's network stack and respect its configuration. Pinning the **intermediate's** key or your own public key (kept across renewals) changes less than pinning the leaf certificate. The web has no pinning: the browser decides."),
     [L("Primeiro separe os pins que ainda valem hoje. Depois pergunte se algum certificado da cadeia está entre eles.", "First separate the pins still valid today. Then ask whether any certificate in the chain is among them."), L("Se nenhum pin vale mais, a regra do comentário manda não travar. E \"válido até\" inclui o próprio instante.", "If no pin is valid anymore, the comment's rule says don't lock up. And \"valid until\" includes the instant itself.")]),
   classificar(L("Em que grupo do OWASP MASVS cai cada medida do saldo da padaria?", "Which OWASP MASVS group does each measure of the bakery credit fall into?"),
     [("storage", L("MASVS-STORAGE", "MASVS-STORAGE")), ("network", L("MASVS-NETWORK", "MASVS-NETWORK")), ("auth", L("MASVS-AUTH", "MASVS-AUTH")), ("resil", L("MASVS-RESILIENCE", "MASVS-RESILIENCE"))],
     [(L("Refresh token no Keychain ou Keystore, nunca nas preferências", "Refresh token in the Keychain or Keystore, never in preferences"), "storage"),
      (L("Nenhum token ou CPF nos logs do app", "No token or CPF in the app's logs"), "storage"),
      (L("Só HTTPS, sem tráfego em texto puro liberado no manifesto", "HTTPS only, with no cleartext traffic allowed in the manifest"), "network"),
      (L("Pinning da chave do intermediário, com pin reserva", "Pinning the intermediate's key, with a backup pin"), "network"),
      (L("Pedir senha ou passkey de novo para pagar acima de R$ 500", "Asking for password or passkey again to pay over R$ 500"), "auth"),
      (L("A sessão expira e é revogada no servidor, não só no app", "The session expires and is revoked on the server, not just in the app"), "auth"),
      (L("Play Integrity e App Check conferidos pelo servidor", "Play Integrity and App Check verified by the server"), "resil"),
      (L("Sinal de root ou jailbreak enviado como risco, não como bloqueio", "A root or jailbreak signal sent as risk, not as a block"), "resil")],
     L("O **MASVS** organiza o que verificar: **STORAGE** (onde ficam e por onde vazam os dados, logs inclusive), **NETWORK** (TLS, sem texto puro, pinning quando o risco pede), **AUTH** (sessão, step-up e revogação decididos no servidor) e **RESILIENCE** (resistência a app modificado e aparelho adulterado, sempre como camada extra). Os outros grupos são CRYPTO, PLATFORM, CODE e PRIVACY. Usar a régua deixa a revisão de segurança falar a mesma língua do mercado.", "**MASVS** organises what to verify: **STORAGE** (where data lives and how it leaks, logs included), **NETWORK** (TLS, no cleartext, pinning when the risk calls for it), **AUTH** (session, step-up and revocation decided on the server) and **RESILIENCE** (resistance to modified apps and tampered devices, always as an extra layer). The other groups are CRYPTO, PLATFORM, CODE and PRIVACY. Using the yardstick lets the security review speak the industry's language."),
     [L("Pergunte do que a medida protege: o dado guardado, o caminho, a identidade ou o próprio app?", "Ask what the measure protects: stored data, the path, the identity or the app itself?"), L("Log é um lugar onde dado fica guardado.", "A log is a place where data gets stored.")]),
   escolha(L("O app clone se dá desconto chamando a API. O Pipo quer bloquear todo celular com root. O que funciona de verdade?", "The cloned app gives itself discounts by calling the API. Pipo wants to block every rooted phone. What really works?"),
     [(L("O servidor confere Play Integrity ou App Check e decide; root vira só mais um sinal", "The server checks Play Integrity or App Check and decides; root is just another signal"), True, L("Isso: e o preço, como você viu no Mundo 8, é calculado no servidor.", "Right: and the price, as you saw in World 8, is calculated on the server.")),
      (L("Reforçar a detecção de root no app com mais checagens até ninguém conseguir burlar", "Harden root detection in the app with more checks until nobody can get around it"), False, L("Quem modificou o app remove a checagem; vira uma corrida sem fim.", "Whoever modified the app removes the check; it becomes an endless race.")),
      (L("Bloquear aparelhos com root e mostrar o motivo a quem for barrado", "Block rooted devices and show the reason to whoever is turned away"), False, L("Barra gente honesta com ROM própria, e o clone nem roda a checagem: o desconto continua.", "It turns away honest people with custom ROMs, and the clone doesn't even run the check: the discount goes on."))],
     L("Checagem **no app** é removida por quem modifica o app. **Play Integrity** (Android) e **App Check** (com App Attest no iOS) produzem um **token assinado** que o **servidor** confere: o pedido veio do app original, de um aparelho confiável? Mesmo assim é **sinal**, não garantia: o servidor combina com outros (valor, histórico) e pede mais prova só quando o risco sobe. E regra de dinheiro, como desconto, nunca depende do app.", "A check **in the app** gets removed by whoever modifies the app. **Play Integrity** (Android) and **App Check** (with App Attest on iOS) produce a **signed token** the **server** checks: did the request come from the genuine app, on a trustworthy device? Even so it's a **signal**, not a guarantee: the server combines it with others (amount, history) and asks for more proof only when risk rises. And money rules, like discounts, never depend on the app.")
     ,
     [L("Quem roda a checagem de root quando o app foi modificado?", "Who runs the root check when the app has been modified?"), L("Onde fica a decisão que um atacante não alcança?", "Where does the decision live that an attacker can't reach?")])],
  escolha(L("Caso novo: o app do posto de saúde fixou o hash do certificado folha do servidor, que é renovado a cada 90 dias com uma chave nova. O que acontece no dia da renovação, e o que fazer?", "New case: the health post app pinned the hash of the server's leaf certificate, which is renewed every 90 days with a new key. What happens on renewal day, and what should be done?"),
     [(L("Nada: o sistema aceita o certificado novo porque a autoridade que assina é a mesma", "Nothing: the system accepts the new certificate because the same authority signs it"), False, L("Com pinning, a autoridade não basta: o app exige a chave fixada, e ela mudou.", "With pinning, the authority isn't enough: the app demands the pinned key, and it changed.")),
      (L("Todo app instalado recusa o servidor; fixe o intermediário e tenha um pin reserva", "Every installed app rejects the server; pin the intermediate and keep a backup pin"), True, L("Isso: e mantenha validade nos pins e um caminho de atualização forçada.", "Right: and keep expiries on the pins and a forced-update path.")),
      (L("O app pergunta à pessoa se confia no certificado novo, como faz o navegador", "The app asks the person whether to trust the new certificate, like a browser does"), False, L("O app recusa a conexão em silêncio; ninguém é consultado.", "The app refuses the connection silently; nobody is asked."))],
     L("Fixar o **certificado folha** com renovação frequente e chave nova é marcar o dia em que o app para. Saídas: fixar a chave do **intermediário** (muda menos) junto com um **pin reserva** do próximo, manter a **mesma chave** nas renovações, pôr **validade** nos pins e ter **atualização forçada**. E vale a pergunta honesta: muitos times decidem **não fixar** e ficam com o TLS do sistema; pinning faz sentido quando o risco (pagamento, dado de saúde) paga o custo de operar a rotação.", "Pinning the **leaf certificate** with frequent renewal and a new key is scheduling the day the app stops. Ways out: pin the **intermediate's** key (it changes less) plus a **backup pin** for the next one, keep the **same key** across renewals, put an **expiry** on the pins and have a **forced update**. And it's worth asking honestly: many teams decide **not to pin** and stay with the system's TLS; pinning makes sense when the risk (payments, health data) pays for the cost of running rotation."),
     [L("O pin aponta para uma chave. O que acontece com a chave a cada 90 dias?", "The pin points at a key. What happens to the key every 90 days?"), L("Quem já tem o app instalado recebe o pin novo como?", "How do people who already have the app get the new pin?")]),
  L("O app está nas mãos de quem tem o aparelho: **segredo mora no servidor**, a identidade se prova com **passkey** ou com **step-up conferido no servidor**, integridade e root são **sinais** para o servidor decidir, e pinning só com **pin reserva e plano de rotação**.", "The app is in the hands of whoever holds the device: **secrets live on the server**, identity is proven with a **passkey** or a **step-up checked on the server**, integrity and root are **signals** for the server to decide on, and pinning only with a **backup pin and a rotation plan**."),
  [escolha(L("Uma página falsa, padaria-kora-promo.com, imita o login da padaria e chega por mensagem. O que acontece com quem entra usando passkey?", "A fake page, padaria-kora-promo.com, imitates the bakery login and arrives by message. What happens to someone who signs in with a passkey?"),
     [(L("A passkey nem é oferecida: ela fica presa ao domínio verdadeiro do app", "The passkey isn't even offered: it's bound to the app's real domain"), True, L("Isso: o navegador e o sistema só usam a passkey no domínio para o qual ela foi criada.", "Right: the browser and the system only use the passkey on the domain it was created for.")),
      (L("A passkey funciona, mas a página falsa não consegue decifrar o que recebe", "The passkey works, but the fake page can't decrypt what it receives"), False, L("Nem chega a funcionar: a assinatura é pedida só pelo domínio verdadeiro.", "It doesn't even get that far: the signature is only requested by the real domain.")),
      (L("A pessoa digita o PIN da passkey na página falsa e ele vaza como uma senha", "The person types the passkey PIN on the fake page and it leaks like a password"), False, L("O PIN ou a biometria destravam a passkey no aparelho; nunca vão para o site.", "The PIN or biometrics unlock the passkey on the device; they never go to the site."))],
     L("Com passkey não há segredo para digitar nem para vazar: a chave privada fica no aparelho ou no gerenciador de senhas, e só **assina um desafio** para o **domínio verdadeiro** (no app, ligado pelo Digital Asset Links no Android e pelos Associated Domains no iOS). Por isso resiste a phishing, o que a senha não faz.", "With a passkey there's no secret to type or leak: the private key stays on the device or password manager, and only **signs a challenge** for the **real domain** (in the app, linked through Digital Asset Links on Android and Associated Domains on iOS). That's why it resists phishing, which a password doesn't."),
     [L("Para qual endereço a passkey foi criada?", "Which address was the passkey created for?"), L("O que a pessoa digita ao usar uma passkey, e para onde isso vai?", "What does the person type when using a passkey, and where does it go?")]),
   linha(L("A auditoria achou a chave do gateway no APK com um simples `strings`. Qual linha põe o segredo dentro do app?", "The audit found the gateway key in the APK with a plain `strings`. Which line puts the secret inside the app?"),
     COD_GATEWAY, 1,
     L("`String.fromEnvironment` lê o `--dart-define` **na compilação** e grava o valor como **constante no binário**. Quem baixa o app extrai. A cobrança precisa sair do **servidor**, que guarda a chave; o app só pede ao seu backend.", "`String.fromEnvironment` reads the `--dart-define` **at compile time** and writes the value as a **constant in the binary**. Anyone who downloads the app extracts it. Charging must happen on the **server**, which keeps the key; the app only asks your backend."),
     [L("Em que momento o valor do --dart-define entra no app?", "At what moment does the --dart-define value enter the app?"), L("Procure onde a chave nasce, não onde ela é usada.", "Look for where the key is born, not where it's used.")],
     porques={6: L("O cabeçalho só usa a chave; o problema é ela existir dentro do binário.", "The header only uses the key; the problem is that it exists inside the binary."),
              7: L("Mandar o valor em centavos inteiros está certo; o problema é quem segura a chave.", "Sending the value in whole cents is right; the problem is who holds the key.")})],
  resumo=L("O saldo da padaria tem login recusado pela Apple, chave vazada, app clone com desconto e um neto que paga com o celular da avó.", "The bakery credit has a login Apple rejected, a leaked key, a cloned app with discounts and a grandson who pays with his grandmother's phone.")))

# ----- m09d: a integradora do ato 3 -----
COD_TENTAR = """class _EncomendaState extends State<TelaEncomenda> {
  final _form = GlobalKey<FormState>();
  bool _enviando = false;

  Future<void> _enviar() async {
    if (!_form.currentState!.validate()) return;
    final pedido = Pedido(
      chave: const Uuid().v4(),
      itens: carrinho.itens,
    );
    setState(() => _enviando = true);
    await repositorio.guardarEEnviar(pedido);
    if (mounted) setState(() => _enviando = false);
  }
  // O botão Enviar e o botão Tentar de novo chamam _enviar().
}"""

TOKEN_INI = """class ApiException implements Exception {
  final int status;
  const ApiException(this.status);
  @override
  String toString() => 'ApiException: HTTP $status';
}

// Servidor de login falso: cada refresh token vale UMA vez (rotação).
class Login {
  int renovacoes = 0;
  String _refreshValido = 'r0';
  Future<(String, String)> renovar(String refresh) async {
    await Future.delayed(const Duration(milliseconds: 10));
    if (refresh != _refreshValido) throw const ApiException(400); // refresh já gasto: sessão perdida
    renovacoes++;
    _refreshValido = 'r$renovacoes';
    return ('acesso$renovacoes', _refreshValido);
  }
}

class Sessao {
  final Login login;
  String acesso;
  String refresh = 'r0';
  Sessao(this.login, {this.acesso = 'vencido'});
  Future<void> renovar() async {
    final (a, r) = await login.renovar(refresh);
    acesso = a;
    refresh = r;
  }
}

// APIs falsas: aceitam só token novo; a outra recusa sempre.
Future<int> servidor(String token) async => token.startsWith('acesso') ? 200 : 401;
Future<int> sempre401(String token) async => 401;

class ClienteKora {
  final Sessao sessao;
  ClienteKora(this.sessao);

  // Chama com o token atual. Se vier 401: renova o token e tenta UMA vez de novo.
  // Várias chamadas que recebem 401 juntas precisam esperar a MESMA renovação.
  Future<String> chamar(Future<int> Function(String token) pedido) async {
    var status = await pedido(sessao.acesso);
    if (status == 401) {
      await sessao.renovar();
      status = await pedido(sessao.acesso);
    }
    if (status >= 200 && status < 300) return 'ok';
    throw ApiException(status);
  }
}
"""
TOKEN_SOL = TOKEN_INI.replace("""  Future<String> chamar(Future<int> Function(String token) pedido) async {
    var status = await pedido(sessao.acesso);
    if (status == 401) {
      await sessao.renovar();
      status = await pedido(sessao.acesso);
    }""", """  Future<void>? _renovando;

  // Uma renovação por vez: quem chega enquanto ela roda espera o mesmo Future.
  Future<void> _renovarUmaVez() {
    return _renovando ??= () async {
      try {
        await sessao.renovar();
      } finally {
        _renovando = null;
      }
    }();
  }

  Future<String> chamar(Future<int> Function(String token) pedido) async {
    final usado = sessao.acesso;
    var status = await pedido(usado);
    if (status == 401) {
      // Se outra chamada já renovou enquanto esta esperava, basta usar o token novo.
      if (sessao.acesso == usado) await _renovarUmaVez();
      status = await pedido(sessao.acesso);
    }""")
TOKEN_PREL, TOKEN_INI, TOKEN_SOL = _prel(TOKEN_INI, TOKEN_SOL, "class ClienteKora")
_registrar("token", TOKEN_PREL, TOKEN_INI)

FILA_INI = """// Da missão anterior (já prontas):
sealed class Resultado {}
class Resposta extends Resultado { final int status; Resposta(this.status); }
class SemResposta extends Resultado { final String motivo; SemResposta(this.motivo); }

bool deveRepetir(String metodo, Resultado r, {bool temChave = false}) {
  final seguro = temChave || const {'GET', 'HEAD', 'PUT', 'DELETE'}.contains(metodo);
  final temporario = switch (r) {
    SemResposta() => true,
    Resposta(status: 408 || 429 || 500 || 502 || 503 || 504) => true,
    Resposta() => false,
  };
  return seguro && temporario;
}

Duration atraso(int tentativa, double sorteio) {
  final base = 500 * (1 << (tentativa < 4 ? tentativa : 4));
  final metade = (base < 8000 ? base : 8000) ~/ 2;
  return Duration(milliseconds: metade + (sorteio * metade).floor());
}

class Pedido {
  final String chave;        // nasce com o pedido e nunca muda
  final String descricao;
  String estado = 'pendente';
  Pedido(this.chave, this.descricao);
  @override
  String toString() => '$descricao:$estado';
}

// Servidor falso: responde seguindo o roteiro e, quando ele acaba, 201.
// SemResposta('perdida') = o servidor GRAVOU, mas a resposta se perdeu no caminho.
class ApiFalsa {
  final List<Resultado> roteiro;
  final chavesRecebidas = <String>[];
  final gravados = <String>{};
  ApiFalsa(this.roteiro);
  Future<Resultado> enviar(Pedido p) async {
    chavesRecebidas.add(p.chave);
    final r = roteiro.isEmpty ? Resposta(201) : roteiro.removeAt(0);
    final gravou = switch (r) { Resposta(:final status) => status < 300, SemResposta(:final motivo) => motivo == 'perdida' };
    if (gravou) gravados.add(p.chave);
    return r;
  }
}

class RelogioFalso {
  final esperas = <int>[];
  Future<void> esperar(Duration d) async => esperas.add(d.inMilliseconds);
}

class Fila {
  final List<Pedido> todos;
  final List<Pedido> pendentes;
  final ApiFalsa api;
  final RelogioFalso relogio = RelogioFalso();
  final double Function() sorteio;
  Fila(this.todos, this.api, this.sorteio) : pendentes = [...todos];

  // Envia os pendentes EM ORDEM, sempre com a chave do próprio pedido.
  // 2xx → 'enviado', sai da fila. Erro definitivo (4xx que não é 408/429) → 'recusado', sai da fila, segue.
  // Temporário → espera atraso(tentativa, sorteio()) com o relógio e tenta de novo.
  // Depois de 4 tentativas sem sucesso, PARA: este e os seguintes ficam na fila, na ordem.
  // Devolve quantos foram enviados.
  Future<int> sincronizar() async {
    var enviados = 0;
    while (pendentes.isNotEmpty) {
      final p = pendentes.removeAt(0);
      final r = await api.enviar(p);
      if (r is Resposta && r.status < 300) {
        p.estado = 'enviado';
        enviados++;
      }
    }
    return enviados;
  }
}

// Usado pelos testes.
Fila novaFila(List<String> descricoes, List<Resultado> roteiro) =>
    Fila([for (final d in descricoes) Pedido('k-$d', d)], ApiFalsa(roteiro), () => 0);
"""
FILA_SOL = FILA_INI.replace("""  Future<int> sincronizar() async {
    var enviados = 0;
    while (pendentes.isNotEmpty) {
      final p = pendentes.removeAt(0);
      final r = await api.enviar(p);
      if (r is Resposta && r.status < 300) {
        p.estado = 'enviado';
        enviados++;
      }
    }
    return enviados;
  }""", """  Future<int> sincronizar() async {
    var enviados = 0;
    while (pendentes.isNotEmpty) {
      final p = pendentes.first;              // só sai da fila com uma resposta definitiva
      var tentativa = 0;
      var terminou = false;
      while (!terminou) {
        final r = await api.enviar(p);        // a mesma chave em todas as tentativas
        if (r is Resposta && r.status >= 200 && r.status < 300) {
          p.estado = 'enviado';
          enviados++;
          terminou = true;
        } else if (!deveRepetir('POST', r, temChave: true)) {
          p.estado = 'recusado';              // a tela avisa a pessoa
          terminou = true;
        } else if (tentativa == 3) {
          return enviados;                    // a rede não voltou: tenta na próxima sincronização
        } else {
          await relogio.esperar(atraso(tentativa, sorteio()));
          tentativa++;
        }
      }
      pendentes.removeAt(0);
    }
    return enviados;
  }""")
FILA_PREL, FILA_INI, FILA_SOL = _prel(FILA_INI, FILA_SOL, "class Fila {", fim="// Usado pelos testes.")
_registrar("fila", FILA_PREL, FILA_INI)

COD_FILA_TIRA = """while (pendentes.isNotEmpty) {
  final p = pendentes.removeAt(0);
  final r = await api.enviar(p);
  if (r is Resposta && r.status < 300) {
    p.estado = 'enviado';
  }
}"""

def _fila(descr, roteiro, mostrar):
    return f"await (() async {{ final f = novaFila({descr}, {roteiro}); final n = await f.sincronizar(); return {mostrar}; }})()"

M.append(missao("m09d", 9, L("A sexta-feira do pão de queijo", "Cheese bread Friday"), "koala",
  L("É a entrega do ato. Na próxima sexta, véspera de feriado, a padaria vai receber encomendas o dia todo, e a vila sabe como é: o sinal cai no mercado, o servidor engasga às 18h, o token da Dona Lurdes vence no meio da tarde. A Koala juntou tudo o que você consertou neste ato (formulário, banco, rede) num pedido só: a encomenda nasce validada, é guardada no aparelho com uma chave, entra numa fila e só sai dela com resposta definitiva, renovando o token uma vez quando ele vence e esperando com calma quando o servidor pede. \"Escreva, e depois me explique por quê\", diz ela.",
    "This is the act's deliverable. Next Friday, eve of a holiday, the bakery will take orders all day, and the village knows how it goes: the signal drops in the market, the server chokes at 6pm, Dona Lurdes's token expires mid-afternoon. Koala has gathered everything you fixed in this act (form, database, network) into a single order: it's born validated, stored on the device with a key, goes into a queue and only leaves it with a definitive answer, renewing the token once when it expires and waiting calmly when the server asks. \"Write it, then explain why to me\", she says."),
  L("Um **repositório offline primeiro** junta as peças: a tela grava no **banco** e observa; cada pedido carrega uma **chave de idempotência** que nasce com ele; uma **fila** envia em ordem e só remove o pedido com resposta **definitiva** (sucesso ou recusa); falhas **temporárias** esperam com **backoff e jitter** (num relógio que o teste controla, para não esperar de verdade) e, depois de um limite, a fila **para e guarda** o resto para a próxima chance; um **401** dispara **uma** renovação de token compartilhada por todas as chamadas que estavam esperando. Testar isso com um **servidor falso**, um **relógio falso** e um **sorteio fixo** torna determinístico o que na rua é caos.",
    "An **offline-first repository** brings the pieces together: the screen writes to the **database** and watches it; each order carries an **idempotency key** born with it; a **queue** sends in order and only removes an order on a **definitive** answer (success or refusal); **temporary** failures wait with **backoff and jitter** (on a clock the test controls, so nothing really waits) and, after a limit, the queue **stops and keeps** the rest for the next chance; a **401** triggers **one** token renewal shared by every call that was waiting. Testing this with a **fake server**, a **fake clock** and a **fixed random draw** makes deterministic what is chaos out on the street."),
  [termo(L("Resposta definitiva", "Definitive answer"), L("Sucesso ou recusa que não muda tentando de novo; só ela tira o pedido da fila.", "A success or a refusal that won't change by retrying; only that takes the order out of the queue.")),
   termo(L("Renovação compartilhada", "Shared renewal"), L("Um único Future de renovação que todas as chamadas com 401 esperam juntas.", "A single renewal Future that every call with a 401 awaits together.")),
   termo(L("Relógio falso", "Fake clock"), L("Objeto que registra as esperas em vez de esperar, para o teste conferir o backoff na hora.", "An object that records waits instead of waiting, so the test can check the backoff instantly."))],
  [linha(L("Na sexta de teste, uma cliente tocou em \"Tentar de novo\" depois de um timeout e recebeu duas encomendas. O repositório já repete com a chave do pedido. Qual linha causa a duplicata?", "On the test Friday, a customer tapped \"Try again\" after a timeout and got two orders. The repository already retries with the order's key. Which line causes the duplicate?"),
     COD_TENTAR, 8,
     L("A chave é criada **no toque**: cada \"Tentar de novo\" monta um **pedido novo, com chave nova**, e o servidor, com razão, vê duas operações. A chave precisa nascer **uma vez**, quando a encomenda é criada (guardada no State e no banco junto com o pedido), e o botão de tentar de novo reenvia **o mesmo pedido**. É o encontro dos três mundos: o formulário decide quando a operação nasce, o banco guarda a chave e a rede a reaproveita.", "The key is created **on tap**: each \"Try again\" builds a **new order with a new key**, and the server rightly sees two operations. The key must be born **once**, when the order is created (kept in the State and in the database with the order), and the try-again button resends **the same order**. This is where the three worlds meet: the form decides when the operation is born, the database keeps the key and the network reuses it."),
     [L("Quantas chaves existem depois de dois toques?", "How many keys exist after two taps?"), L("Procure onde a chave nasce.", "Find where the key is born.")],
     porques={6: L("Validar antes de criar o pedido está certo.", "Validating before creating the order is right."),
              13: L("O mounted protege o setState; não tem relação com a duplicata.", "mounted protects setState; it's unrelated to the duplicate.")}),
   dart(L("A fila do repositório. Escreva `sincronizar` seguindo as regras do comentário: ordem, mesma chave, resposta definitiva tira da fila, temporária espera com `atraso` no relógio falso, e depois de 4 tentativas a fila para e guarda o resto. `deveRepetir`, `atraso`, o servidor e o relógio falsos já vêm prontos no código fixo.",
          "The repository's queue. Write `sincronizar` following the rules in the comment: order, same key, a definitive answer leaves the queue, a temporary one waits with `atraso` on the fake clock, and after 4 attempts the queue stops and keeps the rest. `deveRepetir`, `atraso`, the fake server and the fake clock come ready in the fixed code."),
     FILA_INI,
     [teste(L("tudo certo de primeira", "all fine first time"), _fila("['pão', 'bolo', 'café']", "[]", "'$n ${f.pendentes} ${f.relogio.esperas}'"), "3 [] []"),
      teste(L("503 e depois sucesso, com a mesma chave", "503 then success, with the same key"), _fila("['pão', 'bolo']", "[Resposta(503)]", "'$n ${f.relogio.esperas} ${f.api.chavesRecebidas}'"), "2 [250] [k-pão, k-pão, k-bolo]"),
      teste(L("resposta perdida não duplica", "a lost answer doesn't duplicate"), _fila("['pão']", "[SemResposta('perdida')]", "'$n ${f.api.gravados.length} ${f.todos}'"), "1 1 [pão:enviado]"),
      teste(L("rede não volta: para e guarda na ordem", "the network doesn't come back: stops and keeps in order"), _fila("['pão', 'bolo']", "[SemResposta('timeout'), SemResposta('timeout'), SemResposta('timeout'), SemResposta('timeout')]", "'$n ${f.pendentes} ${f.relogio.esperas}'"), "0 [pão:pendente, bolo:pendente] [250, 500, 1000]"),
      teste(L("recusa definitiva não trava a fila", "a definitive refusal doesn't block the queue"), _fila("['pão', 'bolo']", "[Resposta(422)]", "'$n ${f.todos} ${f.pendentes}'"), "1 [pão:recusado, bolo:enviado] []"),
      teste(L("429 também espera", "429 waits too"), _fila("['pão']", "[Resposta(429), Resposta(503)]", "'$n ${f.relogio.esperas}'"), "1 [250, 500]")],
     FILA_SOL,
     L("O pedido só sai da fila com resposta **definitiva**: sucesso (enviado) ou recusa que não muda tentando (422: avisar a pessoa e seguir, para um pedido torto não prender os outros). Falha **temporária** espera e repete com a **mesma chave**, por isso a resposta perdida não grava duas vezes: o servidor reconhece a chave. Depois de 4 tentativas, a fila **para inteira**, mantendo a ordem: mandar o bolo antes do pão bagunçaria a cozinha, e insistir mais gastaria bateria à toa; a próxima sincronização (rede voltou, app abriu) continua de onde parou. O relógio falso deixa o teste conferir 250, 500, 1000 ms sem esperar nada.", "An order only leaves the queue on a **definitive** answer: success (sent) or a refusal that won't change by retrying (422: tell the person and move on, so one bad order doesn't hold up the rest). A **temporary** failure waits and retries with the **same key**, which is why the lost answer doesn't save twice: the server recognises the key. After 4 attempts, the **whole queue stops**, keeping the order: sending the cake before the bread would muddle the kitchen, and pushing on would waste battery; the next sync (network back, app opened) carries on where it left off. The fake clock lets the test check 250, 500, 1000 ms without waiting at all."),
     [L("O pedido só sai da fila com resposta definitiva: olhe o primeiro sem remover e tente quantas vezes o limite deixar.", "An order only leaves the queue on a definitive answer: look at the first without removing it and try as many times as the limit allows."), L("Três saídas por tentativa: sucesso, recusa definitiva (deveRepetir diz não) e limite atingido. Nas outras, espere no relógio falso antes de tentar de novo.", "Three ways out per attempt: success, definitive refusal (deveRepetir says no) and limit reached. Otherwise, wait on the fake clock before trying again.")]),
   dart(L("O token da Dona Lurdes vence no meio da tarde, quando o app dispara cinco chamadas juntas. O servidor de login gasta o refresh token a cada uso. Conserte `chamar` para que todas as chamadas com 401 esperem **uma só** renovação, e para que uma API que recusa sempre não vire laço.",
          "Dona Lurdes's token expires mid-afternoon, just as the app fires five calls at once. The login server spends the refresh token on every use. Fix `chamar` so that every call with a 401 awaits **a single** renewal, and so that an API that always refuses doesn't become a loop."),
     TOKEN_INI,
     [teste(L("uma chamada com token vencido", "one call with an expired token"), "await (() async { final s = Sessao(Login()); final r = await ClienteKora(s).chamar(servidor); return '$r ${s.login.renovacoes}'; })()", "ok 1"),
      teste(L("cinco chamadas juntas, uma renovação", "five calls together, one renewal"), "await (() async { final s = Sessao(Login()); final c = ClienteKora(s); final r = await Future.wait([for (var i = 0; i < 5; i++) c.chamar(servidor)]); return '$r ${s.login.renovacoes}'; })()", "[ok, ok, ok, ok, ok] 1"),
      teste(L("token bom não renova", "a good token doesn't renew"), "await (() async { final s = Sessao(Login(), acesso: 'acesso0'); final r = await ClienteKora(s).chamar(servidor); return '$r ${s.login.renovacoes}'; })()", "ok 0"),
      teste(L("depois de renovar, a próxima usa o token novo", "after renewing, the next call uses the new token"), "await (() async { final s = Sessao(Login()); final c = ClienteKora(s); await c.chamar(servidor); await c.chamar(servidor); return s.login.renovacoes; })()", "1"),
      teste(L("API que recusa sempre: um erro, sem laço", "an API that always refuses: one error, no loop"), "await (() async { final s = Sessao(Login()); try { await ClienteKora(s).chamar(sempre401); return 'passou'; } on ApiException catch (e) { return '$e ${s.login.renovacoes}'; } })()", "ApiException: HTTP 401 1")],
     TOKEN_SOL,
     L("Renovar é um **recurso compartilhado**: a primeira chamada com 401 cria o Future da renovação e guarda em `_renovando`; as outras encontram o campo preenchido (`??=`) e **esperam o mesmo Future**; o `finally` limpa o campo para a próxima vez que o token vencer. Comparar o token **usado** com o atual evita renovar de novo quando outra chamada já renovou. E tentar **uma** vez depois de renovar impede o laço infinito com uma API que recusa sempre: aí o problema é outro (permissão, conta bloqueada) e a pessoa precisa saber. No app de verdade, se a renovação falhar (refresh vencido), o caminho é limpar o cofre e pedir login.", "Renewing is a **shared resource**: the first call with a 401 creates the renewal Future and stores it in `_renovando`; the others find the field filled (`??=`) and **await the same Future**; `finally` clears the field for the next time the token expires. Comparing the token **used** with the current one avoids renewing again when another call already did. And trying **once** after renewing prevents an infinite loop with an API that always refuses: then the problem is something else (permission, blocked account) and the person needs to know. In the real app, if renewal fails (expired refresh), the path is to clear the vault and ask for a login."),
     [L("Renovar é um recurso compartilhado: a primeira chamada com 401 inicia a renovação, e as outras esperam o mesmo Future.", "Renewing is a shared resource: the first call with a 401 starts the renewal, and the others await the same Future."), L("Guarde qual token a chamada usou: se ela voltou com 401 e o token já mudou, outra chamada renovou. E tente só uma vez depois de renovar.", "Keep which token the call used: if it came back with a 401 and the token has already changed, another call renewed it. And try only once after renewing.")]),
   ordenar(L("Ponha em ordem a vida de uma encomenda feita no mercado sem sinal, até chegar à padaria.", "Put in order the life of an order placed in the market with no signal, until it reaches the bakery."),
     [L("O formulário valida e a encomenda nasce com uma chave única", "The form validates and the order is born with a unique key"),
      L("O repositório grava a encomenda no banco como pendente, com a chave", "The repository writes the order to the database as pending, with the key"),
      L("A tela, que observa o banco, mostra \"Aguardando sinal para enviar\"", "The screen, which watches the database, shows \"Waiting for signal to send\""),
      L("O sinal volta e a fila envia o pedido com a chave", "The signal returns and the queue sends the order with the key"),
      L("Chega 401: uma renovação de token, e o pedido vai de novo com a mesma chave", "A 401 arrives: one token renewal, and the order goes again with the same key"),
      L("Chega 201: o banco marca enviado e a tela troca o aviso por \"Encomenda recebida\"", "A 201 arrives: the database marks it sent and the screen swaps the notice for \"Order received\"")],
     L("A operação **nasce uma vez** (formulário), **vive no banco** (sobrevive a app fechado e tela trocada), **viaja pela fila** com a mesma chave e só **termina** com resposta definitiva. A tela não espera a rede: ela mostra o banco.", "The operation is **born once** (form), **lives in the database** (surviving a closed app or a changed screen), **travels through the queue** with the same key and only **ends** on a definitive answer. The screen doesn't wait for the network: it shows the database."),
     [L("O que acontece antes de qualquer rede?", "What happens before any network?"), L("A chave nasce antes de ser gravada e é a mesma em toda viagem.", "The key is born before it's stored and is the same on every trip.")]),
   escolha(L("A encomenda da Dona Lurdes ficou na fila porque o servidor engasgou. O que a tela deve dizer a ela?", "Dona Lurdes's order stayed in the queue because the server choked. What should the screen tell her?"),
     [(L("\"Erro ao enviar a encomenda. Tente novamente.\" com um botão de tentar", "\"Error sending the order. Please try again.\" with a retry button"), False, L("Ela tentaria de novo à mão, e o pedido já está guardado e vai sozinho.", "She'd retry by hand, and the order is already stored and will go by itself.")),
      (L("\"Guardamos sua encomenda. Ela será enviada assim que a padaria responder.\"", "\"We've saved your order. It'll be sent as soon as the bakery's system responds.\""), True, L("Isso: diz o que aconteceu, o que vai acontecer e que ela não precisa fazer nada.", "Right: it says what happened, what will happen and that she needn't do anything.")),
      (L("Nada: a fila resolve sozinha, e um aviso só deixaria a cliente preocupada à toa", "Nothing: the queue sorts itself out, and a notice would only worry the customer needlessly"), False, L("Silêncio faz a pessoa achar que a padaria recebeu, e ela pode ir buscar um pão que ninguém assou.", "Silence makes her think the bakery received it, and she may go to collect bread nobody baked."))],
     L("Offline primeiro pede **honestidade de estado**: pendente não é enviado, e enviado não é recebido. A mensagem boa diz **o que já está garantido** (guardado), **o que falta** (enviar) e **se a pessoa precisa agir** (não). Quando a fila desistir por hoje, aí sim um aviso pede atenção.", "Offline first calls for **honest state**: pending isn't sent, and sent isn't received. A good message says **what's already guaranteed** (saved), **what's left** (sending) and **whether the person needs to act** (no). When the queue gives up for the day, that's when a notice asks for attention."),
     [L("A encomenda está perdida?", "Is the order lost?"), L("Ela precisa fazer alguma coisa?", "Does she need to do anything?")]),
   multipla(L("A Koala quer saber, na segunda-feira, como a fila se comportou na sexta. O que o app pode registrar nos logs sem ferir a LGPD?", "On Monday, Koala wants to know how the queue behaved on Friday. What can the app log without breaching the LGPD?"),
     [(L("O status de cada tentativa e quantas tentativas cada pedido levou", "The status of each attempt and how many attempts each order took"), True),
      (L("O tempo entre a criação do pedido e o envio confirmado", "The time between creating the order and confirmed sending"), True),
      (L("A chave de idempotência, que é um UUID sem dado pessoal", "The idempotency key, which is a UUID with no personal data"), True),
      (L("O nome, o telefone e o endereço da cliente, para achar o pedido depois", "The customer's name, phone and address, to find the order later"), False),
      (L("O token de acesso, para reproduzir a chamada que falhou", "The access token, to reproduce the failed call"), False)],
     L("Logs servem para entender o **comportamento**: status, tentativas, tempos e um identificador **opaco** (a chave) bastam para cruzar com o servidor. Dados pessoais em log viram cópia espalhada e difícil de apagar (LGPD, princípio da necessidade), e token em log é credencial vazada.", "Logs are for understanding **behaviour**: statuses, attempts, timings and an **opaque** identifier (the key) are enough to cross-check with the server. Personal data in logs becomes a scattered copy that's hard to delete (LGPD, necessity principle), and a token in a log is a leaked credential."),
     [L("Para entender a fila, você precisa saber quem é a cliente?", "To understand the queue, do you need to know who the customer is?"), L("O que alguém faria com um token achado num log?", "What would someone do with a token found in a log?")])],
  escolha(L("Desafio: com rede lenta, a cliente envia a encomenda, sai da tela antes da resposta, o app quebra com \"setState() called after dispose()\" e a encomenda some. Qual desenho resolve as duas coisas, e por quê?", "Challenge: on a slow network, the customer sends the order, leaves the screen before the answer, the app crashes with \"setState() called after dispose()\" and the order vanishes. Which design fixes both, and why?"),
     [(L("Pôr if (mounted) antes de cada setState da tela de encomenda e deixar o resto como está", "Add if (mounted) before every setState on the order screen and leave the rest as is"), False, L("Some o erro, mas a encomenda continua presa a uma tela que morreu.", "The error goes, but the order is still tied to a screen that died.")),
      (L("Impedir a cliente de sair da tela até a resposta chegar, bloqueando o botão voltar", "Stop the customer leaving the screen until the answer arrives, blocking the back button"), False, L("Prende a pessoa por causa da rede, e se o sistema fechar o app a encomenda some igual.", "It traps the person because of the network, and if the system kills the app the order vanishes anyway.")),
      (L("O repositório grava e envia pela fila; a tela apenas observa o banco, com mounted", "The repository saves and sends via the queue; the screen just watches, with mounted"), True, L("Isso: a operação vive mais que a tela, e a tela que sumiu só para de ouvir.", "Right: the operation outlives the screen, and a screen that's gone just stops listening."))],
     L("Os dois sintomas têm a mesma causa: a **operação pertencia à tela**. Quando ela é do **repositório** (banco + fila), sair da tela não cancela nada: a encomenda segue na fila e chega. A tela vira **observadora**: ao sair, cancela a inscrição no Stream; e o `mounted` protege o que ainda depende dela. Esse é o raciocínio que a Koala queria ouvir: estado de negócio mora fora da árvore de widgets.", "Both symptoms have the same cause: the **operation belonged to the screen**. When it belongs to the **repository** (database + queue), leaving the screen cancels nothing: the order carries on in the queue and arrives. The screen becomes an **observer**: on leaving, it cancels its Stream subscription; and `mounted` protects whatever still depends on it. That's the reasoning Koala wanted to hear: business state lives outside the widget tree."),
     [L("Quem deveria ser dono da encomenda: a tela ou o repositório?", "Who should own the order: the screen or the repository?"), L("O que acontece com a encomenda se o sistema fechar o app?", "What happens to the order if the system kills the app?")]),
  L("Ato 3 numa frase: a operação **nasce uma vez** com chave, **vive no banco**, **viaja numa fila** que só esvazia com resposta definitiva, espera com **backoff e jitter**, renova o token **uma vez para todos**, e a tela só **observa e diz a verdade**.", "Act 3 in a sentence: the operation is **born once** with a key, **lives in the database**, **travels in a queue** that only empties on a definitive answer, waits with **backoff and jitter**, renews the token **once for everyone**, and the screen only **watches and tells the truth**."),
  [escolha(L("Na sua fila, por que parar tudo depois de 4 tentativas, em vez de pular o pedido com problema e mandar os seguintes?", "In your queue, why stop everything after 4 attempts, instead of skipping the problem order and sending the next ones?"),
     [(L("Falha temporária pega todos; pular gasta bateria e bagunça a ordem", "A temporary failure hits everyone; skipping wastes battery and order"), True, L("Isso: se o servidor está fora para um, está para todos; a ordem importa para a cozinha.", "Right: if the server is down for one, it's down for all; order matters to the kitchen.")),
      (L("Porque a chave só funciona com um pedido de cada vez", "Because the key only works with one order at a time"), False, L("A chave funciona em qualquer ordem; o motivo é a falha compartilhada e a ordem da cozinha.", "The key works in any order; the reason is the shared failure and the kitchen's order.")),
      (L("Porque pular o pedido faria a chave dele vencer no servidor", "Because skipping it would make that order's key expire on the server"), False, L("Chaves costumam valer horas ou dias; o motivo é a falha compartilhada e a ordem da cozinha.", "Keys usually last hours or days; the reason is the shared failure and the kitchen's order."))],
     L("Recusa **definitiva** é do pedido (pula e avisa); falha **temporária** é do caminho (para e espera a próxima chance).", "A **definitive** refusal belongs to the order (skip and notify); a **temporary** failure belongs to the path (stop and wait for the next chance)."),
     [L("O 503 é culpa do pedido ou do servidor?", "Is the 503 the order's fault or the server's?"), L("A cozinha precisa receber na ordem.", "The kitchen needs them in order.")]),
   escolha(L("O Pipo quer testar a fila com esperas reais de 1, 2 e 4 segundos, \"para ser de verdade\". O que a Koala responde?", "Pipo wants to test the queue with real 1, 2 and 4 second waits, \"to be realistic\". What does Koala answer?"),
     [(L("Que fica lento e instável; relógio e sorteio falsos conferem o mesmo na hora", "It gets slow and flaky; a fake clock and draw check the same instantly"), True, L("Isso: o comportamento (quais esperas, em que ordem) é o que importa, não o tempo de parede.", "Right: the behaviour (which waits, in what order) is what matters, not wall-clock time.")),
      (L("Que está certo, porque só esperas reais pegam os defeitos de backoff", "That he's right, because only real waits catch backoff bugs"), False, L("A conta do backoff aparece inteira na lista de esperas do relógio falso.", "The backoff calculation shows up in full in the fake clock's list of waits.")),
      (L("Que o melhor é tirar o backoff durante os testes, para eles passarem rápido", "That it's best to remove backoff during tests, so they pass quickly"), False, L("Aí o teste não confere o backoff que vai para produção.", "Then the test doesn't check the backoff that goes to production."))],
     L("**Injetar** relógio e acaso torna o teste **rápido e determinístico** sem tirar o que vai para produção.", "**Injecting** the clock and randomness makes the test **fast and deterministic** without removing what goes to production."),
     [L("O que o teste precisa conferir: o tempo passar ou as esperas certas?", "What does the test need to check: time passing or the right waits?"), L("Teste que depende do relógio da máquina falha às vezes.", "A test that depends on the machine's clock sometimes fails.")]),
   linha(L("Um 503 no meio da sexta e o pedido do pão sumiu da fila sem ter sido enviado. Qual linha?", "A 503 in the middle of Friday and the bread order vanished from the queue without being sent. Which line?"),
     COD_FILA_TIRA, 2,
     L("O pedido sai da fila **antes** da resposta. Com um 503, ele não é marcado como enviado e também não volta: sumiu. Olhe o primeiro com `pendentes.first` e remova só com resposta **definitiva**, como na sua fila.", "The order leaves the queue **before** the answer. With a 503, it isn't marked as sent and doesn't come back either: it's gone. Look at the first with `pendentes.first` and remove it only on a **definitive** answer, as in your queue."),
     [L("Em que linha o pedido deixa a fila?", "On which line does the order leave the queue?"), L("O que acontece com ele se a resposta não for 2xx?", "What happens to it if the answer isn't 2xx?")],
     porques={3: L("Enviar com a chave do próprio pedido está certo.", "Sending with the order's own key is right."),
              4: L("Só marcar enviado com 2xx está certo; o problema é que o pedido já saiu da fila antes.", "Only marking it sent on 2xx is right; the problem is the order already left the queue.")})],
  resumo=L("A entrega do ato: encomendas que sobrevivem a sinal ruim, servidor engasgado e token vencido.", "The act's deliverable: orders that survive bad signal, a choking server and an expired token."),
  desafio=True))


# código fixo: vai para o prelúdio (a pessoa lê, não edita; redefinir não compila)
for _m in M:
    for _ex in [*_m["etapas"], _m["transf"], *_m["revisao"]]:
        if isinstance(_ex.get("inicial"), str) and _ex["inicial"] in PRELUDIOS:
            _ex["preludio"] = PRELUDIOS[_ex["inicial"]]
