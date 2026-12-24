"""Ato 1 · Descobrir, mundo 3 (Dart): o mundo em que a pessoa mais escreve código.
m03a tipos e null safety · m03b dinheiro e coleções · m03c classes e modelagem · m03d assíncrono (integradora do ato)."""
from conteudo import *

M = []

# ---------- trechos de domínio reaproveitados nos exercícios ----------
PRODUTO = """class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({required this.id, required this.nome, required this.precoCentavos});
}"""

ITEM = """class ItemCarrinho {
  final Produto produto;
  final int quantidade;
  const ItemCarrinho(this.produto, this.quantidade);
}"""

VITRINE = """const pao = Produto(id: 'pao', nome: 'Pão francês', precoCentavos: 85);
const sonho = Produto(id: 'sonho', nome: 'Sonho', precoCentavos: 650);
const cafe = Produto(id: 'cafe', nome: 'Café', precoCentavos: 420);"""

HORARIO = """class Horario {
  final String linha;
  final DateTime saida;
  const Horario(this.linha, this.saida);
}

DateTime h(int hora, int minuto) => DateTime(2026, 12, 23, hora, minuto);"""

CARGA = """sealed class Carga<T> {}

class Carregando<T> extends Carga<T> {}

class Falhou<T> extends Carga<T> {
  final String mensagem;
  Falhou(this.mensagem);
}

class Vazio<T> extends Carga<T> {}

class Pronto<T> extends Carga<T> {
  final T dados;
  Pronto(this.dados);
}"""

API = """abstract interface class ApiKora {
  Future<List<Horario>> horarios(String linha);
}"""

def dartp(preludio, *a, **k):
    """dart() com código fixo (preludio): dublês e apoio que os testes usam e a pessoa não edita."""
    return dart(*a, preludio=preludio, **k)


RECUSA_FN = """bool recusa(int Function(int, int) f, int total, int porcento) {
  try {
    f(total, porcento);
    return false;
  } on ArgumentError {
    return true;
  }
}"""

RECUSA = "(() {{ try {{ {chamada}; return 'aceitou'; }} on ArgumentError {{ return 'recusou'; }} }})()"


# ======================= m03a · tipos, null safety e funções =======================
PACIENTE = """class Paciente {
  final String nome;
  final String? telefone;
  const Paciente({required this.nome, this.telefone});
}"""

M.append(missao("m03a", 3, L("O cadastro que quebra com nulo", "The sign-up that breaks on null"), "pipo",
  L("O Pipo fez a ficha do paciente do posto de saúde em Dart e, no primeiro teste, o app fechou: **Null check operator used on a null value**. O paciente não tinha telefone, e o código jurava que tinha. Logo depois, uma consulta foi marcada para o dia “14h”. A Koala abre o arquivo: hoje você vai **escrever** as funções da ficha do jeito que o compilador consegue proteger.",
    "Pipo wrote the health centre's patient record in Dart and, on the first test, the app crashed: **Null check operator used on a null value**. The patient had no phone number, and the code swore they did. Shortly afterwards, an appointment was booked for the day “2pm”. Koala opens the file: today you'll **write** the record's functions in a way the compiler can protect."),
  L("No Dart, todo valor tem **tipo**, e por padrão **nenhum tipo aceita null**: `String` nunca é nulo; `String?` pode ser, e o compilador obriga a tratar antes de usar. `??` dá um valor reserva, `?.` só chama se não for nulo, e `!` diz “confie em mim”: se for nulo, o app quebra na hora. Dentro de um `if (x != null)` o compilador **promove** uma variável local para o tipo sem `?` (campos públicos não são promovidos: copie para uma variável local). **final** é atribuído uma vez; **const** é calculado na compilação. Parâmetros **nomeados** com **required** e tipos certos (`DateTime`, não dois textos) transformam erro de lógica em erro de compilação. Dado de fora (formulário, API) sempre chega como texto ou `dynamic`: converta com `int.tryParse` e padrões, nunca com `!` ou `as`.",
    "In Dart every value has a **type**, and by default **no type accepts null**: `String` is never null; `String?` can be, and the compiler forces you to handle it before use. `??` provides a fallback, `?.` only calls if it isn't null, and `!` says “trust me”: if it is null, the app crashes on the spot. Inside an `if (x != null)` the compiler **promotes** a local variable to the type without `?` (public fields aren't promoted: copy them into a local variable). **final** is assigned once; **const** is computed at compile time. **Named** parameters with **required** and the right types (`DateTime`, not two strings) turn logic errors into compile errors. Outside data (forms, APIs) always arrives as text or `dynamic`: convert it with `int.tryParse` and patterns, never with `!` or `as`."),
  [termo(L("Null safety", "Null safety"), L("Regra do Dart: só tipos com ? aceitam null, e o compilador cobra o tratamento.", "Dart's rule: only types with ? accept null, and the compiler demands handling it.")),
   termo(L("Promoção de tipo", "Type promotion"), L("Depois de testar que uma variável local não é nula, o compilador passa a tratá-la como não anulável.", "After checking that a local variable isn't null, the compiler treats it as non-nullable.")),
   termo(L("Operador !", "The ! operator"), L("Afirma que o valor não é nulo; se for, lança erro em tempo de execução.", "Asserts the value isn't null; if it is, it throws at runtime.")),
   termo(L("Parâmetro nomeado", "Named parameter"), L("Parâmetro passado pelo nome (paciente: 'Ana'); com required, não dá para esquecer.", "A parameter passed by name (paciente: 'Ana'); with required, it can't be forgotten."))],
  [escolha(L("A ficha tem nome (sempre) e telefone (às vezes). Qual modelo conta a verdade sobre o telefone?", "The record has a name (always) and a phone number (sometimes). Which model tells the truth about the phone?"),
     [(L("final String? telefone; com this.telefone opcional no construtor", "final String? telefone; with this.telefone optional in the constructor"), True, L("Isso: o ? deixa o null entrar, e o compilador cobra o tratamento em todo lugar que usar.", "Yes: the ? lets null in, and the compiler demands handling wherever it's used.")),
      (L("final String telefone; com this.telefone = '' como valor padrão", "final String telefone; with this.telefone = '' as the default value"), False, L("Texto vazio finge que existe um telefone; cada tela precisa lembrar de conferir.", "Empty text pretends there's a phone number; every screen has to remember to check.")),
      (L("late final String telefone; preenchido quando o paciente informar", "late final String telefone; filled in later, when the patient provides it"), False, L("late adia a checagem para a execução: ler antes de preencher quebra o app.", "late postpones the check to runtime: reading before it's filled in crashes the app."))],
     L("Ausência de valor se modela com **tipo anulável** (`String?`). Texto vazio esconde a ausência, e **late** só adia a promessa de que haverá um valor, trocando um aviso do compilador por um travamento.",
       "A missing value is modelled with a **nullable type** (`String?`). Empty text hides the absence, and **late** only postpones the promise that there will be a value, swapping a compiler warning for a crash."),
     [L("Qual delas deixa o null entrar de forma explícita?", "Which one lets null in explicitly?"),
      L("Procure o ponto de interrogação no tipo.", "Look for the question mark in the type.")]),
   linha(L("Qual linha fecha o app quando o paciente não tem telefone?", "Which line crashes the app when the patient has no phone?"),
     PACIENTE + "\n\nString contato(Paciente p) {\n  final numero = p.telefone!;\n  return '${p.nome}: $numero';\n}",
     8,
     L("O `!` em **p.telefone!** afirma que o telefone existe. Para um paciente sem telefone, isso lança **Null check operator used on a null value**. O tipo `String?` na linha 3 está certo: é a verdade sobre o dado. O defeito é desmentir o tipo.",
       "The `!` in **p.telefone!** asserts the phone exists. For a patient without one, it throws **Null check operator used on a null value**. The `String?` type on line 3 is right: it's the truth about the data. The fault is contradicting the type."),
     [L("Procure o operador que silencia o compilador.", "Look for the operator that silences the compiler."),
      L("Procure o ponto em que o código promete ao compilador que o valor nunca é nulo.", "Look for the spot where the code promises the compiler the value is never null.")],
     porques={3: L("Declarar como String? está certo: é a verdade sobre o dado.", "Declaring it String? is right: it's the truth about the data."),
              9: L("A interpolação só roda se a linha anterior não quebrar.", "The interpolation only runs if the previous line doesn't crash.")}),
   dartp(PACIENTE, L("Corrija `contato` sem usar `!`: devolva `\"Ana: 99999-0000\"`, ou `\"Ana: sem telefone\"` quando o telefone for nulo **ou** só tiver espaços. Tire os espaços das pontas do número.",
          "Fix `contato` without using `!`: return `\"Ana: 99999-0000\"`, or `\"Ana: sem telefone\"` when the phone is null **or** only spaces. Trim the spaces at the ends of the number."),
     """// Devolve "Ana: 99999-0000", ou "Ana: sem telefone" quando o telefone
// é nulo ou só tem espaços. Tire os espaços das pontas.
String contato(Paciente p) {
  final numero = p.telefone!;
  return '${p.nome}: $numero';
}
""",
     [teste(L("Com telefone", "With a phone"), "contato(const Paciente(nome: 'Ana', telefone: '99999-0000'))", "Ana: 99999-0000"),
      teste(L("Sem telefone (null)", "No phone (null)"), "contato(const Paciente(nome: 'Lurdes'))", "Lurdes: sem telefone"),
      teste(L("Telefone só com espaços", "Phone that is only spaces"), "contato(const Paciente(nome: 'Rui', telefone: '   '))", "Rui: sem telefone"),
      teste(L("Espaços nas pontas", "Spaces at the ends"), "contato(const Paciente(nome: 'Bia', telefone: ' 3333-1111 '))", "Bia: 3333-1111")],
     """String contato(Paciente p) {
  final numero = p.telefone?.trim() ?? '';
  if (numero.isEmpty) return '${p.nome}: sem telefone';
  return '${p.nome}: $numero';
}
""",
     L("`p.telefone?.trim()` só chama `trim` se houver telefone e dá `null` caso contrário; `?? ''` transforma a ausência em texto vazio, e um único `isEmpty` cobre os dois casos (nulo e só espaços). Formulários de verdade mandam `'   '` o tempo todo: tratar só o null deixaria passar um contato vazio.",
       "`p.telefone?.trim()` only calls `trim` if there's a phone and gives `null` otherwise; `?? ''` turns the absence into empty text, and a single `isEmpty` covers both cases (null and only spaces). Real forms send `'   '` all the time: handling only null would let an empty contact through."),
     [L("Comece com `p.telefone?.trim()`: o que ele dá quando não há telefone?", "Start with `p.telefone?.trim()`: what does it give when there's no phone?"),
      L("Transforme a ausência em texto vazio com o operador de valor padrão; aí um único teste cobre o nulo e o telefone só com espaços.", "Turn the absence into empty text with the default-value operator; then a single check covers null and a phone that is only spaces.")],
     proibe=[regra_codigo(r"[\w)\]]!(?!=)", "Sem `!` (afirmar que não é nulo).", "No `!` (asserting non-null).")]),
   escolha(L("O que este código imprime?", "What does this code print?"),
     [(L("Lurdes · null · 0", "Lurdes · null · 0"), False, L("O ?? troca o null pelo texto reserva.", "?? replaces null with the fallback text.")),
      (L("Lurdes · sem telefone · 0", "Lurdes · sem telefone · 0"), True, L("Isso: ?? troca o nulo, e ?.length devolve null, trocado por 0.", "Yes: ?? replaces the null, and ?.length returns null, replaced by 0.")),
      (L("Lurdes · sem telefone · 12", "Lurdes · sem telefone · 12"), False, L("O length é do telefone (nulo), não do texto reserva.", "The length is of the phone (null), not of the fallback text."))],
     L("`p.telefone ?? 'sem telefone'` dá o reserva. `p.telefone?.length` não chama length em null: devolve null, e o `?? 0` vira 0. Encadear `?.` e `??` é o jeito idiomático de ler dados opcionais.",
       "`p.telefone ?? 'sem telefone'` gives the fallback. `p.telefone?.length` doesn't call length on null: it returns null, and `?? 0` turns it into 0. Chaining `?.` and `??` is the idiomatic way to read optional data."),
     [L("Faça as duas contas separadamente.", "Work out the two expressions separately."),
      L("?.length num null dá null.", "?.length on null gives null.")],
     contexto=codigo("void main() {\n  const p = Paciente(nome: 'Lurdes');\n  final tel = p.telefone ?? 'sem telefone';\n  final tamanho = p.telefone?.length ?? 0;\n  print('${p.nome} · $tel · $tamanho');\n}")),
   dart(L("O Pipo chamou `marcar('Ana', '14h', '12/03')` e o app marcou para o dia “14h”. Reescreva com **parâmetros nomeados**: `paciente` e `quando` (um `DateTime`) obrigatórios, `especialidade` opcional com padrão `'clínica geral'`. Formato: `\"Ana · 12/03 às 14:05 · clínica geral\"`, com dia, mês, hora e minuto sempre em 2 dígitos.",
          "Pipo called `marcar('Ana', '14h', '12/03')` and the app booked it for the day “14h”. Rewrite it with **named parameters**: `paciente` and `quando` (a `DateTime`) required, `especialidade` optional with `'clínica geral'` as the default. Format: `\"Ana · 12/03 às 14:05 · clínica geral\"`, with day, month, hour and minute always in 2 digits."),
     """// Hoje: posicional e com textos. Trocar dia e hora compila e está errado.
String marcar(String paciente, String dia, String hora) {
  return '$paciente · $dia às $hora';
}
""",
     [teste(L("Padrão de especialidade", "Default speciality"), "marcar(paciente: 'Ana', quando: DateTime(2027, 3, 12, 14, 5))", "Ana · 12/03 às 14:05 · clínica geral"),
      teste(L("Com especialidade e zeros à esquerda", "With speciality and leading zeros"), "marcar(quando: DateTime(2027, 1, 5, 8, 0), paciente: 'Caio', especialidade: 'pediatria')", "Caio · 05/01 às 08:00 · pediatria"),
      teste(L("Fim do ano", "End of the year"), "marcar(paciente: 'Rui', quando: DateTime(2026, 12, 30, 16, 45))", "Rui · 30/12 às 16:45 · clínica geral")],
     """String doisDigitos(int n) => n.toString().padLeft(2, '0');

String marcar({
  required String paciente,
  required DateTime quando,
  String especialidade = 'clínica geral',
}) {
  final dia = '${doisDigitos(quando.day)}/${doisDigitos(quando.month)}';
  final hora = '${doisDigitos(quando.hour)}:${doisDigitos(quando.minute)}';
  return '$paciente · $dia às $hora · $especialidade';
}
""",
     L("Com `{required String paciente, required DateTime quando}`, a chamada precisa dizer `paciente:` e `quando:`, em qualquer ordem, e não compila se faltar um. O `DateTime` impede “14h” no lugar da data. `padLeft(2, '0')` resolve o “8:0” que aparece quando se interpola o número direto. Valor padrão (`= 'clínica geral'`) dispensa o `?` e o tratamento de null.",
       "With `{required String paciente, required DateTime quando}`, the call must say `paciente:` and `quando:`, in any order, and won't compile if one is missing. `DateTime` rules out “2pm” in place of the date. `padLeft(2, '0')` fixes the “8:0” you get by interpolating the number directly. A default value (`= 'clínica geral'`) removes the need for `?` and null handling."),
     [L("Parâmetros nomeados ficam entre chaves: `marcar({required String paciente, ...})`.", "Named parameters go inside braces: `marcar({required String paciente, ...})`."),
      L("Dia, mês, hora e minuto de um dígito precisam de zero à esquerda: procure no String um método que completa o texto até um tamanho.", "Single-digit day, month, hour and minute need a leading zero: look for a String method that pads text to a length.")]),
   classificar(L("final ou const? Diga o que cada declaração pode ser.", "final or const? Say what each declaration can be."),
     [("const", L("Pode ser const", "Can be const")), ("final", L("Só final", "Only final"))],
     [(L("const taxaEntrega = 500; // centavos", "const taxaEntrega = 500; // cents"), "const"),
      (L("final agora = DateTime.now();", "final agora = DateTime.now();"), "final"),
      (L("const espaco = SizedBox(height: 16);", "const espaco = SizedBox(height: 16);"), "const"),
      (L("final pedido = await api.buscarPedido(id);", "final pedido = await api.buscarPedido(id);"), "final"),
      (L("const dias = ['seg', 'ter', 'qua'];", "const dias = ['seg', 'ter', 'qua'];"), "const"),
      (L("final p = Paciente(nome: campoNome.text);", "final p = Paciente(nome: campoNome.text);"), "final")],
     L("**const** exige que tudo seja conhecido **ao compilar**: números, textos, listas literais e objetos com construtor const e argumentos const. A hora atual, a resposta de uma API e o que a pessoa digitou só existem **ao rodar**: são **final**, mesmo que o construtor seja const. No Flutter, widgets const não são recriados a cada build.",
       "**const** requires everything to be known **at compile time**: numbers, strings, literal lists and objects with a const constructor and const arguments. The current time, an API response and what the person typed only exist **at runtime**: they're **final**, even if the constructor is const. In Flutter, const widgets aren't recreated on every build."),
     [L("O valor existe antes de o app rodar?", "Does the value exist before the app runs?"),
      L("Relógio, rede e o que a pessoa digita são de tempo de execução.", "Clock, network and what the person types are runtime.")]),
   escolha(L("O Pipo declarou `late final Paciente paciente;` no State e preenche no initState depois de um await. A tela pisca vermelha às vezes. Por quê?", "Pipo declared `late final Paciente paciente;` in the State and fills it in initState after an await. The screen sometimes flashes red. Why?"),
     [(L("O build roda antes do await terminar e lê o campo late ainda sem valor", "build runs before the await ends and reads the late field while it has no value"), True, L("Isso: LateInitializationError; o tipo devia ser Paciente? com estado de carregando.", "Yes: LateInitializationError; the type should be Paciente? with a loading state.")),
      (L("late final não pode ser usado em State; o compilador devia avisar", "late final can't be used in a State; the compiler should warn"), False, L("Pode; o problema é ler antes de atribuir.", "It can; the problem is reading before assigning.")),
      (L("O initState não espera o await e o late final é atribuído duas vezes, o que lança erro", "initState doesn't wait for the await and the late final is assigned twice, which throws"), False, L("A atribuição acontece uma vez só, depois do await; o erro é ler antes dela.", "The assignment happens only once, after the await; the error is reading before it."))],
     L("**late** troca a checagem do compilador por uma checagem em tempo de execução. Se o build acontece antes da atribuição (e acontece: o primeiro quadro não espera a rede), sai **LateInitializationError**. Dado que chega depois é **anulável**, e a tela mostra “carregando” enquanto é null.",
       "**late** swaps the compiler's check for a runtime check. If build happens before the assignment (and it does: the first frame doesn't wait for the network), you get **LateInitializationError**. Data that arrives later is **nullable**, and the screen shows “loading” while it's null."),
     [L("O primeiro quadro espera a rede?", "Does the first frame wait for the network?"),
      L("late só funciona se a atribuição vier antes da leitura.", "late only works if the assignment comes before the read.")]),
   dart(L("O campo idade do cadastro chega como texto (ou nulo). Escreva `lerIdade`: devolve a idade como `int`, ou `null` se o texto for nulo, vazio, não for número ou estiver fora de 0 a 130. Espaços nas pontas são aceitos. Nada de `!` nem `int.parse`.",
          "The sign-up's age field arrives as text (or null). Write `lerIdade`: return the age as an `int`, or `null` if the text is null, empty, not a number or outside 0 to 130. Spaces at the ends are allowed. No `!` and no `int.parse`."),
     """// Devolve a idade, ou null se o texto não servir.
int? lerIdade(String? texto) {
  return int.parse(texto!);
}
""",
     [teste(L("Número com espaços", "Number with spaces"), "lerIdade(' 42 ')", "42"),
      teste(L("Zero é válido", "Zero is valid"), "lerIdade('0')", "0"),
      teste(L("Nulo", "Null"), "lerIdade(null)", "null"),
      teste(L("Vazio", "Empty"), "lerIdade('')", "null"),
      teste(L("Texto que não é número", "Text that isn't a number"), "lerIdade('quarenta')", "null"),
      teste(L("Negativo", "Negative"), "lerIdade('-3')", "null"),
      teste(L("Acima de 130", "Above 130"), "lerIdade('200')", "null")],
     """int? lerIdade(String? texto) {
  final n = int.tryParse(texto?.trim() ?? '');
  if (n == null || n < 0 || n > 130) return null;
  return n;
}
""",
     L("`int.tryParse` devolve `null` em vez de lançar `FormatException`, então um único teste de nulo cobre texto vazio, letras e o próprio null (que virou `''`). Depois do `if (n == null ...) return null;`, o compilador **promove** `n` para `int`, e o `return n` não precisa de `!`. Faixa válida é regra de negócio: sem ela, 200 anos passaria.",
       "`int.tryParse` returns `null` instead of throwing `FormatException`, so a single null check covers empty text, letters and null itself (which became `''`). After `if (n == null ...) return null;`, the compiler **promotes** `n` to `int`, and `return n` needs no `!`. The valid range is a business rule: without it, 200 years would get through."),
     [L("Qual função converte texto em número sem lançar erro?", "Which function converts text to a number without throwing?"),
      L("Depois de testar o resultado contra null, o compilador já trata o valor como int: não precisa de exclamação. Falta só a faixa de 0 a 130.", "Once you test the result against null, the compiler already treats the value as int: no exclamation needed. Only the 0 to 130 range is left.")],
     proibe=[regra_codigo(r"[\w)\]]!(?!=)", "Sem `!` (afirmar que não é nulo).", "No `!` (asserting non-null)."), regra_codigo(r"int\.parse\(", "Sem `int.parse` (ele lança erro com texto ruim).", "No `int.parse` (it throws on bad text).")])],
  dart(L("Caso novo: a API do ônibus manda `{\"plataforma\": 3}`, mas às vezes manda `\"plataforma\": \"3\"` (texto), `null`, outra coisa, ou nem manda o campo. Escreva `plataforma`: `'Plataforma 3'` quando der para saber o número, `'Plataforma a confirmar'` nos outros casos. Nunca lance erro. Use um `switch` com padrões de tipo do Dart 3, sem `as`.",
         "New case: the bus API sends `{\"plataforma\": 3}`, but sometimes sends `\"plataforma\": \"3\"` (text), `null`, something else, or leaves the field out. Write `plataforma`: `'Plataforma 3'` when the number can be known, `'Plataforma a confirmar'` otherwise. Never throw. Use a `switch` with Dart 3 type patterns, no `as`."),
     """// json vem de jsonDecode: os valores são dynamic.
String plataforma(Map<String, dynamic> json) {
  final n = json['plataforma'] as int;
  return 'Plataforma $n';
}
""",
     [teste(L("Número", "Number"), "plataforma(<String, dynamic>{'linha': '110', 'plataforma': 3})", "Plataforma 3"),
      teste(L("Número em texto", "Number as text"), "plataforma(<String, dynamic>{'plataforma': ' 4 '})", "Plataforma 4"),
      teste(L("null", "null"), "plataforma(<String, dynamic>{'plataforma': null})", "Plataforma a confirmar"),
      teste(L("Campo ausente", "Missing field"), "plataforma(<String, dynamic>{'linha': '110'})", "Plataforma a confirmar"),
      teste(L("Texto que não é número", "Text that isn't a number"), "plataforma(<String, dynamic>{'plataforma': 'B'})", "Plataforma a confirmar")],
     """String plataforma(Map<String, dynamic> json) {
  final n = switch (json['plataforma']) {
    int v => v,
    String s => int.tryParse(s.trim()),
    _ => null,
  };
  return n == null ? 'Plataforma a confirmar' : 'Plataforma $n';
}
""",
     L("`as int` é uma promessa como o `!`: com texto ou null, lança erro e derruba a tela. O **switch com padrões de tipo** (`int v`, `String s`, `_`) testa o que realmente chegou e já dá a variável com o tipo certo. Campo ausente e `null` caem no `_`. É o mesmo raciocínio da ficha do paciente: dado de fora pode faltar, e o tipo `int?` conta isso.",
       "`as int` is a promise like `!`: with text or null, it throws and brings down the screen. The **switch with type patterns** (`int v`, `String s`, `_`) tests what actually arrived and hands you a variable of the right type. A missing field and `null` fall into `_`. It's the same reasoning as the patient record: outside data can be missing, and the `int?` type says so."),
     [L("Teste o tipo do valor que chegou em vez de afirmar o tipo com `as`.", "Test the type of the value that arrived instead of asserting it with `as`."),
      L("Um caso para número, um para texto (que ainda pode não ser número) e um para todo o resto, cada um já com a variável no tipo certo.", "One case for a number, one for text (which may still not be a number) and one for everything else, each with the variable already in the right type.")],
     exige=[regra_codigo(r"(case\s+int\b|\bint\s+\w+\s*(=>|when|:))", "Um `switch` com padrão de tipo (`int v`).", "A `switch` with a type pattern (`int v`).")],
     proibe=[regra_codigo(r"\bas\s+(int|String|num)\b", "Sem `as` (ele lança erro quando o tipo não bate).", "No `as` (it throws when the type doesn't match).")]),
  L("O tipo conta a verdade: **? para o que pode faltar**, `??`, `?.` e `tryParse` para tratar, parâmetros nomeados para não trocar argumentos, e `!` ou `as` só quando é impossível falhar.",
    "The type tells the truth: **? for what can be missing**, `??`, `?.` and `tryParse` to handle it, named parameters so arguments can't be swapped, and `!` or `as` only when failure is impossible."),
  [escolha(L("Depois de `if (p.telefone == null) return;`, o Pipo ainda precisa escrever `p.telefone!.length`, e o revisor pede para tirar o `!`. Qual é a mudança certa?", "After `if (p.telefone == null) return;`, Pipo still has to write `p.telefone!.length`, and the reviewer asks for the `!` to go. What's the right change?"),
     [(L("Copiar para uma local: final t = p.telefone; if (t == null) return; e usar t", "Copy into a local: final t = p.telefone; if (t == null) return; and use t"), True, L("Isso: variável local é promovida; campo público não, porque poderia mudar entre o teste e o uso.", "Yes: a local variable is promoted; a public field isn't, because it could change between the check and the use.")),
      (L("Trocar por (p.telefone as String).length, que checa o tipo e é mais seguro que o !", "Swap it for (p.telefone as String).length, which checks the type and is safer than the !"), False, L("as String também lança erro se for null: só muda o nome do problema.", "as String also throws if it's null: it only renames the problem.")),
      (L("Marcar o campo telefone como late para o compilador parar de reclamar", "Mark the telefone field as late so the compiler stops complaining"), False, L("late tira a checagem do compilador e o null deixa de ser possível no tipo.", "late removes the compiler's check, and null stops being possible in the type."))],
     L("O Dart só promove o que ele consegue provar que não muda: variáveis locais (e campos privados finais). Copiar para uma local é o padrão idiomático.",
       "Dart only promotes what it can prove won't change: local variables (and private final fields). Copying into a local is the idiomatic pattern."),
     [L("Por que o compilador não confia no campo?", "Why doesn't the compiler trust the field?"),
      L("Variáveis locais são promovidas depois do teste.", "Local variables are promoted after the check.")]),
   escolha(L("A API do posto às vezes não manda `especialidade`. O Pipo propõe `final String especialidade;` e, ao ler o JSON, `json['especialidade'] ?? 'geral'`. O que você responde?", "The health centre API sometimes leaves out `especialidade`. Pipo proposes `final String especialidade;` and, when reading the JSON, `json['especialidade'] ?? 'geral'`. What do you reply?"),
     [(L("Só vale se 'geral' for regra combinada; senão, use String? e mostre 'a definir'", "Only if 'geral' is an agreed rule; otherwise use String? and show 'to be defined'"), True, L("Isso: valor padrão inventado vira mentira na tela; o tipo anulável deixa a decisão explícita.", "Yes: an invented default becomes a lie on screen; the nullable type makes the decision explicit.")),
      (L("Está ótimo: o ?? evita o null e a tela deixa de se preocupar com o campo faltando", "It's great: ?? avoids null and the screen stops worrying about the missing field"), False, L("A pessoa vai para a fila da clínica geral por um campo que faltou no servidor.", "The person queues for general practice because of a field the server left out.")),
      (L("Melhor usar json['especialidade'] as String, que lança erro claro se faltar", "Better to use json['especialidade'] as String: a clear error if missing"), False, L("Derruba a tela inteira por um campo opcional.", "It brings down the whole screen over an optional field."))],
     L("Padrão (`??`) é ótimo quando é **regra de negócio**; quando é chute, ele esconde a ausência. Nesses casos, o tipo tem `?` e a interface decide o que mostrar.",
       "A default (`??`) is great when it's a **business rule**; when it's a guess, it hides the absence. In those cases the type has a `?` and the interface decides what to show."),
     [L("O valor reserva é verdade ou chute?", "Is the fallback true or a guess?"),
      L("Quem decide o que mostrar quando falta é a tela.", "The screen decides what to show when it's missing.")]),
   linha(L("A API parou de mandar `apelido` para pacientes novos, e a tela de boas-vindas quebrou para eles. Qual linha lança o erro?", "The API stopped sending `apelido` for new patients, and the welcome screen broke for them. Which line throws?"),
     """String saudacao(Map<String, dynamic> json) {
  final nome = json['nome'] as String? ?? 'paciente';
  final apelido = json['apelido'] as String;
  final quem = apelido.isEmpty ? nome : apelido;
  return 'Oi, $quem!';
}""", 3,
     L("`as String` é uma promessa, como o `!`: quando o campo falta, o valor é `null` e o cast lança erro em tempo de execução. A linha 2 já faz do jeito certo (`as String?` e um valor reserva); a 3 precisa do mesmo cuidado, ou de um switch com padrão de tipo.",
       "`as String` is a promise, like `!`: when the field is missing the value is `null` and the cast throws at runtime. Line 2 already does it right (`as String?` and a fallback); line 3 needs the same care, or a switch with a type pattern."),
     [L("Qual linha promete um tipo que o dado de fora pode não ter?", "Which line promises a type the outside data might not have?"),
      L("Compare o tipo pedido na linha 2 com o da linha seguinte.", "Compare the type asked for on line 2 with the one on the next line.")],
     porques={2: L("`as String?` aceita null, e o `??` dá o valor reserva: esta linha aguenta o campo faltando.", "`as String?` accepts null, and `??` gives the fallback: this line copes with the missing field."),
              4: L("Esta linha nem chega a rodar: o erro acontece antes, ao afirmar o tipo do apelido.", "This line never even runs: the error happens earlier, when asserting the nickname's type.")})],
  resumo=L("A ficha do paciente fecha o app quando falta o telefone, e a consulta foi marcada para o dia “14h”.", "The patient record crashes the app when the phone is missing, and an appointment was booked for the day “2pm”.")))


# ======================= m03b · dinheiro em centavos, coleções, records e padrões =======================
BASE_CARRINHO = PRODUTO + "\n\n" + ITEM + "\n\n" + VITRINE

M.append(missao("m03b", 3, L("O total do pedido", "The order total"), "lurdes",
  L("A Dona Lurdes conferiu na calculadora e não bateu: o app da padaria cobrou **R$ 0,30000000000000004** por três balas de 10 centavos, e o total de ontem veio sem as quantidades. “Esse app sabe somar?” Hoje você escreve o **coração do carrinho**: total, desconto, agrupamento e divisão da conta, tudo em centavos inteiros. No fim, ainda escreve os testes que pegariam um desconto errado.",
    "Dona Lurdes checked on her calculator and it didn't match: the bakery app charged **R$ 0.30000000000000004** for three 10-cent sweets, and yesterday's total ignored the quantities. “Can this app even add up?” Today you write the **heart of the basket**: total, discount, grouping and splitting the bill, all in integer cents. At the end, you'll also write the tests that would catch a wrong discount."),
  L("`double` guarda números em binário, e 0,1 não tem representação exata: **0.1 + 0.1 + 0.1 == 0.30000000000000004**. Para dinheiro, guarde **centavos em int** e arredonde **uma vez**, com regra conhecida, só em inteiros: 10% de 1975 é `(1975 * 10 + 50) ~/ 100` = 198 (meio centavo para cima). Coleções do Dart: **List** (ordem, repete), **Set** (sem repetidos, `contains` rápido), **Map** (chave para valor, mantém a ordem de inserção). Para calcular, encadeie **where** (filtra), **map** (transforma) e **fold** (acumula). **Records** como `(String, int)` devolvem dois valores sem criar classe, e **switch com padrões** desmonta records e mapas com segurança.",
    "`double` stores numbers in binary, and 0.1 has no exact representation: **0.1 + 0.1 + 0.1 == 0.30000000000000004**. For money, store **cents in an int** and round **once**, with a known rule, in integers only: 10% of 1975 is `(1975 * 10 + 50) ~/ 100` = 198 (half a cent rounds up). Dart collections: **List** (ordered, repeats), **Set** (no duplicates, fast `contains`), **Map** (key to value, keeps insertion order). To compute, chain **where** (filters), **map** (transforms) and **fold** (accumulates). **Records** like `(String, int)` return two values without a class, and **switch with patterns** takes records and maps apart safely."),
  [termo(L("fold", "fold"), L("Percorre a coleção acumulando um resultado a partir de um valor inicial.", "Walks the collection accumulating a result from an initial value.")),
   termo(L("Divisão inteira ~/", "Integer division ~/"), L("Divide e descarta a parte fracionária: 1975 ~/ 100 dá 19.", "Divides and drops the fractional part: 1975 ~/ 100 gives 19.")),
   termo(L("Record", "Record"), L("Grupo fixo de valores com tipos, como (nome, subtotal), sem precisar de classe.", "A fixed, typed group of values, like (name, subtotal), without needing a class.")),
   termo(L("Centavos inteiros", "Integer cents"), L("Guardar R$ 4,50 como 450: soma exata, e a vírgula só aparece na tela.", "Storing R$ 4.50 as 450: exact sums, and the decimal point only appears on screen."))],
  [escolha(L("Por que 0.1 + 0.1 + 0.1 não dá 0.3 em double?", "Why doesn't 0.1 + 0.1 + 0.1 give 0.3 in a double?"),
     [(L("Porque 0,1 vira uma fração binária infinita e é arredondado ao ser guardado", "Because 0.1 is an endless fraction in binary and gets rounded as it's stored"), True, L("Isso: como 1/3 em decimal, que não tem fim.", "Yes: like 1/3 in decimal, which never ends.")),
      (L("Porque o double guarda só 15 casas decimais e corta o resto de cada uma das parcelas", "Because a double keeps only 15 decimal places and cuts the rest off each term"), False, L("Não é corte em casas decimais: 0,1 não tem representação exata em base 2.", "It isn't cutting decimal places: 0.1 has no exact representation in base 2.")),
      (L("Porque o literal 0.1 vira float de 32 bits e a soma é feita em 64 bits", "Because the 0.1 literal becomes a 32-bit float and the sum is done in 64 bits"), False, L("No Dart todo double tem 64 bits; o erro já existe na representação de 0,1.", "In Dart every double is 64-bit; the error is already in how 0.1 is stored."))],
     L("Um double tem 52 bits de fração: 0,1 em binário é 0,000110011… sem fim, e é cortado. O erro é minúsculo, mas aparece em comparações e acumula em contas longas. Por isso dinheiro é **int em centavos**.",
       "A double has 52 bits of fraction: 0.1 in binary is 0.000110011… forever, and it gets cut off. The error is tiny, but it shows in comparisons and accumulates in long sums. That's why money is **int in cents**."),
     [L("Tente escrever 1/3 em decimal.", "Try writing 1/3 in decimal."),
      L("Com 0,1 em binário acontece a mesma coisa.", "The same happens with 0.1 in binary.")]),
   numero(L("O pedido tem 3 pães franceses de R$ 0,85, 2 sonhos de R$ 6,50 e 1 café de R$ 4,20. Quanto vale o total em centavos?", "The order has 3 French rolls at R$ 0.85, 2 cream doughnuts at R$ 6.50 and 1 coffee at R$ 4.20. What's the total in cents?"),
     1975, L("3 × 85 + 2 × 650 + 1 × 420 = 255 + 1300 + 420 = **1975** centavos, ou R$ 19,75. Em int, a soma é exata.", "3 × 85 + 2 × 650 + 1 × 420 = 255 + 1300 + 420 = **1975** cents, or R$ 19.75. In int, the sum is exact."),
     [L("Converta cada preço para centavos antes de multiplicar.", "Convert each price to cents before multiplying."),
      L("255 + 1300 + 420.", "255 + 1300 + 420.")], tolerancia=0, rotulo=L("Total em centavos", "Total in cents"), unidade=L("centavos", "cents"),
     dica_erro=L("Confira se escreveu em centavos (sem vírgula) e se multiplicou cada item pela quantidade.", "Check that you wrote it in cents (no decimal point) and multiplied each item by its quantity.")),
   dartp(BASE_CARRINHO, L("Este é o código que cobrou o total errado ontem. Corrija `total`: preço × quantidade de cada item, somados. Carrinho vazio vale 0.",
          "This is the code that charged the wrong total yesterday. Fix `total`: price × quantity for each item, added up. An empty basket is worth 0."),
     """// Total do pedido em centavos.
int total(List<ItemCarrinho> itens) {
  return itens.fold(0, (soma, item) => soma + item.produto.precoCentavos);
}
""",
     [teste(L("Carrinho vazio", "Empty basket"), "total([])", "0"),
      teste(L("Pedido da Dona Lurdes", "Dona Lurdes's order"), "total([ItemCarrinho(pao, 3), ItemCarrinho(sonho, 2), ItemCarrinho(cafe, 1)])", "1975"),
      teste(L("Um item, quantidade 1", "One item, quantity 1"), "total([ItemCarrinho(cafe, 1)])", "420"),
      teste(L("Dez pães", "Ten rolls"), "total([ItemCarrinho(pao, 10)])", "850")],
     """int total(List<ItemCarrinho> itens) {
  return itens
      .map((i) => i.produto.precoCentavos * i.quantidade)
      .fold(0, (soma, subtotal) => soma + subtotal);
}
""",
     L("O defeito somava um preço por linha, ignorando a quantidade: o teste com quantidade 1 passava e escondia o bug, por isso bons testes incluem quantidade maior que 1. **map** transforma cada item no subtotal, **fold** acumula a partir de 0 (que também é a resposta do carrinho vazio).",
       "The fault added one price per line, ignoring quantity: the quantity-1 test passed and hid the bug, which is why good tests include quantities above 1. **map** turns each item into its subtotal, **fold** accumulates from 0 (which is also the empty basket's answer)."),
     [L("O que falta multiplicar dentro do fold?", "What's missing a multiplication inside the fold?"),
      L("Cada linha vale preço vezes quantidade; olhe qual das duas partes ficou fora da soma.", "Each line is worth price times quantity; see which of the two got left out of the sum.")]),
   dart(L("A farmácia dá desconto em porcentagem. Regra da casa: calcule o **desconto** em centavos, arredonde **uma vez** (meio centavo arredonda para cima) e subtraia. Só inteiros: nada de `double`. Porcentagem fora de 0 a 100 lança `ArgumentError`.",
          "The pharmacy gives percentage discounts. House rule: work out the **discount** in cents, round **once** (half a cent rounds up) and subtract it. Integers only: no `double`. A percentage outside 0 to 100 throws `ArgumentError`."),
     """// Devolve o valor a pagar, em centavos.
int comDesconto(int totalCentavos, int porcento) {
  return (totalCentavos * (100 - porcento) / 100).toInt();
}
""",
     [teste(L("10% de R$ 19,75 (meio centavo)", "10% off R$ 19.75 (half a cent)"), "comDesconto(1975, 10)", "1777"),
      teste(L("10% de R$ 12,34", "10% off R$ 12.34"), "comDesconto(1234, 10)", "1111"),
      teste(L("Total zero", "Zero total"), "comDesconto(0, 15)", "0"),
      teste(L("100% de desconto", "100% discount"), "comDesconto(999, 100)", "0"),
      teste(L("Recusa 120%", "Rejects 120%"), RECUSA.format(chamada="comDesconto(100, 120)"), "recusou"),
      teste(L("Recusa negativo", "Rejects negative"), RECUSA.format(chamada="comDesconto(100, -5)"), "recusou")],
     """int comDesconto(int totalCentavos, int porcento) {
  if (porcento < 0 || porcento > 100) {
    throw ArgumentError('porcento precisa estar entre 0 e 100');
  }
  final desconto = (totalCentavos * porcento + 50) ~/ 100;
  return totalCentavos - desconto;
}
""",
     L("Somar 50 antes da divisão inteira por 100 é o arredondamento “meio para cima” em inteiros: 19750 + 50 = 19800, ~/ 100 = 198. O código antigo truncava **o valor a pagar** (1110,6 virou 1110), dando ao cliente um centavo que a regra não dá. Arredondar o desconto, uma vez, num lugar só, é o que o caixa e o servidor conseguem reproduzir. E entrada impossível (120%) é erro de programação: lance, não invente um valor.",
       "Adding 50 before integer division by 100 is “round half up” in integers: 19750 + 50 = 19800, ~/ 100 = 198. The old code truncated **the amount to pay** (1110.6 became 1110), giving the customer a cent the rule doesn't give. Rounding the discount, once, in one place, is what the till and the server can reproduce. And impossible input (120%) is a programming error: throw, don't invent a value."),
     [L("Calcule o desconto com `~/` e um ajuste para arredondar; depois subtraia.", "Work out the discount with `~/` and an adjustment for rounding; then subtract."),
      L("Valide a porcentagem antes de qualquer conta. Depois calcule o desconto em centavos e arredonde somando meio centavo antes da divisão inteira, uma vez só.", "Validate the percentage before any maths. Then work out the discount in cents and round by adding half a cent before the integer division, once.")]),
   dartp("// recusa(f, total, porcento): true se f lança ArgumentError.\n" + RECUSA_FN, L("Agora o contrário: **escreva os testes**. `meusTestes` recebe uma versão de `comDesconto` e devolve `true` só se ela passar em todos os seus casos. O jogo vai entregar a versão certa e versões com defeitos típicos (truncar, arredondar no lugar errado, meio centavo para baixo, aceitar 120%). Seus testes precisam aceitar a certa e recusar todas as outras.",
          "Now the other way round: **write the tests**. `meusTestes` receives a version of `comDesconto` and returns `true` only if it passes all your cases. The game will hand it the correct version and versions with typical faults (truncating, rounding in the wrong place, half a cent rounding down, accepting 120%). Your tests must accept the correct one and reject all the others."),
     """// Use recusa(f, total, porcento) (código fixo) para conferir se f lança ArgumentError.
bool meusTestes(int Function(int total, int porcento) comDesconto) {
  // Um caso só pega pouca coisa. Pense em quais valores mostram cada defeito.
  return comDesconto(1000, 10) == 900;
}
""",
     [teste(L("Aceita a versão certa", "Accepts the correct version"),
            "meusTestes((t, p) { if (p < 0 || p > 100) throw ArgumentError('p'); return t - (t * p + 50) ~/ 100; })", "true"),
      teste(L("Recusa quem trunca o desconto", "Rejects truncating the discount"),
            "meusTestes((t, p) { if (p < 0 || p > 100) throw ArgumentError('p'); return t - t * p ~/ 100; })", "false"),
      teste(L("Recusa quem trunca o valor a pagar", "Rejects truncating the amount to pay"),
            "meusTestes((t, p) { if (p < 0 || p > 100) throw ArgumentError('p'); return t * (100 - p) ~/ 100; })", "false"),
      teste(L("Recusa meio centavo para baixo", "Rejects half a cent rounding down"),
            "meusTestes((t, p) { if (p < 0 || p > 100) throw ArgumentError('p'); return t - (t * p + 49) ~/ 100; })", "false"),
      teste(L("Recusa quem aceita 120%", "Rejects accepting 120%"),
            "meusTestes((t, p) => t - (t * p + 50) ~/ 100)", "false")],
     """bool meusTestes(int Function(int total, int porcento) comDesconto) {
  return comDesconto(1000, 10) == 900 &&
      comDesconto(1975, 10) == 1777 && // desconto 197,5: meio centavo sobe para 198
      comDesconto(1234, 10) == 1111 && // desconto 123,4: arredonda para 123
      comDesconto(0, 50) == 0 &&
      comDesconto(999, 100) == 0 &&
      recusa(comDesconto, 100, 120) &&
      recusa(comDesconto, 100, -1);
}
""",
     L("Cada defeito só aparece num tipo de valor: **meio centavo exato** (1975 a 10%) separa arredondar de truncar e “meio para cima” de “meio para baixo”; **fração menor que meio** (1234 a 10%) separa arredondar o desconto de truncar o valor a pagar; **fora da faixa** pega quem aceita 120%. Um caso redondo (1000 a 10%) passa em todas as versões e não prova nada. É assim que se escolhem casos de teste: um por defeito provável.",
       "Each fault only shows up with one kind of value: **exactly half a cent** (1975 at 10%) separates rounding from truncating and “half up” from “half down”; **a fraction below half** (1234 at 10%) separates rounding the discount from truncating the amount to pay; **out of range** catches accepting 120%. A round case (1000 at 10%) passes in every version and proves nothing. That's how test cases are chosen: one per likely fault."),
     [L("Para cada defeito, procure um valor em que a versão errada dê um número diferente da certa.", "For each fault, find a value where the wrong version gives a different number from the correct one."),
      L("Escolha casos em que cada defeito dá um número diferente do certo: totais que caem exatamente em meio centavo, um que cai abaixo do meio e uma porcentagem acima de 100.", "Pick cases where each defect gives a different number from the right one: totals that land exactly on half a cent, one just below half, and a percentage above 100.")]),
   escolha(L("O que este switch devolve para o pedido (\"retirada\", 1975)?", "What does this switch return for the order (\"retirada\", 1975)?"),
     [(L("Total R$ 19,75", "Total R$ 19,75"), True, L("Isso: retirada não tem taxa, cai no segundo caso.", "Yes: pick-up has no fee, so it hits the second case.")),
      (L("Total R$ 24,75", "Total R$ 24,75"), False, L("A taxa de 500 só entra no caso de entrega.", "The 500 fee only applies to delivery.")),
      (L("Não compila: falta um default", "Doesn't compile: no default"), False, L("O switch de expressão já é exaustivo: `(_, _)` cobre todo o resto, então não precisa de default.", "The switch expression is already exhaustive: `(_, _)` covers everything else, so no default is needed."))],
     L("O **switch com padrões** testa cada caso de cima para baixo: `('entrega', final t)` não casa com retirada; `(_, final t) when t > 0` casa, com `_` aceitando qualquer modo. O resultado é **19,75**. E como o switch de expressão precisa cobrir todos os casos, o compilador avisa se faltar algum.",
       "A **switch with patterns** tests each case top to bottom: `('entrega', final t)` doesn't match pick-up; `(_, final t) when t > 0` matches, with `_` accepting any mode. The result is **19.75**. And since a switch expression must be exhaustive, the compiler warns if a case is missing."),
     [L("Teste os casos na ordem em que aparecem.", "Test the cases in the order they appear."),
      L("O primeiro só casa com 'entrega'.", "The first only matches 'entrega'.")],
     contexto=codigo("String resumo((String, int) pedido) {\n  final texto = switch (pedido) {\n    ('entrega', final t) => reais(t + 500),\n    (_, final t) when t > 0 => reais(t),\n    (_, _) => reais(0),\n  };\n  return 'Total $texto';\n}\n\n// reais(1975) devolve 'R\\$ 19,75'")),
   classificar(L("List, Set ou Map? Escolha a coleção certa para cada dado da padaria.", "List, Set or Map? Pick the right collection for each piece of bakery data."),
     [("list", "List"), ("set", "Set"), ("map", "Map")],
     [(L("Itens do pedido, na ordem em que foram pedidos, podendo repetir", "Order items, in the order requested, possibly repeated"), "list"),
      (L("Alergias do cliente, sem repetir e sem ordem", "The customer's allergies, no repeats and no order"), "set"),
      (L("Preço em centavos de cada produto, buscado pelo código", "Each product's price in cents, looked up by code"), "map"),
      (L("Bairros atendidos pela entrega, para checar se um bairro está incluído", "Neighbourhoods served by delivery, to check whether one is included"), "set"),
      (L("Quantidade no carrinho de cada produto, pelo id", "The quantity in the basket of each product, by id"), "map")],
     L("**List** guarda ordem e repetição. **Set** responde “contém?” rápido e não repete. **Map** liga uma chave a um valor. Escolher a coleção certa já evita bugs (alergia duplicada) e lentidão (procurar preço percorrendo uma lista).",
       "**List** keeps order and repetition. **Set** answers “contains?” quickly and doesn't repeat. **Map** links a key to a value. Picking the right collection already avoids bugs (duplicate allergies) and slowness (finding a price by scanning a list)."),
     [L("Importa a ordem? Pode repetir? Busca por chave?", "Does order matter? Can it repeat? Lookup by key?"),
      L("Os bairros são uma pergunta de “contém?”.", "Neighbourhoods are a “contains?” question.")]),
   dartp(BASE_CARRINHO + "\n\n// Ajuda a ver o resultado nos testes: \"paox4 sonhox1\".\n" + """String mostrar(List<ItemCarrinho> xs) =>
    xs.map((i) => '${i.produto.id}x${i.quantidade}').join(' ');""", L("Cada toque em “+ Pão” cria uma linha nova, e o recibo sai com quatro linhas de pão. Escreva `agrupar` (junta as linhas do mesmo produto pelo `id`, somando quantidades, na ordem em que cada produto apareceu pela primeira vez, **sem mexer na lista recebida**) e `maisCaro` (devolve o record `(nome, subtotal)` do produto de maior subtotal **depois de agrupar**; carrinho vazio dá `('', 0)`).",
          "Every tap on “+ Roll” creates a new line, and the receipt comes out with four roll lines. Write `agrupar` (merges lines of the same product by `id`, adding up quantities, in the order each product first appeared, **without changing the list it receives**) and `maisCaro` (returns the record `(nome, subtotal)` of the product with the highest subtotal **after grouping**; an empty basket gives `('', 0)`)."),
     """List<ItemCarrinho> agrupar(List<ItemCarrinho> itens) {
  return itens;
}

(String, int) maisCaro(List<ItemCarrinho> itens) {
  return ('', 0);
}
""",
     [teste(L("Agrupa mantendo a ordem", "Groups keeping the order"),
            "mostrar(agrupar([ItemCarrinho(pao, 1), ItemCarrinho(sonho, 1), ItemCarrinho(pao, 2), ItemCarrinho(cafe, 1), ItemCarrinho(pao, 1)]))", "paox4 sonhox1 cafex1"),
      teste(L("Lista vazia", "Empty list"), "mostrar(agrupar([]))", ""),
      teste(L("Não mexe na lista recebida", "Doesn't change the list it receives"),
            "(() { final xs = [ItemCarrinho(pao, 1), ItemCarrinho(pao, 1)]; agrupar(xs); return xs.length; })()", "2"),
      teste(L("Mais caro depois de agrupar", "Most expensive after grouping"),
            "maisCaro([ItemCarrinho(pao, 1), ItemCarrinho(sonho, 1), ItemCarrinho(pao, 9)])", "(Pão francês, 850)"),
      teste(L("Sonho vence", "Doughnut wins"), "maisCaro([ItemCarrinho(cafe, 1), ItemCarrinho(sonho, 2)])", "(Sonho, 1300)"),
      teste(L("Carrinho vazio", "Empty basket"), "maisCaro([])", "(, 0)")],
     """List<ItemCarrinho> agrupar(List<ItemCarrinho> itens) {
  final porId = <String, ItemCarrinho>{};
  for (final i in itens) {
    final atual = porId[i.produto.id];
    porId[i.produto.id] = ItemCarrinho(i.produto, (atual?.quantidade ?? 0) + i.quantidade);
  }
  return porId.values.toList();
}

(String, int) maisCaro(List<ItemCarrinho> itens) {
  var melhor = ('', 0);
  for (final i in agrupar(itens)) {
    final subtotal = i.produto.precoCentavos * i.quantidade;
    if (subtotal > melhor.$2) melhor = (i.produto.nome, subtotal);
  }
  return melhor;
}
""",
     L("Um **Map** pelo `id` é o jeito natural de juntar: cada produto vira uma chave, e o Map do Dart mantém a **ordem de inserção**, então o recibo sai na ordem em que a pessoa pediu. Criar `ItemCarrinho` novos em vez de alterar os recebidos deixa a lista original intacta. Em `maisCaro`, agrupar antes muda a resposta: 9 pães numa linha (765) e 1 em outra somam 850. O **record** `(String, int)` devolve os dois valores sem criar uma classe só para isso, e `melhor.$2` lê o segundo campo.",
       "A **Map** by `id` is the natural way to merge: each product becomes a key, and Dart's Map keeps **insertion order**, so the receipt follows the order the person asked in. Creating new `ItemCarrinho` objects instead of changing the ones received leaves the original list intact. In `maisCaro`, grouping first changes the answer: 9 rolls on one line (765) and 1 on another add up to 850. The **record** `(String, int)` returns both values without a class just for that, and `melhor.$2` reads the second field."),
     [L("Qual coleção responde rápido “este produto já apareceu?” e ainda lembra a ordem em que cada um chegou?", "Which collection answers “has this product shown up already?” quickly and still remembers the order each one arrived in?"),
      L("Na primeira vez que um id aparece, ele entra no Map; nas outras, some a quantidade nova à que já estava lá. Para o mais caro, compare subtotais da lista já agrupada.", "The first time an id shows up it goes into the Map; after that, add the new quantity to the one already there. For the priciest, compare subtotals of the already grouped list.")]),
   escolha(L("O Pipo trocou o int por double e arredonda na tela com toStringAsFixed(2). A tela mostra R$ 0,30. Qual problema continua, e onde ele aparece?", "Pipo swapped the int for a double and rounds on screen with toStringAsFixed(2). The screen shows R$ 0.30. Which problem remains, and where does it show up?"),
     [(L("Nenhum: arredondar na tela corrige o valor guardado e as contas seguintes", "None: rounding on screen fixes the stored value and every later sum"), False, L("Arredondar na tela não muda o valor guardado.", "Rounding on screen doesn't change the stored value.")),
      (L("Comparações como total == 0.3 falham e o caixa do dia fecha com centavos a mais", "Comparisons like total == 0.3 fail and the day's till closes with cents too many"), True, L("Isso: o erro continua guardado e aparece em comparações e acumulados.", "Yes: the error is still stored and shows up in comparisons and running totals.")),
      (L("Só o desempenho, porque double ocupa mais memória que int e deixa a lista lenta", "Only performance, because a double takes more memory than an int and slows the list"), False, L("Os dois ocupam 64 bits; o problema é exatidão.", "Both take 64 bits; the problem is exactness."))],
     L("Arredondar **só na exibição** esconde o sintoma. O valor guardado continua inexato: `total == 0.3` é falso, o fechamento do caixa com centenas de pedidos diverge, e o servidor pode recusar o pagamento. A correção é na **origem**: centavos em int, e a vírgula só no texto.",
       "Rounding **only for display** hides the symptom. The stored value is still inexact: `total == 0.3` is false, the end-of-day till with hundreds of orders drifts, and the server may reject the payment. The fix is at the **source**: cents in an int, with the decimal point only in the text."),
     [L("O que é guardado e o que é mostrado?", "What's stored and what's shown?"),
      L("Pense no fechamento do caixa no fim do dia.", "Think about closing the till at the end of the day.")])],
  dart(L("Caso novo: três amigos dividem a conta da padaria. Escreva `dividir`: partes inteiras que somam **exatamente** o total, com no máximo 1 centavo de diferença entre elas; os centavos que sobram vão para as primeiras pessoas. Menos de 1 pessoa lança `ArgumentError`.",
         "New case: three friends split the bakery bill. Write `dividir`: integer shares that add up to **exactly** the total, with at most 1 cent of difference between them; the leftover cents go to the first people. Fewer than 1 person throws `ArgumentError`."),
     """// Devolve a parte de cada pessoa, em centavos.
List<int> dividir(int totalCentavos, int pessoas) {
  final parte = (totalCentavos / pessoas).round();
  return List.filled(pessoas, parte);
}
""",
     [teste(L("R$ 100,00 para 3", "R$ 100.00 among 3"), "dividir(10000, 3)", "[3334, 3333, 3333]"),
      teste(L("10 centavos para 4", "10 cents among 4"), "dividir(10, 4)", "[3, 3, 2, 2]"),
      teste(L("Conta exata", "Exact bill"), "dividir(900, 3)", "[300, 300, 300]"),
      teste(L("Soma bate com o total", "The shares add up to the total"), "dividir(9999, 7).fold(0, (a, b) => a + b)", "9999"),
      teste(L("Recusa zero pessoas", "Rejects zero people"), RECUSA.format(chamada="dividir(1000, 0)"), "recusou")],
     """List<int> dividir(int totalCentavos, int pessoas) {
  if (pessoas < 1) throw ArgumentError('pessoas precisa ser 1 ou mais');
  final base = totalCentavos ~/ pessoas;
  final sobra = totalCentavos % pessoas;
  return [for (var i = 0; i < pessoas; i++) base + (i < sobra ? 1 : 0)];
}
""",
     L("Arredondar cada parte (`(10000 / 3).round()` = 3333) perde 1 centavo no total; arredondar para cima cobra 1 a mais. O jeito exato: **divisão inteira** dá a base, o **resto** (`%`) diz quantos centavos sobraram, e cada um vai para uma pessoa. A soma bate por construção. É a mesma ideia de parcelar uma compra: a primeira parcela leva a diferença.",
       "Rounding each share (`(10000 / 3).round()` = 3333) loses 1 cent in total; rounding up charges 1 too many. The exact way: **integer division** gives the base, the **remainder** (`%`) says how many cents are left over, and each one goes to a person. The sum matches by construction. It's the same idea as splitting a purchase into instalments: the first instalment takes the difference."),
     [L("Divisão inteira para a base e resto para saber quantas pessoas ganham 1 centavo a mais.", "Integer division for the base and the remainder to know how many people get 1 extra cent."),
      L("A divisão inteira dá a parte de cada um, e o resto diz quantas pessoas recebem 1 centavo a mais.", "Integer division gives each share, and the remainder says how many people get 1 cent more.")]),
  L("Dinheiro é **int em centavos**; arredonde **uma vez**, em inteiros, com regra conhecida; escolha a coleção pelo uso; e escolha casos de teste que separam a versão certa das erradas.",
    "Money is **int in cents**; round **once**, in integers, with a known rule; choose collections by use; and choose test cases that tell the correct version from the wrong ones."),
  [escolha(L("O app da farmácia soma três itens de R$ 0,10 guardados em double e só libera o brinde quando o total == 0.3. Uma cliente compra exatamente os três. O que acontece?", "The pharmacy app adds three R$ 0.10 items stored as doubles and only unlocks the free gift when total == 0.3. A customer buys exactly those three. What happens?"),
     [(L("O brinde não libera: a soma dá 0.30000000000000004 e a comparação == falha", "No gift: the sum is 0.30000000000000004, so the == comparison fails"), True, L("Isso: e ninguém vê, porque a tela arredonda para R$ 0,30.", "Yes: and nobody sees it, because the screen rounds to R$ 0.30.")),
      (L("Libera normalmente, porque com só três parcelas o erro de cada uma se cancela", "It's unlocked normally, because with only three terms the errors cancel out"), False, L("Os erros não se cancelam: somam na mesma direção.", "The errors don't cancel: they add up in the same direction.")),
      (L("O Dart lança uma exceção de precisão ao comparar double com literal", "Dart throws a precision exception comparing a double to a literal"), False, L("Não há exceção: a comparação só dá false, em silêncio.", "There's no exception: the comparison just gives false, silently."))],
     L("Com centavos (`total == 30`) a comparação é exata.", "With cents (`total == 30`) the comparison is exact."),
     [L("Some 0.1 três vezes em double.", "Add 0.1 three times in double."), L("A tela arredonda; a variável não.", "The screen rounds; the variable doesn't.")]),
   escolha(L("A entrega só atende alguns bairros, e a tela consulta a lista a cada letra digitada no CEP. Qual estrutura o Pipo deve usar?", "Delivery only covers some neighbourhoods, and the screen checks the list on every letter typed in the postcode. Which structure should Pipo use?"),
     [(L("Uma List de bairros, percorrida com contains a cada letra", "A List of neighbourhoods, scanned with contains on every letter"), False, L("Percorre tudo a cada letra: fica mais lenta quanto maior a lista.", "It scans everything on every letter: slower the bigger the list.")),
      (L("Um Map do bairro para true, consultado com containsKey", "A Map from neighbourhood to true, checked with containsKey"), False, L("Funciona, mas o valor true não carrega informação: é um Set disfarçado.", "It works, but the true value carries no information: it's a Set in disguise.")),
      (L("Um Set de bairros, que responde contains sem percorrer tudo", "A Set of neighbourhoods: contains without scanning"), True, L("Isso: contains em tempo constante e sem repetidos.", "Yes: constant-time contains and no duplicates."))],
     L("Pergunta de “contém?” repetida muitas vezes é Set.", "A “contains?” question asked many times is a Set."),
     [L("Só importa estar ou não estar.", "All that matters is in or out."), L("Sem repetidos, busca sem percorrer.", "No duplicates, lookup without scanning.")]),
   dart(L("O caixa digita o preço como texto, com vírgula: `'19,75'`. O Pipo fez `(double.parse(t.replaceAll(',', '.')) * 100).toInt()`, e um chiclete de `'0,29'` entrou como 28 centavos. Escreva `paraCentavos` só com inteiros: devolve os centavos, ou `null` para texto inválido (letras, mais de 2 casas, negativo, vazio). `'3'` vale 300 e `'0,5'` vale 50.",
          "The cashier types the price as text, with a comma: `'19,75'`. Pipo did `(double.parse(t.replaceAll(',', '.')) * 100).toInt()`, and a `'0,29'` chewing gum went in as 28 cents. Write `paraCentavos` with integers only: return the cents, or `null` for invalid text (letters, more than 2 decimals, negative, empty). `'3'` is 300 and `'0,5'` is 50."),
     """int? paraCentavos(String texto) {
  return (double.parse(texto.replaceAll(',', '.')) * 100).toInt();
}
""",
     [teste(L("Preço comum", "Ordinary price"), "paraCentavos('19,75')", "1975"),
      teste(L("O chiclete", "The chewing gum"), "paraCentavos('0,29')", "29"),
      teste(L("Sem vírgula", "No comma"), "paraCentavos('3')", "300"),
      teste(L("Uma casa só", "One decimal only"), "paraCentavos(' 0,5 ')", "50"),
      teste(L("Três casas", "Three decimals"), "paraCentavos('2,345')", "null"),
      teste(L("Letras", "Letters"), "paraCentavos('dez')", "null"),
      teste(L("Negativo", "Negative"), "paraCentavos('-1,00')", "null"),
      teste(L("Vazio", "Empty"), "paraCentavos('')", "null")],
     """int? paraCentavos(String texto) {
  final partes = texto.trim().split(',');
  if (partes.length > 2) return null;
  final reais = int.tryParse(partes[0]);
  if (reais == null || reais < 0) return null;
  if (partes.length == 1) return reais * 100;
  final casas = partes[1];
  if (casas.isEmpty || casas.length > 2) return null;
  final centavos = int.tryParse(casas.padRight(2, '0'));
  if (centavos == null || centavos < 0) return null;
  return reais * 100 + centavos;
}
""",
     L("0,29 não existe em binário: vira 0,28999999999999998, vezes 100 dá 28,999999999999996, e `toInt` **corta**. O dinheiro nunca deveria passar por double: separe reais e centavos no texto e junte com inteiros. `padRight(2, '0')` faz `'5'` valer 50 centavos, e `tryParse` recusa letras sem lançar erro.",
       "0.29 doesn't exist in binary: it becomes 0.28999999999999998, times 100 is 28.999999999999996, and `toInt` **truncates**. Money should never go through a double: split reais and cents in the text and join them with integers. `padRight(2, '0')` makes `'5'` worth 50 cents, and `tryParse` rejects letters without throwing."),
     [L("O defeito nasce quando o texto vira double. Dá para chegar aos centavos sem passar por ele?", "The bug starts when the text becomes a double. Can you get to cents without going through one?"),
      L("Separe o texto na vírgula: a parte da esquerda são reais e a da direita, completada até 2 dígitos, são centavos.", "Split the text on the comma: the left part is reais and the right part, padded to 2 digits, is cents.")],
     proibe=[regra_codigo(r"\bdouble\b|toDouble|\bnum\.parse", "Sem `double` no caminho do dinheiro.", "No `double` on the money path.")])],
  resumo=L("O app cobrou R$ 0,30000000000000004 por três balas e esqueceu as quantidades.", "The app charged R$ 0.30000000000000004 for three sweets and forgot the quantities.")))


# ======================= m03c · classes e modelagem =======================
M.append(missao("m03c", 3, L("Os favoritos repetidos", "The duplicated favourites"), "koala",
  L("Dois bugs chegaram juntos da padaria. Na lista de favoritos (um `Set<Produto>`), o Sonho aparece duas, três vezes: uma a mais a cada atualização da vitrine. E o botão **Desfazer** do carrinho não desfaz nada. A Koala junta os dois no mesmo quadro: “Não é a tela. É como os objetos foram **modelados**.” Hoje você escreve as classes do app do jeito que um time profissional escreveria.",
    "Two bugs arrived from the bakery together. In the favourites list (a `Set<Produto>`), the cream doughnut shows up twice, three times: one more on every refresh of the shop window. And the basket's **Undo** button undoes nothing. Koala puts both on the same board: “It's not the screen. It's how the objects were **modelled**.” Today you write the app's classes the way a professional team would."),
  L("Sem `==` próprio, dois objetos só são iguais se forem **o mesmo objeto na memória**: cada resposta da API cria objetos novos, e o Set guarda todos. Igualdade por valor pede `operator ==` **e** `hashCode` com os mesmos campos (quem é igual precisa ter o mesmo hash). **Imutabilidade**: campos `final`, listas não modificáveis e um `copyWith` que devolve um objeto novo; assim o estado antigo continua intacto, e “desfazer” é só voltar para ele. **enum com campos** guarda rótulo e taxa junto do valor; **extension** acrescenta métodos a tipos que você não escreveu (formatar `int` como reais); **generics** (`Carga<T>`, `agruparPor<T>`) escrevem uma vez para qualquer tipo; e **sealed class** com switch sem `default` faz o compilador apontar cada lugar que esqueceu um estado novo.",
    "Without your own `==`, two objects are only equal if they're **the same object in memory**: every API response creates new objects, and the Set keeps them all. Value equality needs `operator ==` **and** `hashCode` using the same fields (equal objects must have the same hash). **Immutability**: `final` fields, unmodifiable lists and a `copyWith` that returns a new object; that way the old state stays intact, and “undo” is just going back to it. **Enums with fields** keep the label and fee alongside the value; **extensions** add methods to types you didn't write (formatting an `int` as reais); **generics** (`Carga<T>`, `agruparPor<T>`) are written once for any type; and a **sealed class** with a switch without `default` makes the compiler point at every place that forgot a new state."),
  [termo(L("Igualdade por valor", "Value equality"), L("== compara os campos, não o endereço na memória; exige hashCode coerente.", "== compares the fields, not the memory address; it requires a consistent hashCode.")),
   termo(L("copyWith", "copyWith"), L("Método que devolve uma cópia com alguns campos trocados, sem alterar o original.", "A method that returns a copy with some fields changed, without altering the original.")),
   termo(L("extension", "extension"), L("Acrescenta métodos a um tipo existente, como int ou String.", "Adds methods to an existing type, such as int or String.")),
   termo(L("sealed class", "sealed class"), L("Classe com subtipos fechados no mesmo arquivo: o switch sabe todos e cobra cada um.", "A class whose subtypes are closed in the same file: the switch knows them all and demands each one."))],
  [escolha(L("Por que o Set de favoritos ganha um Sonho a mais a cada atualização da vitrine?", "Why does the favourites Set gain one more doughnut on every refresh of the shop window?"),
     [(L("Cada resposta cria objetos novos, e sem == próprio o Set compara identidade", "Each response creates new objects, and with no == of its own the Set compares identity"), True, L("Isso: para o Set, objetos diferentes na memória são produtos diferentes.", "Yes: to the Set, different objects in memory are different products.")),
      (L("Set só elimina repetidos de String e int; com objetos é preciso usar List", "Set only removes duplicates of String and int values; with objects you need a List"), False, L("Set funciona com qualquer objeto, desde que == e hashCode digam quem é igual.", "Set works with any object, as long as == and hashCode say who's equal.")),
      (L("O Set está certo; o defeito é o build desenhar a lista duas vezes por quadro", "The Set is fine; the real fault is build drawing the whole list twice on each frame"), False, L("Redesenhar não cria itens novos na coleção.", "Redrawing doesn't create new items in the collection."))],
     L("O `==` herdado de `Object` compara **identidade**. Para o Set, `Produto('sonho')` da primeira resposta e `Produto('sonho')` da segunda são dois produtos. A correção é no modelo: ensinar a classe a dizer quando dois produtos são iguais.",
       "The `==` inherited from `Object` compares **identity**. To the Set, `Produto('sonho')` from the first response and `Produto('sonho')` from the second are two products. The fix is in the model: teach the class to say when two products are equal."),
     [L("Como o Set decide que dois itens são o mesmo?", "How does the Set decide two items are the same?"),
      L("Sem == próprio, a regra é ser o mesmo objeto.", "Without its own ==, the rule is being the same object.")]),
   dart(L("Ensine `Produto` a ser comparado por valor: dois produtos são iguais quando `id`, `nome` e `precoCentavos` são iguais. Escreva `operator ==` e um `hashCode` coerente.",
          "Teach `Produto` to be compared by value: two products are equal when `id`, `nome` and `precoCentavos` are equal. Write `operator ==` and a consistent `hashCode`."),
     """class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({required this.id, required this.nome, required this.precoCentavos});

  // Escreva aqui o operator == e o hashCode.

  @override
  String toString() => 'Produto($id)';
}
""",
     [teste(L("Set sem repetido", "Set without duplicates"),
            "{Produto(id: 'sonho', nome: 'Sonho', precoCentavos: 650), Produto(id: 'sonho', nome: 'Sonho', precoCentavos: 650)}.length", "1"),
      teste(L("Iguais pelo ==", "Equal by =="),
            "Produto(id: 'pao', nome: 'Pão', precoCentavos: 85) == Produto(id: 'pao', nome: 'Pão', precoCentavos: 85)", "true"),
      teste(L("Preço diferente não é igual", "A different price isn't equal"),
            "Produto(id: 'pao', nome: 'Pão', precoCentavos: 85) == Produto(id: 'pao', nome: 'Pão', precoCentavos: 90)", "false"),
      teste(L("Mesmo hash para iguais", "Same hash for equal objects"),
            "Produto(id: 'cafe', nome: 'Café', precoCentavos: 420).hashCode == Produto(id: 'cafe', nome: 'Café', precoCentavos: 420).hashCode", "true"),
      teste(L("contains num Set", "contains in a Set"),
            "{Produto(id: 'cafe', nome: 'Café', precoCentavos: 420)}.contains(Produto(id: 'cafe', nome: 'Café', precoCentavos: 420))", "true")],
     """class Produto {
  final String id;
  final String nome;
  final int precoCentavos;
  const Produto({required this.id, required this.nome, required this.precoCentavos});

  @override
  bool operator ==(Object other) =>
      other is Produto &&
      other.id == id &&
      other.nome == nome &&
      other.precoCentavos == precoCentavos;

  @override
  int get hashCode => Object.hash(id, nome, precoCentavos);

  @override
  String toString() => 'Produto($id)';
}
""",
     L("`operator ==` recebe `Object` (qualquer coisa), testa o tipo com `is` e compara campo a campo. `hashCode` com **os mesmos campos** (`Object.hash`) garante a regra de ouro: iguais têm o mesmo hash. Set e Map usam o hash para achar o “balde” e o `==` para confirmar; sem os dois coerentes, o Set guarda repetidos. Em projetos grandes, pacotes como freezed ou equatable geram isso, mas é este o código que eles geram.",
       "`operator ==` takes an `Object` (anything), checks the type with `is` and compares field by field. `hashCode` with **the same fields** (`Object.hash`) guarantees the golden rule: equal objects have the same hash. Set and Map use the hash to find the “bucket” and `==` to confirm; without both being consistent, the Set keeps duplicates. In big projects, packages like freezed or equatable generate this, but this is the code they generate."),
     [L("Sobrescreva dois membros: `bool operator ==(Object other)` e `int get hashCode`.", "Override two members: `bool operator ==(Object other)` and `int get hashCode`."),
      L("Dois produtos são iguais quando os três campos batem, e o hash precisa ser feito dos mesmos campos que o == usa.", "Two products are equal when all three fields match, and the hash has to be built from the same fields == uses.")]),
   escolha(L("Num outro app, o == compara só o id, mas o hashCode é `nome.hashCode ^ precoCentavos`. A API muda o preço do pão. O que acontece no Set de favoritos?", "In another app, == compares only the id, but hashCode is `nome.hashCode ^ precoCentavos`. The API changes the price of rolls. What happens in the favourites Set?"),
     [(L("Os dois pães são iguais pelo ==, mas caem em baldes diferentes e o Set guarda ambos", "Old and new rolls are equal by == but land in different buckets, so the Set keeps both"), True, L("Isso: o Set nem chega a chamar o ==, porque procura no balde do hash novo.", "Yes: the Set never even calls ==, because it looks in the new hash's bucket.")),
      (L("Nada: o hashCode só deixa o Set mais rápido ou mais lento, nunca muda o resultado", "Nothing at all: hashCode only makes the Set faster or slower, it never changes the result"), False, L("Hash incoerente muda o resultado: o Set procura no balde errado.", "An inconsistent hash changes the result: the Set looks in the wrong bucket.")),
      (L("O compilador recusa o código, porque == e hashCode precisam usar os mesmos campos", "The compiler rejects the code, because == and hashCode must use the same fields"), False, L("O compilador não confere isso; o bug passa e aparece só com dados reais.", "The compiler doesn't check that; the bug gets through and only shows with real data."))],
     L("A regra é de mão única: **se a == b, então a.hashCode == b.hashCode**. Hash com campos que o == ignora quebra a regra, e o Set ou Map passa a errar em silêncio. Escolha o critério de igualdade (só id, ou todos os campos) e use o mesmo nos dois.",
       "The rule goes one way: **if a == b, then a.hashCode == b.hashCode**. A hash using fields that == ignores breaks the rule, and the Set or Map starts getting it wrong silently. Choose the equality criterion (id only, or all fields) and use the same one in both."),
     [L("O Set olha o hash antes do ==.", "The Set looks at the hash before ==."),
      L("Mudou o preço, mudou o hash; o id continua igual.", "The price changed, so the hash changed; the id stayed the same.")]),
   dartp(PRODUTO + "\n\n" + VITRINE, L("Agora o Desfazer. A tela guarda o carrinho anterior e volta para ele, mas `adicionar` altera o carrinho antigo também. Escreva `copyWith` em `ItemCarrinho` e deixe `Carrinho` **imutável**: `adicionar` devolve um carrinho **novo** e não toca no atual, e a lista `itens` não aceita `add` de fora.",
          "Now Undo. The screen keeps the previous basket and goes back to it, but `adicionar` changes the old basket too. Write `copyWith` on `ItemCarrinho` and make `Carrinho` **immutable**: `adicionar` returns a **new** basket and doesn't touch the current one, and the `itens` list doesn't accept `add` from outside."),
     """class ItemCarrinho {
  final Produto produto;
  final int quantidade;
  const ItemCarrinho(this.produto, this.quantidade);

  // Escreva copyWith({Produto? produto, int? quantidade}).
}

class Carrinho {
  final List<ItemCarrinho> itens;
  Carrinho(this.itens);

  int get total => itens.fold(0, (s, i) => s + i.produto.precoCentavos * i.quantidade);

  Carrinho adicionar(Produto p) {
    final i = itens.indexWhere((x) => x.produto.id == p.id);
    if (i == -1) {
      itens.add(ItemCarrinho(p, 1));
    } else {
      itens[i] = ItemCarrinho(p, itens[i].quantidade + 1);
    }
    return this;
  }
}
""",
     [teste(L("Desfazer volta ao anterior", "Undo goes back to the previous one"),
            "(() { final antes = Carrinho([]).adicionar(pao); final depois = antes.adicionar(pao); return '${antes.itens.first.quantidade} e ${depois.itens.first.quantidade}'; })()", "1 e 2"),
      teste(L("Total depois de três toques", "Total after three taps"), "Carrinho([]).adicionar(pao).adicionar(cafe).adicionar(pao).total", "590"),
      teste(L("Uma linha por produto", "One line per product"), "Carrinho([]).adicionar(pao).adicionar(cafe).adicionar(pao).itens.length", "2"),
      teste(L("Lista protegida", "Protected list"),
            "(() { final c = Carrinho([]).adicionar(pao); try { c.itens.add(ItemCarrinho(cafe, 1)); return 'mudou'; } on UnsupportedError { return 'protegida'; } })()", "protegida"),
      teste(L("copyWith troca só o pedido", "copyWith changes only what's asked"), "ItemCarrinho(pao, 1).copyWith(quantidade: 5).quantidade", "5"),
      teste(L("copyWith sem argumentos", "copyWith with no arguments"), "ItemCarrinho(sonho, 2).copyWith().produto.nome", "Sonho")],
     """class ItemCarrinho {
  final Produto produto;
  final int quantidade;
  const ItemCarrinho(this.produto, this.quantidade);

  ItemCarrinho copyWith({Produto? produto, int? quantidade}) =>
      ItemCarrinho(produto ?? this.produto, quantidade ?? this.quantidade);
}

class Carrinho {
  final List<ItemCarrinho> itens;
  Carrinho(List<ItemCarrinho> itens) : itens = List.unmodifiable(itens);

  int get total => itens.fold(0, (s, i) => s + i.produto.precoCentavos * i.quantidade);

  Carrinho adicionar(Produto p) {
    final i = itens.indexWhere((x) => x.produto.id == p.id);
    if (i == -1) return Carrinho([...itens, ItemCarrinho(p, 1)]);
    return Carrinho([
      for (var j = 0; j < itens.length; j++)
        if (j == i) itens[j].copyWith(quantidade: itens[j].quantidade + 1) else itens[j],
    ]);
  }
}
""",
     L("O bug era real e comum: `adicionar` mudava a lista e devolvia `this`, então “antes” e “depois” eram o **mesmo objeto**. Imutável, cada ação cria um carrinho novo (`[...itens, novo]` ou um `for` que troca só a linha certa com `copyWith`), e o anterior continua valendo: desfazer é só voltar para ele. `List.unmodifiable` no construtor impede que alguém de fora faça `itens.add` e fure a regra. É o mesmo princípio que deixa o estado do Flutter previsível no mundo 5.",
       "The bug was real and common: `adicionar` changed the list and returned `this`, so “before” and “after” were the **same object**. Immutable, every action creates a new basket (`[...itens, novo]` or a `for` that swaps only the right line using `copyWith`), and the previous one still stands: undo is just going back to it. `List.unmodifiable` in the constructor stops outside code from calling `itens.add` and breaking the rule. It's the same principle that makes Flutter state predictable in world 5."),
     [L("Depois de `final depois = antes.adicionar(pao)`, quantos carrinhos existem na memória? Quantos deveriam existir para o Desfazer funcionar?", "After `final depois = antes.adicionar(pao)`, how many baskets exist in memory? How many should exist for Undo to work?"),
      L("A lista guardada não pode ser a mesma que veio de fora nem aceitar add. Adicionar monta uma lista nova e um carrinho novo; o antigo fica como estava.", "The stored list can't be the one passed in nor accept add. Adding builds a new list and a new basket; the old one stays as it was.")]),
   dart(L("Forma de pagamento e preço na tela. 1) Dê ao enum `FormaPagamento` um `rotulo` e uma `taxa` em centavos: Pix (`'Pix'`, 0), cartão (`'Cartão'`, 250), dinheiro (`'Dinheiro'`, 0). 2) Escreva a extension `Reais` em `int`: `(1975).emReais` dá `'R$ 19,75'`, `(5).emReais` dá `'R$ 0,05'`, `(123450).emReais` dá `'R$ 1.234,50'` e `(-200).emReais` dá `'-R$ 2,00'`. 3) `cobrar` devolve `'Cartão: R$ 22,50'` (total com a taxa).",
          "Payment method and on-screen price. 1) Give the `FormaPagamento` enum a `rotulo` and a `taxa` in cents: Pix (`'Pix'`, 0), card (`'Cartão'`, 250), cash (`'Dinheiro'`, 0). 2) Write the `Reais` extension on `int`: `(1975).emReais` gives `'R$ 19,75'`, `(5).emReais` gives `'R$ 0,05'`, `(123450).emReais` gives `'R$ 1.234,50'` and `(-200).emReais` gives `'-R$ 2,00'`. 3) `cobrar` returns `'Cartão: R$ 22,50'` (total plus the fee)."),
     """enum FormaPagamento { pix, cartao, dinheiro }

extension Reais on int {
  String get emReais => 'R\\$ ${this / 100}';
}

String cobrar(int totalCentavos, FormaPagamento forma) =>
    '${forma.name}: ${totalCentavos.emReais}';
""",
     [teste(L("Taxa do cartão", "Card fee"), "FormaPagamento.cartao.taxa", "250"),
      teste(L("Reais com centavos", "Reais with cents"), "(1975).emReais", "R$ 19,75"),
      teste(L("Só centavos", "Cents only"), "(5).emReais", "R$ 0,05"),
      teste(L("Milhar", "Thousands"), "(123450).emReais", "R$ 1.234,50"),
      teste(L("Milhão", "Millions"), "(100000000).emReais", "R$ 1.000.000,00"),
      teste(L("Negativo (estorno)", "Negative (refund)"), "(-200).emReais", "-R$ 2,00"),
      teste(L("Cobrar no cartão", "Charge by card"), "cobrar(2000, FormaPagamento.cartao)", "Cartão: R$ 22,50"),
      teste(L("Cobrar no Pix", "Charge by Pix"), "cobrar(1975, FormaPagamento.pix)", "Pix: R$ 19,75")],
     """enum FormaPagamento {
  pix('Pix', 0),
  cartao('Cartão', 250),
  dinheiro('Dinheiro', 0);

  final String rotulo;
  final int taxa;
  const FormaPagamento(this.rotulo, this.taxa);
}

extension Reais on int {
  String get emReais {
    final sinal = this < 0 ? '-' : '';
    final centavos = this.abs();
    final inteiros = (centavos ~/ 100).toString();
    final grupos = <String>[];
    for (var fim = inteiros.length; fim > 0; fim -= 3) {
      final inicio = fim - 3 < 0 ? 0 : fim - 3;
      grupos.insert(0, inteiros.substring(inicio, fim));
    }
    final resto = (centavos % 100).toString().padLeft(2, '0');
    return '${sinal}R\\$ ${grupos.join('.')},$resto';
  }
}

String cobrar(int totalCentavos, FormaPagamento forma) =>
    '${forma.rotulo}: ${(totalCentavos + forma.taxa).emReais}';
""",
     L("**Enum com campos** junta o valor e os dados dele (rótulo, taxa) num lugar só: nada de `switch` espalhado para descobrir a taxa, e um valor novo obriga a preencher os campos. A **extension** dá a todo `int` um `emReais`, e a conta toda é inteira: `~/ 100` dá os reais, `% 100` os centavos com `padLeft`, e os grupos de três dígitos recebem o ponto. Dividir por 100 (`this / 100`) dava `19.75`, com ponto, e `1234.5`, com um dígito só nos centavos. Em produção, o pacote intl (`NumberFormat.currency(locale: 'pt_BR')`) faz isso; aqui você escreveu o que ele faz.",
       "An **enum with fields** keeps the value and its data (label, fee) in one place: no scattered `switch` to find the fee, and a new value forces you to fill in the fields. The **extension** gives every `int` an `emReais`, and the maths is all integer: `~/ 100` gives the reais, `% 100` the cents with `padLeft`, and groups of three digits get the dot. Dividing by 100 (`this / 100`) gave `19.75` with a point and `1234.5` with a single trailing digit. In production, the intl package (`NumberFormat.currency(locale: 'pt_BR')`) does this; here you wrote what it does."),
     [L("Onde deve morar a taxa do cartão para que um novo meio de pagamento não possa ser criado sem ela?", "Where should the card fee live so that a new payment method can't be created without one?"),
      L("Separe reais e centavos com divisão inteira e resto; os centavos têm sempre 2 dígitos; o ponto de milhar entra de 3 em 3 dígitos contando do fim. Trate o sinal antes de tudo.", "Split reais and cents with integer division and remainder; cents always have 2 digits; the thousands dot goes every 3 digits counting from the end. Handle the sign first.")]),
   escolha(L("O time vai criar um quinto estado de tela, `Atualizando` (mostra os dados antigos e um aviso). Com `sealed class Carga<T>` e switches sem `default`, o que acontece ao compilar?", "The team is adding a fifth screen state, `Atualizando` (shows the old data and a notice). With `sealed class Carga<T>` and switches without `default`, what happens when compiling?"),
     [(L("Cada switch que não trata o estado novo vira erro, apontando o lugar exato", "Each switch missing the new state becomes a compile error at the exact spot"), True, L("Isso: o compilador sabe todos os subtipos e cobra cada um.", "Yes: the compiler knows every subtype and demands each one.")),
      (L("Compila, e a tela fica em branco quando chega Atualizando, até alguém notar", "It compiles, and the screen goes blank when Atualizando arrives, until someone notices"), False, L("Isso acontece com if/else ou default; sealed existe para evitar.", "That happens with if/else or default; sealed exists to prevent it.")),
      (L("O Dart cria sozinho um caso padrão que repete o último estado tratado", "Dart creates a default case by itself that repeats the last state handled"), False, L("Não existe caso implícito: sem tratar, não compila.", "There's no implicit case: if it isn't handled, it doesn't compile."))],
     L("**sealed** fecha a lista de subtipos no arquivo. O switch sobre `Carga` precisa ser **exaustivo**, e um subtipo novo vira erro de compilação em cada tela que esqueceu dele. Um `default` (ou `_`) desliga essa proteção: só use quando a regra for mesmo “qualquer outro”.",
       "**sealed** closes the list of subtypes within the file. A switch over `Carga` must be **exhaustive**, and a new subtype becomes a compile error on every screen that forgot it. A `default` (or `_`) switches that protection off: only use it when the rule really is “anything else”."),
     [L("O compilador conhece todos os subtipos de uma sealed?", "Does the compiler know every subtype of a sealed class?"),
      L("Switch exaustivo sem default.", "An exhaustive switch without default.")]),
   dartp(HORARIO + "\n\n" + CARGA, L("A tela do ônibus mostra um texto para cada estado de `Carga`. Troque os `if` por um **switch exaustivo** (sem `default`): Carregando dá `'Buscando horários…'`; Falhou dá `'Não deu para buscar: <mensagem>'`; Vazio dá `'Nenhum ônibus hoje'`; Pronto dá `'3 saídas · próxima 08:05'`, com a saída **mais cedo** (a API não garante ordem) e `'1 saída'` no singular.",
          "The bus screen shows a text for each `Carga` state. Replace the `if`s with an **exhaustive switch** (no `default`): Carregando gives `'Buscando horários…'`; Falhou gives `'Não deu para buscar: <mensagem>'`; Vazio gives `'Nenhum ônibus hoje'`; Pronto gives `'3 saídas · próxima 08:05'`, with the **earliest** departure (the API doesn't guarantee order) and `'1 saída'` in the singular."),
     """String mensagem(Carga<List<Horario>> c) {
  if (c is Carregando) return 'Buscando horários…';
  if (c is Pronto<List<Horario>>) {
    final s = c.dados.first.saida;
    return '${c.dados.length} saídas · próxima ${s.hour}:${s.minute}';
  }
  return 'Erro';
}
""",
     [teste(L("Carregando", "Loading"), "mensagem(Carregando())", "Buscando horários…"),
      teste(L("Falhou com a mensagem", "Failed with the message"), "mensagem(Falhou('sem sinal'))", "Não deu para buscar: sem sinal"),
      teste(L("Vazio", "Empty"), "mensagem(Vazio())", "Nenhum ônibus hoje"),
      teste(L("Pronto, fora de ordem", "Ready, out of order"),
            "mensagem(Pronto([Horario('110', h(9, 40)), Horario('110', h(8, 5)), Horario('110', h(12, 0))]))", "3 saídas · próxima 08:05"),
      teste(L("Pronto, uma saída", "Ready, one departure"), "mensagem(Pronto([Horario('110', h(7, 0))]))", "1 saída · próxima 07:00")],
     """String doisDigitos(int n) => n.toString().padLeft(2, '0');

String mensagem(Carga<List<Horario>> c) => switch (c) {
      Carregando() => 'Buscando horários…',
      Falhou(mensagem: final m) => 'Não deu para buscar: $m',
      Vazio() => 'Nenhum ônibus hoje',
      Pronto(dados: final hs) => resumo(hs),
    };

String resumo(List<Horario> hs) {
  final cedo = hs.reduce((a, b) => a.saida.isBefore(b.saida) ? a : b);
  final quantas = hs.length == 1 ? '1 saída' : '${hs.length} saídas';
  return '$quantas · próxima ${doisDigitos(cedo.saida.hour)}:${doisDigitos(cedo.saida.minute)}';
}
""",
     L("O **switch de expressão** sobre uma sealed tem um caso por subtipo, e os **padrões de objeto** (`Falhou(mensagem: final m)`) já extraem os campos. Se amanhã surgir `Atualizando`, este switch para de compilar, que é exatamente o que se quer. Os testes pegaram três defeitos do código antigo: a primeira saída da lista não é a mais cedo, “8:5” sem `padLeft` e o plural fixo.",
       "A **switch expression** over a sealed class has one case per subtype, and **object patterns** (`Falhou(mensagem: final m)`) pull out the fields. If `Atualizando` shows up tomorrow, this switch stops compiling, which is exactly what you want. The tests caught three faults in the old code: the first departure in the list isn't the earliest, “8:5” without `padLeft`, and the fixed plural."),
     [L("Se amanhã alguém criar um quinto estado, qual forma de escrever faz o compilador apontar esta tela? E qual delas deixa passar em silêncio?", "If someone adds a fifth state tomorrow, which way of writing makes the compiler point at this screen? And which lets it slip through silently?"),
      L("Um caso por estado da classe selada, sem caso genérico. Para a mais cedo, compare as saídas em vez de confiar na ordem da lista.", "One case per state of the sealed class, no catch-all. For the earliest, compare departures instead of trusting the list order.")],
     exige=[regra_codigo(r"switch\s*\(", "Um `switch` sobre a Carga.", "A `switch` over the Carga.")],
     proibe=[regra_codigo(r"\bdefault\b", "Sem `default`: o switch precisa ser exaustivo.", "No `default`: the switch has to be exhaustive."),
             regra_codigo(r"\b_\s*=>|case\s+_\s*:", "Sem caso genérico `_`: um caso por estado.", "No catch-all `_`: one case per state."),
             regra_codigo(r"if\s*\(\s*\w+\s+is\s", "Sem `if (... is ...)`: troque pelos casos do switch.", "No `if (... is ...)`: use switch cases instead.")]),
   escolha(L("Um colega diz que `final List<ItemCarrinho> itens;` já deixa o carrinho imutável, então o `List.unmodifiable` é exagero. O que você responde?", "A colleague says `final List<ItemCarrinho> itens;` already makes the basket immutable, so `List.unmodifiable` is overkill. What do you reply?"),
     [(L("final só impede trocar a lista por outra; itens.add continua mudando o conteúdo", "final only stops the list being swapped for another; itens.add still changes the contents"), True, L("Isso: final protege a variável, não o objeto para onde ela aponta.", "Yes: final protects the variable, not the object it points to.")),
      (L("Está certo: final congela o objeto inteiro, inclusive a lista e cada um dos itens dela", "That's right: final freezes the whole object, including the list and every one of its items"), False, L("final não congela nada dentro do objeto.", "final doesn't freeze anything inside the object.")),
      (L("Basta o construtor ser const: aí a lista recebida também fica congelada", "It's enough for the constructor to be const: then the list passed in is frozen too"), False, L("Um construtor const só congela quando é chamado com const e uma lista const; com lista comum, add continua valendo.", "A const constructor only freezes when called with const and a const list; with an ordinary list, add still works."))],
     L("**final** garante que `itens` sempre aponta para a mesma lista, mas a lista em si continua mutável. Imutabilidade de verdade pede lista não modificável (ou uma cópia defensiva) e itens imutáveis.",
       "**final** guarantees `itens` always points to the same list, but the list itself stays mutable. Real immutability needs an unmodifiable list (or a defensive copy) and immutable items."),
     [L("O que exatamente o final protege?", "What exactly does final protect?"),
      L("A variável não muda; o conteúdo da lista, sim.", "The variable doesn't change; the list's contents do.")])],
  dartp("""class Consulta {
  final String id;
  final String especialidade;
  const Consulta(this.id, this.especialidade);
}

const consultas = [
  Consulta('c1', 'pediatria'),
  Consulta('c2', 'clínica'),
  Consulta('c3', 'pediatria'),
];""", L("Caso novo: o posto quer as consultas por especialidade, e o ponto quer os horários por linha. Em vez de duas funções quase iguais, escreva **uma genérica**: `agruparPor<T>` agrupa uma lista de qualquer tipo por uma chave de texto, mantendo a ordem de chegada das chaves e dentro de cada grupo.",
         "New case: the health centre wants appointments by speciality, and the bus stop wants departures by line. Instead of two near-identical functions, write **one generic** function: `agruparPor<T>` groups a list of any type by a text key, keeping the arrival order of the keys and within each group."),
     """Map<String, List<T>> agruparPor<T>(List<T> itens, String Function(T) chave) {
  return {};
}
""",
     [teste(L("Textos pela inicial", "Strings by initial"), "agruparPor(['ana', 'bia', 'alu', 'caio', 'beto'], (String s) => s[0])", "{a: [ana, alu], b: [bia, beto], c: [caio]}"),
      teste(L("Números por paridade", "Numbers by parity"), "agruparPor([1, 2, 3, 4, 5], (int n) => n.isEven ? 'par' : 'ímpar')", "{ímpar: [1, 3, 5], par: [2, 4]}"),
      teste(L("Consultas por especialidade", "Appointments by speciality"),
            "agruparPor(consultas, (Consulta c) => c.especialidade)['pediatria']!.map((c) => c.id).toList()", "[c1, c3]"),
      teste(L("Ordem das chaves", "Order of the keys"), "agruparPor(consultas, (Consulta c) => c.especialidade).keys.toList()", "[pediatria, clínica]"),
      teste(L("Lista vazia", "Empty list"), "agruparPor(<int>[], (int n) => '$n')", "{}")],
     """Map<String, List<T>> agruparPor<T>(List<T> itens, String Function(T) chave) {
  final grupos = <String, List<T>>{};
  for (final item in itens) {
    grupos.putIfAbsent(chave(item), () => <T>[]).add(item);
  }
  return grupos;
}
""",
     L("`T` é o tipo dos itens: a mesma função serve para `String` por inicial, `int` por paridade e `Consulta` por especialidade, e o compilador confere cada uso (o resultado de consultas é `Map<String, List<Consulta>>`, não `Map<dynamic, dynamic>`; a função de chave precisa receber exatamente um `T`). No app de verdade, um segundo parâmetro de tipo (`agruparPor<T, K>`) deixaria a chave ser qualquer tipo também. `putIfAbsent` cria o grupo na primeira vez e devolve o existente nas outras. Foi o mesmo raciocínio do `agrupar` do carrinho, agora escrito uma vez para qualquer tipo, como `Carga<T>`.",
       "`T` is the item type: the same function works for `String` by initial, `int` by parity and `Consulta` by speciality, and the compiler checks each use (the appointments result is `Map<String, List<Consulta>>`, not `Map<dynamic, dynamic>`; the key function must take exactly a `T`). In the real app, a second type parameter (`agruparPor<T, K>`) would let the key be any type too. `putIfAbsent` creates the group the first time and returns the existing one after that. It's the same reasoning as the basket's `agrupar`, now written once for any type, like `Carga<T>`."),
     [L("O que muda de uma lista para outra é só o tipo dos itens. Como dizer isso ao compilador sem cair em `dynamic`?", "The only thing that changes from one list to another is the item type. How do you tell the compiler that without falling back on `dynamic`?"),
      L("Um Map da chave para a lista do grupo: crie a lista na primeira vez que a chave aparece e depois só acrescente.", "A Map from the key to the group's list: create the list the first time the key shows up, then just append.")]),
  L("Modele para o compilador trabalhar por você: **== e hashCode juntos**, objetos imutáveis com `copyWith`, enum com campos, extension para formatar, generics para escrever uma vez, e **sealed** para nenhum estado ser esquecido.",
    "Model so the compiler works for you: **== and hashCode together**, immutable objects with `copyWith`, enums with fields, extensions to format, generics to write once, and **sealed** so no state is forgotten."),
  [escolha(L("A farmácia guarda o estoque num `Map<Produto, int>`, e o == do Produto usa id, nome e preço. Depois que a API muda o preço da dipirona, `estoque[dipirona]` volta null. Por quê, e qual correção?", "The pharmacy keeps stock in a `Map<Produto, int>`, and Produto's == uses id, name and price. After the API changes the price of dipyrone, `estoque[dipirona]` returns null. Why, and what's the fix?"),
     [(L("Mudou o preço, mudou a chave; use o id (String) como chave do estoque", "New price, new hash, lost key; use the id (a String) as the stock key"), True, L("Isso: estoque é sobre o produto, não sobre o preço do dia.", "Yes: stock is about the product, not today's price.")),
      (L("Map só aceita String e int como chave; chaves de objeto voltam null", "Map only accepts String and int keys; object keys come back null"), False, L("Map aceita qualquer objeto com == e hashCode coerentes.", "Map accepts any object with consistent == and hashCode.")),
      (L("Map compara chaves por identidade; é preciso guardar a mesma instância", "Map compares keys by identity; you have to keep the same instance"), False, L("Com == e hashCode próprios, o Map usa os dois; o problema é que eles mudaram com o preço.", "With custom == and hashCode, Map uses both; the problem is they changed with the price."))],
     L("Igualdade por valor é ótima para comparar dados; para identificar uma coisa ao longo do tempo, use a **identidade estável** (o id).", "Value equality is great for comparing data; to identify a thing over time, use its **stable identity** (the id)."),
     [L("O Produto novo é igual ao antigo pelo ==?", "Is the new Produto equal to the old one by ==?"), L("O que não muda quando o preço muda?", "What doesn't change when the price changes?")]),
   escolha(L("O status do pedido está como String em várias telas: 'pronto', 'Pronto', 'PRONTA'. Um pedido ficou preso em “preparando”. Qual modelagem evita isso?", "The order status is a String across several screens: 'pronto', 'Pronto', 'PRONTA'. An order got stuck on “preparing”. Which model prevents this?"),
     [(L("Constantes de texto num arquivo, comparadas com toLowerCase() em toda tela", "Text constants in one file, compared with toLowerCase() on every screen"), False, L("Ainda é texto: 'PRONTA' e 'pronto' continuam diferentes.", "It's still text: 'PRONTA' and 'pronto' are still different.")),
      (L("Um enum StatusPedido com rótulo, e switch exaustivo em cada tela", "A StatusPedido enum with a label and an exhaustive switch per screen"), True, L("Isso: valores fechados, rótulo num lugar só e o compilador cobrando cada caso.", "Yes: a closed set of values, the label in one place and the compiler demanding each case.")),
      (L("Um int de 0 a 3, documentado num comentário no topo do arquivo", "An int from 0 to 3, documented in a comment at the top of the file"), False, L("Número mágico: nada impede o 7, e o comentário envelhece.", "A magic number: nothing stops 7, and the comment goes stale."))],
     L("Conjunto fechado de valores é **enum**; o rótulo vai num campo do enum.", "A closed set of values is an **enum**; the label goes in a field of the enum."),
     [L("Qual opção o compilador consegue conferir?", "Which option can the compiler check?"), L("Valores fechados, com rótulo junto.", "Closed values, with the label alongside.")]),
   linha(L("No carrinho imutável, o Desfazer volta para um carrinho que já tem o item novo. Qual linha é o defeito?", "In the immutable basket, Undo goes back to a basket that already has the new item. Which line is the bug?"),
     """class Carrinho {
  final List<ItemCarrinho> itens;
  Carrinho(this.itens);

  Carrinho adicionar(Produto p) {
    final novos = itens;
    novos.add(ItemCarrinho(p, 1));
    return Carrinho(novos);
  }
}""", 6,
     L("`final novos = itens;` não copia nada: as duas variáveis apontam para **a mesma lista**, e o `add` muda o carrinho antigo também. A cópia é `[...itens, ItemCarrinho(p, 1)]` (ou `List.of(itens)`), e o construtor guarda `List.unmodifiable` para ninguém de fora repetir o erro.",
       "`final novos = itens;` copies nothing: both variables point to **the same list**, and `add` changes the old basket too. The copy is `[...itens, ItemCarrinho(p, 1)]` (or `List.of(itens)`), and the constructor stores `List.unmodifiable` so no one outside repeats the mistake."),
     [L("Quantas listas existem depois da linha que cria `novos`?", "How many lists exist after the line that creates `novos`?"),
      L("Atribuir uma lista a outra variável não cria uma lista nova.", "Assigning a list to another variable doesn't create a new list.")],
     porques={7: L("O `add` só estraga o antigo porque a lista é a mesma: o problema nasce uma linha antes.", "`add` only spoils the old one because the list is the same: the problem starts one line earlier."),
              8: L("Criar um Carrinho novo está certo; o que ele recebe é que é a lista velha.", "Creating a new Carrinho is right; what it receives is the old list.")})],
  resumo=L("Os favoritos repetem produtos e o Desfazer do carrinho não desfaz.", "Favourites repeat products and the basket's Undo doesn't undo.")))


# ======================= m03d · assíncrono (integradora do ato 1) =======================
API_TESTE = """class ApiException implements Exception {
  final int status;
  ApiException(this.status);
}

class ApiTeste implements ApiKora {
  final int atrasoMs;
  final List<Horario>? dados; // null = o servidor responde 503
  ApiTeste(this.atrasoMs, this.dados);

  @override
  Future<List<Horario>> horarios(String linha) async {
    await Future.delayed(Duration(milliseconds: atrasoMs));
    final d = dados;
    if (d == null) throw ApiException(503);
    return d;
  }
}

class ApiComBug implements ApiKora {
  @override
  Future<List<Horario>> horarios(String linha) async => throw StateError('bug no parser');
}

String descrever(Carga<List<Horario>> c) => switch (c) {
      Carregando() => 'carregando',
      Falhou(mensagem: final m) => 'falhou: $m',
      Vazio() => 'vazio',
      Pronto(dados: final d) => 'pronto: ${d.map((x) => x.saida.hour).join(',')}',
    };

Future<String> qualErro(Future<Object?> f) async {
  try {
    await f;
    return 'nenhum erro subiu';
  } on StateError {
    return 'StateError subiu';
  }
}"""

API_LINHAS = """class ApiLinhas implements ApiKora {
  final Map<String, int> atrasoMs;
  ApiLinhas(this.atrasoMs);

  @override
  Future<List<Horario>> horarios(String linha) async {
    await Future.delayed(Duration(milliseconds: atrasoMs[linha] ?? 10));
    if (linha == 'falha') throw Exception('sem sinal');
    if (linha == '999') return [];
    return [Horario(linha, h(8, 5))];
  }
}

String nome(Carga<List<Horario>> c) => switch (c) {
      Carregando() => 'Carregando',
      Falhou() => 'Falhou',
      Vazio() => 'Vazio',
      Pronto() => 'Pronto',
    };

String detalhe(Carga<List<Horario>> c) => switch (c) {
      Falhou(mensagem: final m) => m,
      Pronto(dados: final d) => d.first.linha,
      _ => '',
    };"""

PAINEL_INICIAL = """
// O painel do ponto de ônibus. Regras:
// 1) trocarLinha põe o estado em Carregando NA HORA (antes de esperar a rede).
// 2) Depois: Pronto(horários), Vazio() se a lista vier vazia,
//    ou Falhou('Sem conexão') se a busca der erro.
// 3) Só a ÚLTIMA troca pode mexer no estado: a resposta de uma troca
//    antiga que chega atrasada é descartada.
// 4) historico guarda o nome de cada estado assumido, em ordem.
class PainelOnibus {
  final ApiKora api;
  PainelOnibus(this.api);

  Carga<List<Horario>> estado = Vazio();
  final historico = <String>[];

  Future<void> trocarLinha(String linha) async {
    final hs = await api.horarios(linha);
    _mudar(Pronto(hs));
  }

  void _mudar(Carga<List<Horario>> novo) {
    estado = novo;
    historico.add(nome(novo));
  }
}
"""

PAINEL_SOLUCAO = """
class PainelOnibus {
  final ApiKora api;
  PainelOnibus(this.api);

  Carga<List<Horario>> estado = Vazio();
  final historico = <String>[];
  int _versao = 0;

  Future<void> trocarLinha(String linha) async {
    final minha = ++_versao;
    _mudar(Carregando());
    final novo = await _buscar(linha);
    if (minha == _versao) _mudar(novo); // chegou atrasada? descarta
  }

  Future<Carga<List<Horario>>> _buscar(String linha) async {
    try {
      final hs = await api.horarios(linha);
      return hs.isEmpty ? Vazio() : Pronto(hs);
    } catch (_) {
      return Falhou('Sem conexão');
    }
  }

  void _mudar(Carga<List<Horario>> novo) {
    estado = novo;
    historico.add(nome(novo));
  }
}
"""

M.append(missao("m03d", 3, L("O 110 que some da tela", "The 110 that vanishes from the screen"), "koala",
  L("No ponto do ônibus 110, o app de Kora tem três defeitos que o Pipo nunca viu no Wi-Fi da oficina. Às vezes a tela fica **girando para sempre**. Às vezes mostra **“Nenhum ônibus hoje”** com o ônibus dobrando a esquina. E quem troca do 110 para o 220 rápido vê **os horários da linha errada**. A Koala fecha o ato com este caso: “Três sintomas, uma raiz: código assíncrono tratado como se fosse síncrono. Você vai juntar tudo do ato: modelos, `Carga` e async.”",
    "At the 110 bus stop, Kora's app has three faults Pipo never saw on the workshop Wi-Fi. Sometimes the screen **spins forever**. Sometimes it says **“No buses today”** with the bus turning the corner. And anyone who switches from the 110 to the 220 quickly sees **the wrong line's times**. Koala closes the act with this case: “Three symptoms, one root: asynchronous code treated as if it were synchronous. You'll bring together everything from the act: models, `Carga` and async.”"),
  L("Uma função `async` devolve um **Future** na hora e continua depois; `await` pausa só aquela função, nunca a tela. O Dart roda numa **thread só** com um **event loop**: primeiro o código síncrono até o fim, depois **todas as microtarefas** (`scheduleMicrotask`, `then` de Future já completo), e só então o próximo **evento** (`Future(...)`, `Timer`, resposta de rede, toque). Erros de um Future só caem no `try` se você der **await dentro do try**. `Future.wait` espera várias buscas **em paralelo** (leva o tempo da mais lenta); `.timeout` transforma espera infinita em `TimeoutException`. **Stream** é uma sequência de valores no tempo: `async*` produz com `yield`, `await for` consome. E como respostas de rede **chegam fora de ordem**, quem dispara buscas seguidas precisa descartar as respostas velhas.",
    "An `async` function returns a **Future** immediately and carries on later; `await` pauses only that function, never the screen. Dart runs on **a single thread** with an **event loop**: first the synchronous code to the end, then **all microtasks** (`scheduleMicrotask`, `then` on an already completed Future), and only then the next **event** (`Future(...)`, `Timer`, network response, tap). A Future's errors only land in the `try` if you **await inside the try**. `Future.wait` waits for several fetches **in parallel** (taking as long as the slowest); `.timeout` turns an endless wait into a `TimeoutException`. A **Stream** is a sequence of values over time: `async*` produces with `yield`, `await for` consumes. And since network responses **arrive out of order**, anything that fires fetches in a row must discard stale responses."),
  [termo(L("Future", "Future"), L("Um valor (ou erro) que vai chegar depois; await espera por ele sem travar a tela.", "A value (or error) that will arrive later; await waits for it without freezing the screen.")),
   termo(L("Event loop", "Event loop"), L("O laço que roda o código síncrono, depois as microtarefas, depois um evento por vez.", "The loop that runs synchronous code, then microtasks, then one event at a time.")),
   termo(L("Stream", "Stream"), L("Uma sequência de valores no tempo, como as posições do GPS do ônibus.", "A sequence of values over time, like the bus's GPS positions.")),
   termo(L("Resposta obsoleta", "Stale response"), L("Resposta de uma busca antiga que chega depois da busca mais nova e não deve ser aplicada.", "A response to an old fetch that arrives after the newest one and must not be applied."))],
  [ordenar(L("Em que ordem as letras aparecem no log?", "In what order do the letters appear in the log?"),
     [L("A", "A"), L("E", "E"), L("C", "C"), L("D", "D"), L("B", "B")],
     L("Primeiro o **código síncrono** até o fim: A e E. Depois **todas as microtarefas**, na ordem em que foram agendadas: C (`scheduleMicrotask`) e D (o `then` de um Future que já nasceu completo vira microtarefa). Por último o **evento** da fila: B (`Future(...)` agenda como um Timer de zero). Saber isso explica por que um `Future(() => ...)` “para depois” ainda roda **depois** de microtarefas agendadas mais tarde.",
       "First the **synchronous code** to the end: A and E. Then **all microtasks**, in the order they were scheduled: C (`scheduleMicrotask`) and D (the `then` of a Future that was born completed becomes a microtask). Last, the queued **event**: B (`Future(...)` schedules like a zero Timer). Knowing this explains why a `Future(() => ...)` “for later” still runs **after** microtasks scheduled later on."),
     [L("O código síncrono termina antes de qualquer callback.", "Synchronous code finishes before any callback."),
      L("Microtarefas (C e D) antes de eventos (B).", "Microtasks (C and D) before events (B).")],
     contexto=codigo("final log = <String>[];\nlog.add('A');\nFuture(() => log.add('B'));\nscheduleMicrotask(() => log.add('C'));\nFuture.value(1).then((_) => log.add('D'));\nlog.add('E');")),
   dartp(HORARIO + "\n\n" + API + "\n\n" + """class ApiFalsa implements ApiKora {
  @override
  Future<List<Horario>> horarios(String linha) async {
    await Future.delayed(const Duration(milliseconds: 30));
    final todos = [
      Horario('110', h(8, 35)), Horario('220', h(8, 10)), Horario('110', h(8, 5)),
      Horario('110', h(7, 50)), Horario('110', h(9, 0)),
    ];
    return todos.where((x) => x.linha == linha).toList();
  }
}""", L("Escreva `proximaSaida`: busque os horários da linha na API e devolva a próxima saída **a partir de agora** (a que sai exatamente agora ainda vale: a pessoa está no ponto), como `'08:35'`, ou `'sem saídas'`. A API não garante ordem e demora um pouco para responder.",
          "Write `proximaSaida`: fetch the line's departures from the API and return the next departure **from now on** (one leaving exactly now still counts: the person is at the stop), as `'08:35'`, or `'sem saídas'`. The API doesn't guarantee order and takes a moment to respond."),
     """Future<String> proximaSaida(ApiKora api, String linha, DateTime agora) async {
  final hs = api.horarios(linha);
  return '$hs';
}
""",
     [teste(L("Às 8h00", "At 8:00"), "await proximaSaida(ApiFalsa(), '110', h(8, 0))", "08:05"),
      teste(L("Saindo agora ainda vale", "Leaving now still counts"), "await proximaSaida(ApiFalsa(), '110', h(8, 5))", "08:05"),
      teste(L("Um minuto depois, já foi", "One minute later, it's gone"), "await proximaSaida(ApiFalsa(), '110', h(8, 6))", "08:35"),
      teste(L("Depois da última", "After the last one"), "await proximaSaida(ApiFalsa(), '110', h(9, 30))", "sem saídas"),
      teste(L("Linha sem horários", "Line with no departures"), "await proximaSaida(ApiFalsa(), '330', h(6, 0))", "sem saídas")],
     """String doisDigitos(int n) => n.toString().padLeft(2, '0');

Future<String> proximaSaida(ApiKora api, String linha, DateTime agora) async {
  final hs = await api.horarios(linha);
  final futuras = hs.where((x) => !x.saida.isBefore(agora)).toList()
    ..sort((a, b) => a.saida.compareTo(b.saida));
  if (futuras.isEmpty) return 'sem saídas';
  final s = futuras.first.saida;
  return '${doisDigitos(s.hour)}:${doisDigitos(s.minute)}';
}
""",
     L("Sem `await`, `hs` é um `Future<List<Horario>>`, não a lista: o texto sai como a descrição de um objeto Future (no Dart de verdade, “Instance of 'Future<List<Horario>>'”). Com `await`, a função pausa até a resposta, sem travar nada. Depois é o Dart do mundo: filtrar com `!isBefore` (às 8h05 o ônibus das 8h05 ainda está no ponto; com `isAfter` ele sumiria da tela bem na hora de embarcar), ordenar com `compareTo` porque a API não garante ordem, e tratar a lista vazia.",
       "Without `await`, `hs` is a `Future<List<Horario>>`, not the list: the text comes out as a description of a Future object (in real Dart, “Instance of 'Future<List<Horario>>'”). With `await`, the function pauses until the response, without freezing anything. After that it's this world's Dart: filter with `!isBefore` (at 8:05 the 8:05 bus is still at the stop; with `isAfter` it would vanish from the screen right at boarding time), sort with `compareTo` because the API doesn't guarantee order, and handle the empty list."),
     [L("O que `api.horarios(linha)` devolve sem await?", "What does `api.horarios(linha)` return without await?"),
      L("Espere a resposta antes de filtrar. Fique com as saídas que não são anteriores a agora (a que sai neste minuto ainda vale) e pegue a mais cedo, sem confiar na ordem da API.", "Wait for the response before filtering. Keep departures that aren't before now (the one leaving this minute still counts) and take the earliest, without trusting the API's order.")]),
   numero(L("A tela do ponto busca três coisas independentes: horários (800 ms), avisos da prefeitura (1200 ms) e clima (500 ms). Com três `await` seguidos leva 2500 ms. Com `Future.wait` nas três, quantos milissegundos leva, sem contar processamento?", "The bus stop screen fetches three independent things: departures (800 ms), council notices (1200 ms) and weather (500 ms). With three `await`s in a row it takes 2500 ms. With `Future.wait` on all three, how many milliseconds does it take, not counting processing?"),
     1200, L("As três buscas começam juntas e o `Future.wait` termina quando a **mais lenta** termina: **1200 ms**. `await` seguidos só fazem sentido quando uma busca depende do resultado da outra.",
             "The three fetches start together and `Future.wait` finishes when the **slowest** finishes: **1200 ms**. Consecutive `await`s only make sense when one fetch depends on another's result."),
     [L("As três começam ao mesmo tempo.", "All three start at the same time."),
      L("O tempo total é o da mais demorada.", "The total time is that of the slowest.")], tolerancia=0, rotulo=L("Tempo com Future.wait", "Time with Future.wait"), unidade=L("ms", "ms"),
     dica_erro=L("Não some os tempos: com Future.wait as buscas correm juntas.", "Don't add the times up: with Future.wait the fetches run together.")),
   dart(L("A tela de horários lê a tabela do mês inteiro, e a rolagem engasga. O Pipo quer jogar **tudo** em `Isolate.run`. Antes, ele mediu no aparelho mais fraco da faixa e anotou: copiar a entrada para outro isolate custa cerca de **1 ms a cada 1.000.000 de bytes**. Escreva `orcamentoMs` (tempo de um quadro: 1000 / fps) e `onde`, que decide onde cada tarefa roda: `'principal'` se ela cabe em **metade** do quadro (sobra tempo para o próprio Flutter desenhar); senão, `'pedacos'` na **web** (lá não há isolate de verdade: `compute` roda na mesma thread) ou quando copiar a entrada custa **tanto quanto ou mais** que a tarefa; nos outros casos, `'isolate'`.",
          "The departures screen reads the whole month's timetable, and scrolling stutters. Pipo wants to throw **everything** into `Isolate.run`. First he measured on the weakest phone in the range and noted: copying the input to another isolate costs about **1 ms per 1,000,000 bytes**. Write `orcamentoMs` (one frame's time: 1000 / fps) and `onde`, which decides where each task runs: `'principal'` if it fits in **half** a frame (leaving time for Flutter itself to draw); otherwise `'pedacos'` on the **web** (there are no real isolates there: `compute` runs on the same thread) or when copying the input costs **as much as or more** than the task; in every other case, `'isolate'`."),
     """// Hoje: tudo que passa de 16 ms vai para isolate, em qualquer aparelho e plataforma.
double orcamentoMs(int fps) => 16;

String onde({required double ms, required int bytesEntrada, required int fps, required bool web}) {
  return ms > 16 ? 'isolate' : 'principal';
}
""",
     [teste(L("Quadro a 60 Hz", "Frame at 60 Hz"), "orcamentoMs(60).toStringAsFixed(1)", "16.7"),
      teste(L("Quadro a 120 Hz", "Frame at 120 Hz"), "orcamentoMs(120).toStringAsFixed(1)", "8.3"),
      teste(L("3 ms a 60 Hz cabe", "3 ms at 60 Hz fits"), "onde(ms: 3, bytesEntrada: 50000, fps: 60, web: false)", "principal"),
      teste(L("6 ms a 60 Hz ainda cabe", "6 ms at 60 Hz still fits"), "onde(ms: 6, bytesEntrada: 200000, fps: 60, web: false)", "principal"),
      teste(L("6 ms a 120 Hz não cabe", "6 ms at 120 Hz doesn't fit"), "onde(ms: 6, bytesEntrada: 200000, fps: 120, web: false)", "isolate"),
      teste(L("Na web não há isolate", "No isolates on the web"), "onde(ms: 40, bytesEntrada: 100000, fps: 60, web: true)", "pedacos"),
      teste(L("Copiar custa mais que fazer", "Copying costs more than doing"), "onde(ms: 20, bytesEntrada: 30000000, fps: 60, web: false)", "pedacos"),
      teste(L("Tabela grande e lenta", "Big, slow table"), "onde(ms: 120, bytesEntrada: 2000000, fps: 60, web: false)", "isolate"),
      teste(L("Empate na cópia", "Copy cost ties"), "onde(ms: 5, bytesEntrada: 5000000, fps: 120, web: false)", "pedacos")],
     """double orcamentoMs(int fps) => 1000 / fps;

String onde({required double ms, required int bytesEntrada, required int fps, required bool web}) {
  if (ms <= orcamentoMs(fps) / 2) return 'principal';
  if (web) return 'pedacos';
  final copiaMs = bytesEntrada / 1000000;
  if (copiaMs >= ms) return 'pedacos';
  return 'isolate';
}
""",
     L("O Dart da tela roda numa thread só: tarefa que passa do quadro (16,7 ms a 60 Hz, **8,3 ms a 120 Hz**) faz a rolagem engasgar, e o Flutter ainda precisa de parte desse tempo para desenhar. `Isolate.run` resolve trabalho pesado de CPU, mas **não é de graça**: a entrada é **copiada** para o outro isolate (o resultado volta sem cópia, porque o `Isolate.run` usa `Isolate.exit`), e na **web** não existem isolates de verdade: `compute` roda na mesma thread. Por isso a decisão vem de **medição** no aparelho mais fraco, em modo profile: às vezes o certo é dividir em pedaços (processar 200 linhas por quadro) ou mandar o servidor entregar a tabela já pronta.",
       "The screen's Dart runs on a single thread: a task longer than a frame (16.7 ms at 60 Hz, **8.3 ms at 120 Hz**) makes scrolling stutter, and Flutter still needs part of that time to draw. `Isolate.run` solves heavy CPU work, but **it isn't free**: the input is **copied** to the other isolate (the result comes back without a copy, because `Isolate.run` uses `Isolate.exit`), and on the **web** there are no real isolates: `compute` runs on the same thread. That's why the decision comes from **measuring** on the weakest device, in profile mode: sometimes the right move is to split the work into chunks (200 rows per frame) or have the server deliver the table ready-made."),
     [L("O mesmo trabalho de 6 ms é rápido ou lento? Depende de quê?", "Is the same 6 ms of work fast or slow? What does it depend on?"),
      L("Mandar para outro isolate tem um preço antes de começar, e numa das plataformas nem existe outro isolate.", "Sending to another isolate has a price before it even starts, and on one of the platforms there is no other isolate at all.")]),
   linha(L("O Pipo jura que tratou o erro, mas quando a API cai a tela quebra com exceção não tratada. Qual linha deixa o erro escapar do try?", "Pipo swears he handled the error, but when the API goes down the screen breaks with an unhandled exception. Which line lets the error escape the try?"),
     "Future<List<Horario>> buscar(ApiKora api, String linha) async {\n  try {\n    return api.horarios(linha);\n  } on TimeoutException {\n    return [];\n  } catch (e) {\n    registrarErro(e);\n    return [];\n  }\n}",
     3,
     L("`return api.horarios(linha);` devolve o Future **sem esperar** por ele. A função sai do `try` na hora, e o erro acontece depois, quando ninguém mais está dentro do `try`. Com `return await api.horarios(linha);`, o erro acontece **durante** o await, dentro do try, e cai no catch. O lint `unawaited_futures` e o hábito de `return await` dentro de `try` evitam isso.",
       "`return api.horarios(linha);` returns the Future **without waiting** for it. The function leaves the `try` immediately, and the error happens later, when nobody is inside the `try` any more. With `return await api.horarios(linha);`, the error happens **during** the await, inside the try, and lands in the catch. The `unawaited_futures` lint and the habit of `return await` inside `try` prevent this."),
     [L("Quando exatamente o erro da rede acontece, e onde a função está nesse momento?", "When exactly does the network error happen, and where is the function at that moment?"),
      L("Pense no que o try consegue capturar: só o que dá errado antes de a função sair dele.", "Think about what the try can catch: only what goes wrong before the function leaves it.")],
     porques={6: L("O catch está certo; o problema é o erro nunca chegar até ele.", "The catch is fine; the problem is the error never reaching it."),
              4: L("Tratar TimeoutException à parte está certo.", "Handling TimeoutException separately is fine.")}),
   dartp("import 'dart:async';\n\n" + HORARIO + "\n\n" + CARGA + "\n\n" + API + "\n\n" + API_TESTE, L("Escreva `carregar`: busque os horários e devolva o estado certo para a tela. Demorou mais que `limite` dá `Falhou('A rede está lenta. Tente de novo.')`; `ApiException` dá `Falhou('Serviço fora do ar (503)')` com o status; lista vazia dá `Vazio()`; senão `Pronto` com os horários **em ordem de saída**. Qualquer outro erro é bug: deixe subir.",
          "Write `carregar`: fetch the departures and return the right state for the screen. Taking longer than `limite` gives `Falhou('A rede está lenta. Tente de novo.')`; `ApiException` gives `Falhou('Serviço fora do ar (503)')` with the status; an empty list gives `Vazio()`; otherwise `Pronto` with the departures **in departure order**. Any other error is a bug: let it propagate."),
     """Future<Carga<List<Horario>>> carregar(ApiKora api, String linha,
    {Duration limite = const Duration(milliseconds: 300)}) async {
  final hs = await api.horarios(linha);
  return Pronto(hs);
}
""",
     [teste(L("Pronto e em ordem", "Ready and in order"), "descrever(await carregar(ApiTeste(10, [Horario('110', h(9, 0)), Horario('110', h(7, 0))]), '110'))", "pronto: 7,9"),
      teste(L("Lista vazia", "Empty list"), "descrever(await carregar(ApiTeste(10, []), '110'))", "vazio"),
      teste(L("Servidor fora do ar", "Server down"), "descrever(await carregar(ApiTeste(10, null), '110'))", "falhou: Serviço fora do ar (503)"),
      teste(L("Rede lenta", "Slow network"), "descrever(await carregar(ApiTeste(600, [Horario('110', h(7, 0))]), '110'))", "falhou: A rede está lenta. Tente de novo."),
      teste(L("Limite maior, mesma rede", "Longer limit, same network"), "descrever(await carregar(ApiTeste(600, [Horario('110', h(7, 0))]), '110', limite: const Duration(milliseconds: 1200)))", "pronto: 7"),
      teste(L("Bug não é engolido", "A bug isn't swallowed"), "await qualErro(carregar(ApiComBug(), '110'))", "StateError subiu")],
     """Future<Carga<List<Horario>>> carregar(ApiKora api, String linha,
    {Duration limite = const Duration(milliseconds: 300)}) async {
  try {
    final hs = await api.horarios(linha).timeout(limite);
    if (hs.isEmpty) return Vazio();
    final ordenados = [...hs]..sort((a, b) => a.saida.compareTo(b.saida));
    return Pronto(ordenados);
  } on TimeoutException {
    return Falhou('A rede está lenta. Tente de novo.');
  } on ApiException catch (e) {
    return Falhou('Serviço fora do ar (${e.status})');
  }
}
""",
     L("Os três sintomas do 110 estão aqui. **Girando para sempre**: sem `.timeout`, uma rede que nunca responde deixa a tela em Carregando eternamente. **“Nenhum ônibus” com o ônibus na esquina**: quem faz `catch (e) { return Vazio(); }` confunde erro com lista vazia; aqui cada caso tem seu estado. E o `on ... catch` só pega o que você sabe tratar: um `StateError` é bug do código e precisa aparecer no relatório de erros, não virar uma mensagem simpática. O `await` está **dentro** do `try`, por isso os erros caem nele.",
       "The 110's three symptoms are here. **Spinning forever**: without `.timeout`, a network that never answers leaves the screen in Carregando for ever. **“No buses” with the bus on the corner**: anyone who writes `catch (e) { return Vazio(); }` confuses an error with an empty list; here each case has its own state. And `on ... catch` only catches what you know how to handle: a `StateError` is a code bug and must show up in the crash report, not turn into a friendly message. The `await` is **inside** the `try`, which is why the errors land there."),
     [L("Quais são os três sintomas do 110, e qual situação da rede causa cada um?", "What are the 110's three symptoms, and which network situation causes each one?"),
      L("São três saídas diferentes: tempo esgotado, erro conhecido da API e lista vazia. Erro que você não conhece não deve ser capturado.", "There are three different outcomes: time ran out, a known API error and an empty list. An error you don't know shouldn't be caught.")]),
   dart(L("O GPS do 110 manda, de tempos em tempos, quantos minutos faltam. Escreva `avisos` com `async*` e `await for`: 2 ou mais dá `'Chega em N min'`, 1 dá `'Falta 1 minuto'`, 0 dá `'Chegando agora'` e **encerra** a stream. Valores negativos (falha do GPS) são ignorados, e um valor igual ao último aviso não se repete.",
          "The 110's GPS sends, every so often, how many minutes are left. Write `avisos` with `async*` and `await for`: 2 or more gives `'Chega em N min'`, 1 gives `'Falta 1 minuto'`, 0 gives `'Chegando agora'` and **ends** the stream. Negative values (GPS glitches) are ignored, and a value equal to the last notice isn't repeated."),
     """Stream<String> avisos(Stream<int> minutos) async* {
  await for (final m in minutos) {
    yield 'Chega em $m min';
  }
}
""",
     [teste(L("Chegada normal", "Normal arrival"), "await avisos(Stream.fromIterable([5, 3, 3, 1, 0, 4])).toList()", "[Chega em 5 min, Chega em 3 min, Falta 1 minuto, Chegando agora]"),
      teste(L("Ignora negativo e repetido", "Ignores negative and repeated"), "await avisos(Stream.fromIterable([2, -1, 2, 0])).toList()", "[Chega em 2 min, Chegando agora]"),
      teste(L("Encerra no zero", "Ends at zero"), "await avisos(Stream.fromIterable([0, 7, 6])).toList()", "[Chegando agora]"),
      teste(L("Stream vazia", "Empty stream"), "await avisos(Stream.fromIterable(<int>[])).toList()", "[]")],
     """Stream<String> avisos(Stream<int> minutos) async* {
  int? anterior;
  await for (final m in minutos) {
    if (m < 0 || m == anterior) continue;
    anterior = m;
    if (m == 0) {
      yield 'Chegando agora';
      return;
    }
    yield m == 1 ? 'Falta 1 minuto' : 'Chega em $m min';
  }
}
""",
     L("`async*` cria uma Stream: cada `yield` emite um valor para quem escuta. `await for` consome outra Stream valor a valor, no ritmo em que chegam. `continue` pula o valor ruim, a variável `anterior` evita aviso repetido, e `return` dentro de um `async*` **encerra** a Stream e cancela a assinatura da stream do GPS. No Flutter, um `StreamBuilder` desenharia cada aviso; a lógica, testável, fica aqui.",
       "`async*` creates a Stream: each `yield` emits a value to whoever is listening. `await for` consumes another Stream value by value, at the pace they arrive. `continue` skips the bad value, the `anterior` variable avoids repeated notices, and `return` inside an `async*` **ends** the Stream and cancels the subscription to the GPS stream. In Flutter, a `StreamBuilder` would draw each notice; the logic, which you can test, lives here."),
     [L("Guarde o último minuto avisado numa variável e use `continue` para pular negativos e repetidos.", "Keep the last minute announced in a variable and use `continue` to skip negatives and repeats."),
      L("Numa função async*, cada aviso sai com yield, e sair da função encerra a stream. Guarde o último aviso para não repetir.", "In an async* function each notice goes out with yield, and leaving the function ends the stream. Keep the last notice so it isn't repeated.")],
     exige=[regra_codigo(r"async\*", "A função é `async*`.", "The function is `async*`."), regra_codigo(r"await\s+for\s*\(", "Lê os minutos com `await for`.", "Reads the minutes with `await for`.")]),
   escolha(L("No Wi-Fi da oficina o Pipo nunca viu, mas no ponto, com 3G, quem troca do 110 para o 220 rápido às vezes vê os horários do 110 com o título 220. Qual é a explicação?", "Pipo never saw it on the workshop Wi-Fi, but at the stop, on 3G, anyone who switches from the 110 to the 220 quickly sometimes sees the 110's times under the 220 title. What's the explanation?"),
     [(L("Respostas fora de ordem: a do 110, mais lenta, chega depois e sobrescreve a do 220", "Out-of-order responses: the slower 110 one arrives later and overwrites the 220's"), True, L("Isso: na rede rápida a ordem de chegada coincide com a de pedido, e o bug some.", "Yes: on a fast network the arrival order matches the request order, and the bug hides.")),
      (L("O cache HTTP do aparelho devolve a resposta do 110 para o pedido do 220", "The device's HTTP cache returns the 110's response for the 220's request"), False, L("Pedidos para linhas diferentes têm endereços diferentes; o cache não troca um pelo outro.", "Requests for different lines have different URLs; the cache doesn't swap one for the other.")),
      (L("O Dart roda as duas buscas em threads diferentes e a última a começar é a que perde", "Dart runs the two fetches on different threads and the last one to start is the one that loses"), False, L("O código Dart roda numa thread só; o que varia é quando cada resposta chega.", "Dart code runs on a single thread; what varies is when each response arrives."))],
     L("É uma **condição de corrida**: duas buscas em voo, e quem termina por último vence, não quem foi pedida por último. Rede rápida esconde o bug porque as respostas chegam na ordem dos pedidos. A correção é marcar cada busca e só aplicar a resposta da mais recente.",
       "It's a **race condition**: two fetches in flight, and whichever finishes last wins, not whichever was requested last. A fast network hides the bug because responses arrive in request order. The fix is to tag each fetch and only apply the most recent one's response."),
     [L("Qual resposta chega por último numa rede lenta e irregular?", "Which response arrives last on a slow, irregular network?"),
      L("Ordem de chegada não é ordem de pedido.", "Arrival order isn't request order.")]),
   dartp(HORARIO + "\n\n" + CARGA + "\n\n" + API + "\n\n" + API_LINHAS, L("**Desafio do ato.** Escreva o `PainelOnibus` que junta tudo: modelos, `Carga` e async. `trocarLinha` põe `Carregando` **na hora**, depois `Pronto`, `Vazio()` (lista vazia) ou `Falhou('Sem conexão')` (erro), e **só a última troca** pode mexer no estado: resposta atrasada de uma troca antiga é descartada. `historico` guarda o nome de cada estado assumido.",
          "**Act challenge.** Write the `PainelOnibus` that brings it all together: models, `Carga` and async. `trocarLinha` sets `Carregando` **immediately**, then `Pronto`, `Vazio()` (empty list) or `Falhou('Sem conexão')` (error), and **only the latest switch** may change the state: a late response from an older switch is discarded. `historico` keeps the name of each state taken on."),
     PAINEL_INICIAL.lstrip("\n"),
     [teste(L("Caminho feliz", "Happy path"), "await (() async { final p = PainelOnibus(ApiLinhas({})); await p.trocarLinha('110'); return p.historico; })()", "[Carregando, Pronto]"),
      teste(L("Carregando na hora", "Carregando immediately"), "(() { final p = PainelOnibus(ApiLinhas({})); p.trocarLinha('110'); return nome(p.estado); })()", "Carregando"),
      teste(L("Lista vazia", "Empty list"), "await (() async { final p = PainelOnibus(ApiLinhas({})); await p.trocarLinha('999'); return p.historico; })()", "[Carregando, Vazio]"),
      teste(L("Erro de rede", "Network error"), "await (() async { final p = PainelOnibus(ApiLinhas({})); await p.trocarLinha('falha'); return '${p.historico} ${detalhe(p.estado)}'; })()", "[Carregando, Falhou] Sem conexão"),
      teste(L("Corrida: 110 lento, 220 rápido", "Race: slow 110, fast 220"),
            "await (() async { final p = PainelOnibus(ApiLinhas({'110': 250, '220': 20})); final a = p.trocarLinha('110'); final b = p.trocarLinha('220'); await Future.wait([a, b]); return '${p.historico} ${detalhe(p.estado)}'; })()",
            "[Carregando, Carregando, Pronto] 220"),
      teste(L("Corrida: erro antigo não apaga o novo", "Race: an old error doesn't wipe the new one"),
            "await (() async { final p = PainelOnibus(ApiLinhas({'falha': 250, '110': 20})); final a = p.trocarLinha('falha'); final b = p.trocarLinha('110'); await Future.wait([a, b]); return '${p.historico} ${detalhe(p.estado)}'; })()",
            "[Carregando, Carregando, Pronto] 110")],
     PAINEL_SOLUCAO.lstrip("\n"),
     L("Cada peça do ato aparece aqui. `_mudar(Carregando())` **antes** do `await` faz a tela reagir no mesmo quadro do toque. O `try/catch` dentro de `_buscar` envolve o `await`, então o erro cai nele e vira `Falhou`, nunca um app quebrado. E o contador `_versao` resolve a corrida: cada troca guarda o número dela e, quando a resposta chega, só aplica se ainda for a mais recente. Sem isso, o 110 lento chegaria por último e venceria. É o mesmo padrão que, no mundo 5, aparece como “cancelar a busca anterior” e, no mundo 9, como idempotência e retry.",
       "Every piece of the act shows up here. `_mudar(Carregando())` **before** the `await` makes the screen react in the same frame as the tap. The `try/catch` inside `_buscar` wraps the `await`, so the error lands there and becomes `Falhou`, never a crashed app. And the `_versao` counter solves the race: each switch keeps its own number and, when the response arrives, only applies it if it's still the latest. Without it, the slow 110 would arrive last and win. It's the same pattern that shows up in world 5 as “cancel the previous fetch” and in world 9 as idempotency and retry."),
     [L("Duas trocas estão em voo e a mais antiga responde por último. O que a resposta precisa saber sobre si mesma para decidir se ainda vale?", "Two switches are in flight and the older one answers last. What does the response need to know about itself to decide whether it still counts?"),
      L("Dê um número a cada troca. Quando a resposta chegar, compare com o número da troca mais recente antes de mexer no estado.", "Give each switch a number. When the response arrives, compare it with the latest switch's number before touching the state.")])],
  escolha(L("Caso novo, no posto de saúde: a lista de consultas atualiza ao puxar a tela para baixo. Com rede ruim, quem puxa duas vezes seguidas vê a lista piscar e terminar na versão **antiga**. Qual correção e qual raciocínio estão certos?", "New case, at the health centre: the appointment list refreshes when you pull the screen down. On a bad network, anyone who pulls twice in a row sees the list flicker and end on the **old** version. Which fix and which reasoning are right?"),
     [(L("Numerar cada busca e aplicar só a mais recente, pois as respostas terminam fora de ordem", "Number each fetch and only apply the latest, because responses can finish in any order"), True, L("Isso: a segunda busca pode responder antes da primeira, e a primeira, atrasada, sobrescreve.", "Yes: the second fetch can respond before the first, and the late first one overwrites it.")),
      (L("Trocar o await por then, porque o then entrega as respostas na mesma ordem dos pedidos", "Swap await for then, because then delivers responses in the same order as the requests"), False, L("then e await são a mesma coisa por baixo; nenhum reordena a rede.", "then and await are the same thing underneath; neither reorders the network.")),
      (L("Aumentar o timeout para 30 s, porque a resposta antiga só vence quando a nova estoura o tempo", "Raise the timeout to 30 s, because the old response only wins when the new one times out"), False, L("A antiga vence chegando por último, sem timeout nenhum; esperar mais só piora.", "The old one wins by arriving last, with no timeout at all; waiting longer only makes it worse."))],
     L("É a mesma corrida do painel do ônibus em outra tela: buscas sobrepostas, respostas fora de ordem, a última a chegar vence. A defesa também é a mesma: identificar a busca mais recente e descartar o resto (ou cancelar a anterior). Rede rápida esconde; teste com atraso artificial, como os testes do desafio fizeram.",
       "It's the same race as the bus panel on another screen: overlapping fetches, out-of-order responses, the last to arrive wins. The defence is the same too: identify the latest fetch and discard the rest (or cancel the previous one). A fast network hides it; test with artificial delay, as the challenge's tests did."),
     [L("Qual das duas buscas responde por último numa rede irregular?", "Which of the two fetches responds last on an irregular network?"),
      L("É o mesmo padrão do PainelOnibus.", "It's the same pattern as PainelOnibus.")]),
  L("Async no Dart: **await dentro do try**, `.timeout` para não esperar para sempre, `Future.wait` para buscas independentes, Streams com `async*`/`await for`, um estado de `Carga` para cada situação, e **só a resposta mais recente** muda a tela.",
    "Async in Dart: **await inside the try**, `.timeout` so you never wait for ever, `Future.wait` for independent fetches, Streams with `async*`/`await for`, a `Carga` state for each situation, and **only the latest response** changes the screen."),
  [escolha(L("Ao abrir, a tela do posto faz `final perfil = await buscarPerfil(); final consultas = await buscarConsultas();`. Uma busca não depende da outra, e a tela demora a soma das duas. O que fazer?", "On opening, the health centre screen does `final perfil = await buscarPerfil(); final consultas = await buscarConsultas();`. Neither fetch depends on the other, and the screen takes the sum of both. What should be done?"),
     [(L("Encadear com then, que dispara as duas buscas juntas numa linha só, sem Future.wait", "Chain them with then, which fires both fetches together in one line, no Future.wait"), False, L("then encadeado continua esperando a primeira para começar a segunda.", "Chained then still waits for the first before starting the second.")),
      (L("Pôr as duas num async*, que no Dart roda cada yield numa thread separada", "Put both in an async*, which in Dart runs each yield on a separate thread"), False, L("async* produz uma Stream na mesma thread; não paraleliza nada.", "async* produces a Stream on the same thread; it parallelises nothing.")),
      (L("Iniciar as duas e esperar com Future.wait: o tempo total vira o da mais lenta", "Start both and wait with Future.wait: the time becomes that of the slower one"), True, L("Isso: as duas correm juntas.", "Yes: both run together."))],
     L("Buscas independentes: `Future.wait`. Dependentes: await em sequência.", "Independent fetches: `Future.wait`. Dependent ones: await in sequence."),
     [L("As buscas dependem uma da outra?", "Do the fetches depend on each other?"), L("Espere as duas ao mesmo tempo.", "Wait for both at once.")]),
   escolha(L("O Pipo agenda `Future(() => mostrarAviso())` e, logo depois, `scheduleMicrotask(() => salvarRascunho())`. Qual roda primeiro?", "Pipo schedules `Future(() => mostrarAviso())` and, right after, `scheduleMicrotask(() => salvarRascunho())`. Which runs first?"),
     [(L("salvarRascunho, porque toda microtarefa roda antes do próximo evento da fila", "salvarRascunho, because every microtask runs before the next queued event"), True, L("Isso: a fila de microtarefas esvazia antes de qualquer evento.", "Yes: the microtask queue empties before any event.")),
      (L("mostrarAviso, porque foi agendado antes e a fila do Dart é uma só, por ordem", "mostrarAviso, because it was scheduled first and Dart has a single queue, in order"), False, L("São duas filas: microtarefas e eventos, nessa prioridade.", "There are two queues: microtasks and events, in that priority.")),
      (L("Os dois rodam juntos, cada um num isolate, e a ordem muda a cada execução", "Both run together, each in an isolate, and the order changes on every run"), False, L("Nenhum dos dois cria isolate; a ordem é determinística.", "Neither creates an isolate; the order is deterministic."))],
     L("Microtarefas primeiro, depois um evento por vez.", "Microtasks first, then one event at a time."),
     [L("Lembre do log A, E, C, D, B.", "Remember the log A, E, C, D, B."), L("Microtarefa antes de evento.", "Microtask before event.")]),
   linha(L("No aparelho, a importação da tabela quebra com **Illegal argument in isolate message: object is unsendable**. Qual linha manda para o isolate algo que não pode ir?", "On the device, importing the table crashes with **Illegal argument in isolate message: object is unsendable**. Which line sends the isolate something that can't go?"),
     """class TelaHorarios {
  final avisos = StreamController<String>();
  String csv = '';

  Future<List<Horario>> importar() async {
    final texto = csv;
    final manha = await Isolate.run(() => lerHorarios(texto, ate: 12));
    final tarde = await Isolate.run(() => lerHorarios(csv, desde: 12));
    avisos.add('${manha.length + tarde.length} saídas');
    return [...manha, ...tarde];
  }
}""", 8,
     L("Na linha 8, `csv` é `this.csv`: o fecho captura **o objeto inteiro** (`this`), e com ele o `StreamController`, que não pode ser copiado para outro isolate. A linha 7 faz do jeito certo: copia o texto para uma variável local antes, e o fecho leva só a String. Regra prática: o que entra no `Isolate.run` são dados simples (texto, números, listas e mapas deles), nunca a tela ou o State.",
       "On line 8, `csv` is `this.csv`: the closure captures **the whole object** (`this`), and with it the `StreamController`, which can't be copied to another isolate. Line 7 does it right: it copies the text into a local variable first, and the closure carries only the String. Rule of thumb: what goes into `Isolate.run` is plain data (strings, numbers, lists and maps of them), never the screen or the State."),
     [L("As linhas 7 e 8 fazem quase o mesmo. O que cada fecho leva junto?", "Lines 7 and 8 do almost the same thing. What does each closure carry along?"),
      L("Usar um campo dentro de um fecho é usar `this`.", "Using a field inside a closure means using `this`.")],
     porques={7: L("Aqui o fecho captura só `texto`, uma String local: isso pode ir para o isolate.", "Here the closure captures only `texto`, a local String: that can go to the isolate."),
              2: L("Ter um StreamController no objeto não é problema enquanto ele fica na thread principal.", "Having a StreamController in the object is fine as long as it stays on the main thread."),
              9: L("O `add` roda na thread principal, depois de os dois isolates terminarem.", "The `add` runs on the main thread, after both isolates have finished.")}),
   dart(L("A tela de avisos deve mostrar `'Sem avisos agora'` quando a API falha, mas o Pipo vê exceção não tratada no ponto do 110. Corrija `avisoDoDia` sem tirar o `try`.",
          "The notices screen should show `'Sem avisos agora'` when the API fails, but Pipo sees an unhandled exception at the 110's stop. Fix `avisoDoDia` without removing the `try`."),
     """Future<String> avisoDoDia(Future<String> Function() buscar) async {
  try {
    return buscar();
  } catch (e) {
    return 'Sem avisos agora';
  }
}
""",
     [teste(L("API respondeu", "API answered"), "await avisoDoDia(() async => 'Feriado: ônibus de domingo')", "Feriado: ônibus de domingo"),
      teste(L("API caiu", "API went down"), "await avisoDoDia(() async => throw Exception('503'))", "Sem avisos agora"),
      teste(L("Falha depois de esperar", "Fails after a wait"), "await avisoDoDia(() async { await Future.delayed(const Duration(milliseconds: 20)); throw Exception('timeout'); })", "Sem avisos agora")],
     """Future<String> avisoDoDia(Future<String> Function() buscar) async {
  try {
    return await buscar();
  } catch (e) {
    return 'Sem avisos agora';
  }
}
""",
     L("Sem `await`, o `return` entrega o Future para quem chamou e a função **sai do try** antes de a falha acontecer: o erro estoura do lado de fora. Com `return await`, a função espera ali dentro e o `catch` pega. Por isso o lint `unawaited_futures` e a regra de sempre usar `await` dentro de `try`.",
       "Without `await`, `return` hands the Future to the caller and the function **leaves the try** before the failure happens: the error blows up outside. With `return await`, the function waits right there and the `catch` gets it. That's why the `unawaited_futures` lint exists, and the rule of always awaiting inside a `try`."),
     [L("Quando a falha acontece, a função ainda está dentro do try?", "When the failure happens, is the function still inside the try?"),
      L("O try só protege o que é esperado dentro dele.", "The try only protects what is awaited inside it.")],
     exige=[regra_codigo(r"try\s*\{", "Mantém o `try`.", "Keeps the `try`.")])],
  resumo=L("No ponto do 110, a tela gira para sempre, diz que não há ônibus e mostra a linha errada.", "At the 110 stop, the screen spins for ever, says there are no buses and shows the wrong line."),
  desafio=True))
