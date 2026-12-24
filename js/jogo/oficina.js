// Koala.app: a oficina. Cada cenário é um pedaço de app Flutter de verdade; a pessoa mexe nos ajustes,
// vê o código Dart que sai deles e a prévia simulada do celular (com as mesmas regras de layout,
// estado e ciclo de vida que o Flutter aplica), e o relatório diz o que passou e o que falhou.
// Módulo puro (sem DOM): o jogo desenha a prévia e testes/oficina.mjs confere cada exercício no Node.
//
// simular(cenario, cfg) -> { telas: [{ rot, largura, itens: [...] }], codigo: [linhas], checagens: { nome: { ok, pt, en } } }
// cumpre(meta, r)       -> true quando todas as checagens pedidas em meta passam
//
// Os números (largura de texto, altura de item) são aproximações para a prévia; o que importa é a regra
// que o Flutter aplica: Row não quebra linha, Column não rola, setState pede um novo build, e assim por diante.

const L = (pt, en) => ({ pt, en });
const chk = (ok, pt, en) => ({ ok: !!ok, pt, en });

export const OFICINAS = {
  linha: {
    titulo: L('Linha de produto da padaria', 'Bakery product row'),
    controles: {
      envolver: ['nada', 'Expanded', 'Flexible', 'SizedBox220'],
      corte: ['nenhum', 'ellipsis'],
    },
    padrao: { envolver: 'nada', corte: 'nenhum' },
    checagens: ['sem_estouro', 'uma_linha'],
  },
  rolagem: {
    titulo: L('Cardápio da padaria', 'Bakery menu'),
    controles: {
      estrutura: ['Column', 'ScrollColumn', 'ListView', 'ListViewBuilder'],
      itens: [8, 60, 5000],
    },
    padrao: { estrutura: 'Column', itens: 60 },
    checagens: ['sem_estouro', 'constroi_pouco'],
  },
  responsivo: {
    titulo: L('Vitrine em várias larguras', 'Shop window at several widths'),
    controles: {
      ponto: [360, 600, 840],
      colunas: [2, 3, 4],
      medida: ['MediaQuery', 'LayoutBuilder'],
    },
    padrao: { ponto: 840, colunas: 4, medida: 'MediaQuery' },
    checagens: ['celular_uma', 'aproveita', 'legivel'],
  },
  estado: {
    titulo: L('Contador do carrinho', 'Cart counter'),
    controles: {
      onde: ['build', 'stateless', 'state'],
      atualiza: ['nao', 'setState'],
    },
    padrao: { onde: 'build', atualiza: 'nao' },
    checagens: ['compila', 'mostra_3'],
  },
  ciclo: {
    titulo: L('Tela que busca o pedido', 'Screen that fetches the order'),
    controles: {
      guarda: ['nenhuma', 'mounted'],
      timer: ['esquece', 'cancela'],
    },
    padrao: { guarda: 'nenhuma', timer: 'esquece' },
    checagens: ['sem_erro', 'sem_vazamento'],
  },
  rotas: {
    titulo: L('Da lista ao detalhe e de volta', 'From the list to the detail and back'),
    controles: {
      abre: ['push', 'pushReplacement'],
      volta: ['pop', 'popValor'],
      espera: ['ignora', 'await'],
    },
    padrao: { abre: 'pushReplacement', volta: 'pop', espera: 'ignora' },
    checagens: ['mantem_filtro', 'recebe_resultado'],
  },
  formulario: {
    titulo: L('Cadastro na farmácia', 'Pharmacy sign-up'),
    controles: {
      quando: ['disabled', 'always', 'onUserInteraction'],
      regra: ['naoVazio', 'onzeDigitos', 'soNumeros'],
      teclado: ['text', 'phone'],
    },
    padrao: { quando: 'always', regra: 'naoVazio', teclado: 'text' },
    checagens: ['sem_erro_inicio', 'aceita_valido', 'recusa_invalido', 'teclado_certo'],
  },
  rede: {
    titulo: L('Horários do ônibus pela API', 'Bus times from the API'),
    controles: {
      carregando: [false, true],
      erro: ['ignora', 'cru', 'amigavel'],
      limite: ['sem', 'dez'],
      vazio: [false, true],
    },
    padrao: { carregando: false, erro: 'ignora', limite: 'sem', vazio: false },
    checagens: ['trata_carregando', 'trata_erro', 'trata_lenta', 'trata_vazio'],
  },
  acessivel: {
    titulo: L('Botão de adicionar ao carrinho', 'Add-to-cart button'),
    controles: {
      alvo: [32, 40, 48],
      rotulo: ['nenhum', 'semantics'],
      texto: ['fixo', 'sistema'],
      cor: ['claro', 'escuro'],
    },
    padrao: { alvo: 32, rotulo: 'nenhum', texto: 'fixo', cor: 'claro' },
    checagens: ['alvo_48', 'rotulo', 'escala', 'contraste'],
  },
  permissao: {
    titulo: L('Foto da receita médica', 'Photo of the prescription'),
    controles: {
      quando: ['abertura', 'toque'],
      antes: ['direto', 'explica'],
      pede: ['tudo', 'camera'],
      negou: ['fecha', 'seletor'],
    },
    padrao: { quando: 'abertura', antes: 'direto', pede: 'tudo', negou: 'fecha' },
    checagens: ['no_contexto', 'explica', 'minimo', 'plano_b'],
  },
  armazenar: {
    titulo: L('O que o app guarda no aparelho', 'What the app keeps on the device'),
    controles: {
      token: ['prefs', 'seguro'],
      lista: ['prefsJson', 'banco'],
      versao: ['sem', 'migracao'],
    },
    padrao: { token: 'prefs', lista: 'prefsJson', versao: 'sem' },
    checagens: ['token_seguro', 'lista_consultavel', 'migra'],
  },
  publicar: {
    titulo: L('Versão nova na loja', 'New version in the store'),
    controles: {
      versao: ['repete', 'sobe'],
      assinatura: ['debug', 'upload'],
      testes: ['nenhum', 'ci'],
      faixa: ['producao', 'escalonada'],
    },
    padrao: { versao: 'repete', assinatura: 'debug', testes: 'nenhum', faixa: 'producao' },
    checagens: ['aceita_loja', 'testado', 'risco_baixo'],
  },
};

// Rótulos dos ajustes e de cada valor, para a tela (o código é o próprio rótulo quando faz sentido)
export const ROTULOS = {
  envolver: [L('Como o texto entra na linha', 'How the text sits in the row'), { nada: L('direto, sem envolver', 'directly, unwrapped'), Expanded: 'Expanded', Flexible: 'Flexible', SizedBox220: 'SizedBox(width: 220)' }],
  corte: [L('Texto que não cabe', 'Text that does not fit'), { nenhum: L('quebra linha (padrão)', 'wraps (default)'), ellipsis: 'maxLines: 1 + TextOverflow.ellipsis' }],
  estrutura: [L('Estrutura da lista', 'List structure'), { Column: 'Column', ScrollColumn: 'SingleChildScrollView + Column', ListView: 'ListView(children: …)', ListViewBuilder: 'ListView.builder' }],
  itens: [L('Itens no cardápio', 'Menu items'), { 8: '8', 60: '60', 5000: '5.000' }],
  ponto: [L('Largura a partir da qual vira grade', 'Width from which it becomes a grid'), { 360: '360', 600: '600', 840: '840' }],
  colunas: [L('Colunas na grade', 'Grid columns'), { 2: '2', 3: '3', 4: '4' }],
  medida: [L('O que é medido', 'What gets measured'), { MediaQuery: 'MediaQuery.sizeOf(context).width', LayoutBuilder: 'LayoutBuilder → constraints.maxWidth' }],
  onde: [L('Declaração de n', 'Declaration of n'), { build: 'var n = 0; // dentro do build()', stateless: 'final int n = 0; // no StatelessWidget', state: 'int n = 0; // na classe State' }],
  atualiza: [L('No toque', 'On tap'), { nao: 'n++', setState: 'setState(() => n++)' }],
  guarda: [L('Linha depois do await', 'Line after the await'), { nenhuma: 'setState(() => _pedido = pedido);', mounted: 'if (!mounted) return; setState(…);' }],
  timer: [L('dispose()', 'dispose()'), { esquece: 'super.dispose();', cancela: '_timer.cancel(); super.dispose();' }],
  abre: [L('Abrir o detalhe com', 'Open the detail with'), { push: 'Navigator.push', pushReplacement: 'Navigator.pushReplacement' }],
  volta: [L('Botão Adicionar do detalhe', "Detail's Add button"), { pop: 'Navigator.pop(context)', popValor: 'Navigator.pop(context, pao)' }],
  espera: [L('Na lista', 'In the list'), { ignora: 'Navigator.push(…);', await: 'final pao = await Navigator.push(…);' }],
  quando: [L('Quando', 'When'), { disabled: 'AutovalidateMode.disabled', always: 'AutovalidateMode.always', onUserInteraction: 'AutovalidateMode.onUserInteraction', abertura: 'initState() da primeira tela', toque: 'onPressed de "Enviar receita"' }],
  regra: [L('validator', 'validator'), { naoVazio: 'v.trim().isEmpty', onzeDigitos: "v.replaceAll(RegExp(r'\\D'), '').length != 11", soNumeros: "!RegExp(r'^[0-9]+$').hasMatch(v)" }],
  teclado: [L('Teclado', 'Keyboard'), { text: 'TextInputType.text', phone: 'TextInputType.phone' }],
  carregando: [L('Enquanto connectionState != done', 'While connectionState != done'), { false: L('(sem if)', '(no if)'), true: 'return CircularProgressIndicator();' }],
  erro: [L('if (snap.hasError)', 'if (snap.hasError)'), { ignora: L('(sem if)', '(no if)'), cru: 'return Text(snap.error.toString());', amigavel: 'return ErroComBotao(mensagem: …, aoTentar: …);' }],
  limite: [L('http.get(url)', 'http.get(url)'), { sem: 'await http.get(url)', dez: 'await http.get(url).timeout(Duration(seconds: 10))' }],
  vazio: [L('if (lista.isEmpty)', 'if (lista.isEmpty)'), { false: L('(sem if)', '(no if)'), true: 'return const EstadoVazio();' }],
  alvo: [L('Área de toque do botão', 'Button tap area'), { 32: '32 × 32', 40: '40 × 40', 48: '48 × 48' }],
  rotulo: [L('Parâmetro tooltip', 'tooltip parameter'), { nenhum: L('(sem tooltip)', '(no tooltip)'), semantics: "tooltip: 'Adicionar pão ao carrinho'" }],
  texto: [L('MaterialApp.builder', 'MaterialApp.builder'), { fixo: 'MediaQuery(… textScaler: TextScaler.noScaling …)', sistema: L('(sem builder)', '(no builder)') }],
  cor: [L('backgroundColor', 'backgroundColor'), { claro: 'Color(0xFFE0674E)', escuro: 'Color(0xFFA8391F)' }],
  antes: [L('Antes do request()', 'Before request()'), { direto: L('(nada)', '(nothing)'), explica: 'await mostrarExplicacaoCamera(context);' }],
  pede: [L('O que é pedido', 'What is requested'), { tudo: '[Permission.camera, Permission.photos, Permission.location].request()', camera: 'Permission.camera.request()' }],
  negou: [L('No else (negou)', 'In the else (denied)'), { fecha: 'Navigator.pop(context);', seletor: 'ImagePicker().pickImage(source: ImageSource.gallery);' }],
  token: [L('Onde o token é gravado', 'Where the token is written'), { prefs: "prefs.setString('token', token)", seguro: "FlutterSecureStorage().write(key: 'token', value: token)" }],
  lista: [L('Lista de compras (800 itens)', 'Shopping list (800 items)'), { prefsJson: "prefs.setString('lista', jsonEncode(itens))", banco: 'class Itens extends Table { … } // drift' }],
  versao: [L('Versão', 'Version'), { sem: 'schemaVersion => 1 // sem migração', migracao: 'schemaVersion => 2 + onUpgrade', repete: 'version: 1.0.0+1', sobe: 'version: 1.0.1+2' }],
  assinatura: [L('signingConfig do release', 'release signingConfig'), { debug: 'signingConfigs.getByName("debug")', upload: 'signingConfigs.getByName("release") // upload.jks' }],
  testes: [L('Passo do CI antes do build', 'CI step before the build'), { nenhum: L('(nenhum)', '(none)'), ci: 'flutter test && flutter test integration_test' }],
  faixa: [L('Faixa e porcentagem', 'Track and percentage'), { producao: 'production · 100%', escalonada: 'internal → closed → production · 5% → 100%' }],
};

const txt = (n, k) => ROTULOS[n]?.[1]?.[String(k)];

// ---------- cenários ----------
const SIM = {
  linha(c) {
    const nome = 'Pão de fermentação natural com castanha-do-pará, 500 g';
    const natural = Math.round(nome.length * 8.4);
    const telas = [320, 360, 412].map(W => {
      const livre = W - 32 - 40 - 12 - 12 - 48;
      let largura = natural, estouro = 0, linhas = 1;
      if (c.envolver === 'nada') { estouro = Math.max(0, natural - livre); largura = natural; }
      else if (c.envolver === 'SizedBox220') { largura = 220; estouro = Math.max(0, 220 - livre); linhas = c.corte === 'ellipsis' ? 1 : Math.ceil(natural / 220); }
      else { largura = livre; linhas = c.corte === 'ellipsis' ? 1 : Math.ceil(natural / livre); }
      if (c.envolver === 'nada') linhas = 1;
      return { rot: `${W} px`, largura: W, itens: [{ t: 'barra', texto: L('Pães do dia', "Today's bread") }, { t: 'linha', texto: nome, linhas, corte: c.corte === 'ellipsis' && c.envolver !== 'nada', estouro }] };
    });
    const max = Math.max(...telas.map(x => x.itens[1].estouro));
    const maxLinhas = Math.max(...telas.map(x => x.itens[1].linhas));
    const t = c.corte === 'ellipsis' ? [`Text(produto.nome,`, `  maxLines: 1,`, `  overflow: TextOverflow.ellipsis)`] : [`Text(produto.nome)`];
    const envolto = c.envolver === 'nada' ? t.map(x => `    ${x}`) : c.envolver === 'SizedBox220'
      ? [`    SizedBox(`, `      width: 220,`, `      child: ${t[0]}`, ...t.slice(1).map(x => `      ${x}`), `    ),`]
      : [`    ${c.envolver}(`, `      child: ${t[0]}`, ...t.slice(1).map(x => `      ${x}`), `    ),`];
    if (c.envolver === 'nada') envolto[envolto.length - 1] += ',';
    return {
      telas,
      codigo: [`Padding(`, `  padding: const EdgeInsets.all(16),`, `  child: Row(children: [`, `    const CircleAvatar(radius: 20),`, `    const SizedBox(width: 12),`, ...envolto, `    const SizedBox(width: 12),`, `    IconButton(onPressed: adicionar, icon: const Icon(Icons.add)),`, `  ]),`, `)`],
      checagens: {
        sem_estouro: max ? chk(false, `A Row estoura ${max} px: ela não quebra linha e dá ao texto o tamanho que ele pede.`, `The Row overflows by ${max} px: it never wraps and gives the text the size it asks for.`)
          : chk(true, 'Nenhuma largura estoura: o texto recebe só o espaço que sobra.', 'No width overflows: the text only gets the space left over.'),
        uma_linha: maxLinhas > 1 ? chk(false, `Em 320 px o nome ocupa ${maxLinhas} linhas e a lista fica desigual.`, `At 320 px the name takes ${maxLinhas} lines and the list gets uneven.`)
          : max ? chk(false, 'Fica numa linha, mas estourando a tela.', 'It stays on one line, but overflowing the screen.')
          : chk(true, 'Uma linha em todas as larguras, com reticências quando não cabe.', 'One line at every width, with an ellipsis when it does not fit.'),
      },
    };
  },

  rolagem(c) {
    const n = Number(c.itens), visiveis = 8, altura = 72;
    const estouro = c.estrutura === 'Column' ? Math.max(0, n * altura - 584) : 0;
    // ListView(children:) já recebe a lista pronta (n widgets criados), mas só faz build e layout do que aparece;
    // SingleChildScrollView + Column faz layout de todos. ListView.builder só cria o que aparece.
    const lazy = c.estrutura === 'ListViewBuilder' || c.estrutura === 'ListView';
    const construidos = lazy ? Math.min(n, visiveis + 4) : n;
    const instanciados = c.estrutura === 'ListViewBuilder' ? construidos : n;
    const corpo = {
      Column: [`body: Column(`, `  children: [for (final p in produtos) ProdutoTile(p)],`, `),`],
      ScrollColumn: [`body: SingleChildScrollView(`, `  child: Column(`, `    children: [for (final p in produtos) ProdutoTile(p)],`, `  ),`, `),`],
      ListView: [`body: ListView(`, `  children: [for (final p in produtos) ProdutoTile(p)],`, `),`],
      ListViewBuilder: [`body: ListView.builder(`, `  itemCount: produtos.length,`, `  itemBuilder: (context, i) => ProdutoTile(produtos[i]),`, `),`],
    }[c.estrutura];
    return {
      telas: [{ rot: L(`${n.toLocaleString('pt-BR')} itens`, `${n.toLocaleString('en')} items`), largura: 360, itens: [{ t: 'barra', texto: L('Cardápio', 'Menu') }, { t: 'lista', total: n, visiveis: Math.min(n, visiveis), estouro, rola: c.estrutura !== 'Column' && n > visiveis }, { t: 'log', texto: L(`${instanciados.toLocaleString('pt-BR')} ProdutoTile criados · ${construidos.toLocaleString('pt-BR')} com build e layout no primeiro quadro`, `${instanciados.toLocaleString('en')} ProdutoTile created · ${construidos.toLocaleString('en')} built and laid out in the first frame`), nivel: instanciados > 30 ? 'alerta' : 'ok' }] }],
      codigo: [`Scaffold(`, `  appBar: AppBar(title: const Text('Cardápio')),`, ...corpo.map(x => `  ${x}`), `)`],
      checagens: {
        sem_estouro: estouro ? chk(false, `A Column não rola: com ${n} itens ela estoura ${estouro.toLocaleString('pt-BR')} px embaixo.`, `A Column does not scroll: with ${n} items it overflows ${estouro.toLocaleString('en')} px at the bottom.`)
          : chk(true, 'Nada estoura: a lista rola.', 'Nothing overflows: the list scrolls.'),
        constroi_pouco: construidos > 30 ? chk(false, `Faz build e layout de ${construidos.toLocaleString('pt-BR')} itens de uma vez, mesmo os que ninguém vê: em aparelho simples, isso trava.`, `Builds and lays out ${construidos.toLocaleString('en')} items at once, even ones nobody sees: on a basic phone, that stutters.`)
          : instanciados > 30 ? chk(false, `O layout é preguiçoso, mas os ${instanciados.toLocaleString('pt-BR')} widgets da lista são criados antes, todos na memória.`, `Layout is lazy, but all ${instanciados.toLocaleString('en')} widgets in the list are created up front, all in memory.`)
          : chk(true, `Constrói só ${construidos} itens: os visíveis e uma margem; o resto nasce quando a pessoa rola.`, `Builds only ${construidos} items: the visible ones and a margin; the rest are built as people scroll.`),
      },
    };
  },

  responsivo(c) {
    const ponto = Number(c.ponto), col = Number(c.colunas);
    // aparelhos: celular sem trilho lateral; dobrável e tablet com NavigationRail de 80 px à esquerda
    const aparelhos = [{ rot: L('celular 390', 'phone 390'), tela: 390, rail: 0 }, { rot: L('dobrável 700', 'foldable 700'), tela: 700, rail: 80 }, { rot: L('tablet 1024', 'tablet 1024'), tela: 1024, rail: 80 }];
    const telas = aparelhos.map(a => {
      const area = a.tela - a.rail;
      const medido = c.medida === 'MediaQuery' ? a.tela : area;
      const n = medido >= ponto ? col : 1;
      const larg = Math.floor((area - 32 - 12 * (n - 1)) / n);
      return { rot: a.rot, largura: Math.min(a.tela, 520), escala: Math.min(1, 520 / a.tela), itens: [{ t: 'grade', colunas: n, larg, rail: a.rail > 0, medido }], _n: n, _larg: larg };
    });
    const menor = Math.min(...telas.map(x => x._larg));
    const medida = c.medida === 'MediaQuery'
      ? [`final largura = MediaQuery.sizeOf(context).width;`, `final colunas = largura >= ${ponto} ? ${col} : 1;`, `return GridView.count(`, `  crossAxisCount: colunas,`, `  children: [for (final p in vitrine) CartaoProduto(p)],`, `);`]
      : [`return LayoutBuilder(builder: (context, constraints) {`, `  final colunas = constraints.maxWidth >= ${ponto} ? ${col} : 1;`, `  return GridView.count(`, `    crossAxisCount: colunas,`, `    children: [for (final p in vitrine) CartaoProduto(p)],`, `  );`, `});`];
    return {
      telas: telas.map(({ _n, _larg, ...x }) => x),
      codigo: [`@override`, `Widget build(BuildContext context) {`, ...medida.map(x => `  ${x}`), `}`],
      checagens: {
        celular_uma: telas[0]._n === 1 ? chk(true, 'No celular, uma coluna.', 'On the phone, one column.') : chk(false, `No celular viram ${telas[0]._n} colunas de ${telas[0]._larg} px: apertado demais.`, `On the phone it becomes ${telas[0]._n} columns of ${telas[0]._larg} px: far too cramped.`),
        aproveita: telas[2]._n >= 2 ? chk(true, `No tablet, ${telas[2]._n} colunas aproveitam a largura.`, `On the tablet, ${telas[2]._n} columns use the width.`) : chk(false, 'No tablet continua uma coluna só, esticada de lado a lado.', 'On the tablet it stays a single column, stretched edge to edge.'),
        legivel: menor >= 240 ? chk(true, `O cartão mais estreito tem ${menor} px: cabe nome, preço e botão.`, `The narrowest card is ${menor} px: name, price and button fit.`) : chk(false, `Algum cartão fica com ${menor} px: nome e preço não cabem. Repare no dobrável, que tem trilho lateral.`, `Some card ends up ${menor} px wide: name and price don't fit. Look at the foldable, which has a side rail.`),
      },
    };
  },

  estado(c) {
    let mostra = 0, compila = true, nota = null;
    if (c.onde === 'stateless') { compila = false; }
    else if (c.onde === 'state' && c.atualiza === 'setState') mostra = 3;
    else if (c.onde === 'state') nota = L('O campo vale 3, mas nada pediu um novo build: a tela ainda mostra 0. Gire o celular e o 3 aparece de repente.', 'The field is 3, but nothing asked for a new build: the screen still shows 0. Rotate the phone and the 3 suddenly appears.');
    else nota = L('A variável nasce de novo a cada build: mesmo que a tela fosse redesenhada, voltaria a 0.', 'The variable is born again on every build: even if the screen were redrawn, it would go back to 0.');
    const inc = c.atualiza === 'setState' ? `setState(() => n++)` : `n++`;
    const codigo = c.onde === 'build'
      ? [`class Carrinho extends StatefulWidget { … }`, ``, `class _CarrinhoState extends State<Carrinho> {`, `  @override`, `  Widget build(BuildContext context) {`, `    var n = 0;`, `    return FilledButton(`, `      onPressed: () => ${inc},`, `      child: Text('Carrinho: $n'),`, `    );`, `  }`, `}`]
      : c.onde === 'stateless'
      ? [`class Carrinho extends StatelessWidget {`, `  Carrinho({super.key});`, `  final int n = 0;`, ``, `  @override`, `  Widget build(BuildContext context) {`, `    return FilledButton(`, `      onPressed: () => ${inc},`, `      child: Text('Carrinho: $n'),`, `    );`, `  }`, `}`]
      : [`class _CarrinhoState extends State<Carrinho> {`, `  int n = 0;`, ``, `  @override`, `  Widget build(BuildContext context) {`, `    return FilledButton(`, `      onPressed: () => ${inc},`, `      child: Text('Carrinho: $n'),`, `    );`, `  }`, `}`];
    const itens = [{ t: 'barra', texto: L('Padaria', 'Bakery') }];
    if (!compila) itens.push({ t: 'log', nivel: 'alerta', texto: L("Erro de compilação: 'n' can't be used as a setter because it's final.", "Compile error: 'n' can't be used as a setter because it's final.") });
    else itens.push({ t: 'texto', texto: L('Três toques no botão…', 'Three taps on the button…') }, { t: 'contador', valor: mostra });
    if (nota) itens.push({ t: 'log', nivel: 'info', texto: nota });
    return {
      telas: [{ rot: L('depois de 3 toques', 'after 3 taps'), largura: 360, itens }], codigo,
      checagens: {
        compila: compila ? chk(true, 'Compila.', 'Compiles.') : chk(false, 'Não compila: um StatelessWidget é imutável, e o campo é final.', 'Does not compile: a StatelessWidget is immutable, and the field is final.'),
        mostra_3: mostra === 3 ? chk(true, 'A tela mostra 3: o número mora no State e setState pede o redesenho.', 'The screen shows 3: the number lives in the State and setState asks for the redraw.') : chk(false, 'A tela não mostra 3 depois de três toques.', 'The screen does not show 3 after three taps.'),
      },
    };
  },

  ciclo(c) {
    const erro = c.guarda !== 'mounted', vaza = c.timer !== 'cancela';
    const itens = [{ t: 'barra', texto: L('Seu pedido', 'Your order') }, { t: 'texto', texto: L('A pessoa abre a tela e volta antes de 3 s, quando a API responde.', 'The person opens the screen and goes back before 3 s, when the API answers.') }];
    if (erro) itens.push({ t: 'log', nivel: 'alerta', texto: L('FlutterError: setState() called after dispose(): _PedidoState#3f2a1 (lifecycle state: defunct, not mounted)', 'FlutterError: setState() called after dispose(): _PedidoState#3f2a1 (lifecycle state: defunct, not mounted)') });
    else itens.push({ t: 'log', nivel: 'ok', texto: L('A resposta chegou, viu que a tela já saiu (mounted == false) e parou ali.', 'The answer arrived, saw the screen had already gone (mounted == false) and stopped there.') });
    if (vaza) itens.push({ t: 'log', nivel: 'alerta', texto: L('10 min depois: o Timer ainda chama a API a cada 5 s, com a tela fechada (120 requisições à toa).', '10 min later: the Timer still calls the API every 5 s, with the screen closed (120 wasted requests).') });
    else itens.push({ t: 'log', nivel: 'ok', texto: L('dispose() cancelou o Timer: nenhuma requisição depois de sair.', 'dispose() cancelled the Timer: no requests after leaving.') });
    return {
      telas: [{ rot: L('linha do tempo', 'timeline'), largura: 360, itens }],
      codigo: [`@override`, `void initState() {`, `  super.initState();`, `  _carregar();`, `  _timer = Timer.periodic(const Duration(seconds: 5), (_) => _carregar());`, `}`, ``, `Future<void> _carregar() async {`, `  final pedido = await api.buscarPedido(widget.id);`, ...(c.guarda === 'mounted' ? [`  if (!mounted) return;`] : []), `  setState(() => _pedido = pedido);`, `}`, ``, `@override`, `void dispose() {`, ...(c.timer === 'cancela' ? [`  _timer.cancel();`] : []), `  super.dispose();`, `}`],
      checagens: {
        sem_erro: erro ? chk(false, 'Depois do await, a tela pode já ter saído: setState num State descartado é erro.', 'After the await, the screen may already be gone: setState on a disposed State is an error.') : chk(true, 'Confere mounted depois de cada await antes de mexer na tela.', 'Checks mounted after each await before touching the screen.'),
        sem_vazamento: vaza ? chk(false, 'O Timer continua vivo depois da tela: gasta bateria, dados e ainda tenta atualizar um State morto.', 'The Timer outlives the screen: it burns battery and data and still tries to update a dead State.') : chk(true, 'Tudo o que a tela abriu, ela fecha no dispose().', 'Everything the screen opened, it closes in dispose().'),
      },
    };
  },

  rotas(c) {
    const substitui = c.abre === 'pushReplacement';
    const recebe = !substitui && c.volta === 'popValor' && c.espera === 'await';
    const itens = [{ t: 'barra', texto: substitui ? L('(app fechou)', '(app closed)') : L('Pães · filtro: integrais', 'Bread · filter: wholegrain') }];
    if (substitui) itens.push({ t: 'log', nivel: 'alerta', texto: L('pushReplacement tirou a lista da pilha: ao voltar do detalhe, não há tela embaixo e o app fecha. O filtro se perdeu.', 'pushReplacement removed the list from the stack: going back from the detail, there is no screen below and the app closes. The filter is lost.') });
    else {
      itens.push({ t: 'texto', texto: L('Lista com o filtro "integrais" do jeito que estava.', 'The list with the "wholegrain" filter just as it was.') });
      if (recebe) itens.push({ t: 'aviso', nivel: 'ok', texto: L('SnackBar: Pão integral adicionado ao carrinho', 'SnackBar: Wholegrain loaf added to the cart') });
      else itens.push({ t: 'log', nivel: 'info', texto: c.volta !== 'popValor' ? L('O detalhe fechou sem devolver o pão escolhido: a lista não sabe o que foi adicionado.', 'The detail closed without returning the chosen loaf: the list does not know what was added.') : L('O detalhe devolveu o pão, mas a lista não esperou o resultado do push.', 'The detail returned the loaf, but the list did not wait for the result of push.') });
    }
    const abrir = c.espera === 'await'
      ? [`final pao = await Navigator.${c.abre}<Pao>(`, `  context,`, `  MaterialPageRoute(builder: (_) => DetalhePao(pao: p)),`, `);`, `if (!context.mounted || pao == null) return;`, `ScaffoldMessenger.of(context).showSnackBar(`, `  SnackBar(content: Text('\${pao.nome} adicionado ao carrinho')),`, `);`]
      : [`Navigator.${c.abre}(`, `  context,`, `  MaterialPageRoute(builder: (_) => DetalhePao(pao: p)),`, `);`];
    return {
      telas: [{ rot: L('depois de voltar do detalhe', 'after coming back from the detail'), largura: 360, itens }],
      codigo: [`// na lista`, `onTap: () async {`, ...abrir.map(x => `  ${x}`), `},`, ``, `// no detalhe`, `FilledButton(`, `  onPressed: () => ${c.volta === 'popValor' ? 'Navigator.pop(context, pao)' : 'Navigator.pop(context)'},`, `  child: const Text('Adicionar'),`, `)`],
      checagens: {
        mantem_filtro: substitui ? chk(false, 'A lista foi substituída, então o filtro (que vivia no State dela) sumiu.', 'The list was replaced, so the filter (which lived in its State) is gone.') : chk(true, 'push empilha o detalhe por cima: a lista fica viva embaixo, com o filtro.', 'push stacks the detail on top: the list stays alive underneath, with its filter.'),
        recebe_resultado: recebe ? chk(true, 'O detalhe devolve o pão no pop e a lista recebe com await.', 'The detail returns the loaf in pop and the list receives it with await.') : chk(false, 'A lista não recebe o resultado: precisa de pop com valor e de await no push.', 'The list does not receive the result: it needs pop with a value and await on push.'),
      },
    };
  },

  formulario(c) {
    const digitos = s => s.replace(/\D/g, '');
    const valida = s => {
      if (c.regra === 'naoVazio') return s.trim() ? null : 'vazio';
      if (c.regra === 'soNumeros') return /^[0-9]+$/.test(s) ? null : 'formato';
      return digitos(s).length === 11 ? null : 'digitos';
    };
    const msg = e => ({ vazio: L('Informe seu telefone', 'Enter your phone number'), formato: L('Use só números', 'Use numbers only'), digitos: L('Digite DDD + 9 dígitos, por exemplo (61) 98888-7777', 'Type area code + 9 digits, e.g. (61) 98888-7777') })[e];
    const casos = [{ rot: L('ao abrir', 'on opening'), valor: '', tocou: false }, { rot: L('digitou "(61) 98888-7777"', 'typed "(61) 98888-7777"'), valor: '(61) 98888-7777', tocou: true }, { rot: L('digitou "6198"', 'typed "6198"'), valor: '6198', tocou: true }];
    const mostraErro = caso => (c.quando === 'always' || (c.quando === 'onUserInteraction' && caso.tocou)) ? valida(caso.valor) : null;
    const res = casos.map(caso => ({ caso, erro: mostraErro(caso), invalido: valida(caso.valor) }));
    const telas = res.map(({ caso, erro }) => ({ rot: caso.rot, largura: 300, itens: [{ t: 'campo', rotulo: L('Celular', 'Mobile'), valor: caso.valor, erro: erro ? msg(erro) : null, teclado: c.teclado }] }));
    const regra = { naoVazio: [`if (v == null || v.trim().isEmpty) return 'Informe seu telefone';`], soNumeros: [`if (v == null || !RegExp(r'^[0-9]+$').hasMatch(v)) {`, `  return 'Use só números';`, `}`], onzeDigitos: [`final d = (v ?? '').replaceAll(RegExp(r'\\D'), '');`, `if (d.length != 11) return 'Digite DDD + 9 dígitos';`] }[c.regra];
    return {
      telas,
      codigo: [`Form(`, `  key: _form,`, `  autovalidateMode: AutovalidateMode.${c.quando},`, `  child: TextFormField(`, `    decoration: const InputDecoration(labelText: 'Celular'),`, `    keyboardType: TextInputType.${c.teclado},`, `    validator: (v) {`, ...regra.map(x => `      ${x}`), `      return null;`, `    },`, `  ),`, `)`],
      checagens: {
        sem_erro_inicio: res[0].erro ? chk(false, 'O campo já abre gritando erro, antes de a pessoa digitar qualquer coisa.', 'The field opens already shouting an error, before the person types anything.') : chk(true, 'Ao abrir, nenhum erro.', 'On opening, no error.'),
        aceita_valido: res[1].invalido ? chk(false, 'Um celular válido, com máscara, é recusado.', 'A valid mobile number, with a mask, is rejected.') : chk(true, 'Aceita o número com parênteses e hífen.', 'Accepts the number with brackets and hyphen.'),
        recusa_invalido: !res[2].invalido ? chk(false, '"6198" passa como se fosse um celular.', '"6198" passes as if it were a mobile number.') : c.quando === 'disabled' ? chk(false, 'A regra existe, mas com disabled o erro só aparece se você chamar validate() no envio, e aqui ninguém chama.', 'The rule exists, but with disabled the error only shows if you call validate() on submit, and nobody does here.') : chk(true, 'Recusa "6198" e diz o que fazer.', 'Rejects "6198" and says what to do.'),
        teclado_certo: c.teclado === 'phone' ? chk(true, 'Abre o teclado numérico de telefone.', 'Opens the numeric phone keypad.') : chk(false, 'Abre o teclado de letras para digitar um telefone.', 'Opens the letter keyboard to type a phone number.'),
      },
    };
  },

  rede(c) {
    const cond = [
      { rot: L('resposta ok', 'answer ok'), k: 'ok' }, { rot: L('rede lenta (60 s)', 'slow network (60 s)'), k: 'lenta' },
      { rot: L('servidor fora (503)', 'server down (503)'), k: 'falha' }, { rot: L('nenhum horário hoje', 'no times today'), k: 'vazia' },
    ];
    const telas = cond.map(x => {
      const it = [{ t: 'barra', texto: L('Ônibus 110', 'Bus 110') }];
      const mostrarErro = () => c.erro === 'amigavel' ? it.push({ t: 'aviso', nivel: 'erro', texto: L('Não deu para carregar os horários. Confira a internet.', "Couldn't load the times. Check your connection."), botao: L('Tentar de novo', 'Try again') })
        : c.erro === 'cru' ? it.push({ t: 'log', nivel: 'alerta', texto: x.k === 'lenta' ? 'TimeoutException after 0:00:10.000000: Future not completed' : 'ApiException: HTTP 503 (o repositório lançou ao ver o status)' })
        : it.push(c.vazio ? { t: 'aviso', nivel: 'info', texto: L('"Nenhum ônibus hoje." (falso: o servidor caiu, mas snap.data ?? [] virou lista vazia)', '"No buses today." (false: the server is down, but snap.data ?? [] became an empty list)') } : { t: 'texto', texto: L('(lista vazia: o erro virou "nenhum horário")', '(empty list: the error turned into "no times")') });
      if (x.k === 'ok') it.push({ t: 'lista', total: 6, visiveis: 4, estouro: 0, rotulos: ['07:10', '07:40', '08:15', '08:50'] });
      else if (x.k === 'vazia') it.push(c.vazio ? { t: 'aviso', nivel: 'info', texto: L('Nenhum ônibus hoje. É feriado: o 110 volta amanhã às 6h.', 'No buses today. It is a holiday: the 110 is back tomorrow at 6am.') } : { t: 'texto', texto: L('(lista vazia: parece que travou)', '(empty list: looks frozen)') });
      else if (x.k === 'lenta') {
        if (c.limite === 'dez') mostrarErro();
        else it.push(c.carregando ? { t: 'carregando', texto: L('girando há 60 s…', 'spinning for 60 s…') } : { t: 'texto', texto: L('(tela em branco)', '(blank screen)') });
      } else mostrarErro();
      if (c.carregando && x.k !== 'lenta') it.unshift({ t: 'log', nivel: 'ok', texto: L('antes: indicador de carregamento', 'before: loading indicator') });
      return { rot: x.rot, largura: 220, itens: it };
    });
    const corpo = [`FutureBuilder<List<Horario>>(`, `  future: _horarios, // criado no initState, não no build`, `  builder: (context, snap) {`];
    if (c.carregando) corpo.push(`    if (snap.connectionState != ConnectionState.done) {`, `      return const Center(child: CircularProgressIndicator());`, `    }`);
    if (c.erro === 'cru') corpo.push(`    if (snap.hasError) return Text(snap.error.toString());`);
    if (c.erro === 'amigavel') corpo.push(`    if (snap.hasError) {`, `      return ErroComBotao(`, `        mensagem: 'Não deu para carregar os horários.',`, `        aoTentar: () => setState(() => _horarios = api.horarios()),`, `      );`, `    }`);
    corpo.push(`    final lista = snap.data ?? [];`);
    if (c.vazio) corpo.push(`    if (lista.isEmpty) return const EstadoVazio();`);
    corpo.push(`    return ListaHorarios(lista);`, `  },`, `)`);
    const req = c.limite === 'dez' ? [`// api.horarios():`, `final r = await http.get(url).timeout(const Duration(seconds: 10));`] : [`// api.horarios():`, `final r = await http.get(url);`];
    return {
      telas, codigo: [...req, ``, ...corpo],
      checagens: {
        trata_carregando: c.carregando ? chk(true, 'Enquanto espera, mostra que está carregando.', 'While waiting, it shows it is loading.') : chk(false, 'Enquanto espera, a tela fica em branco: parece quebrada.', 'While waiting, the screen is blank: it looks broken.'),
        trata_erro: c.erro === 'amigavel' ? chk(true, 'No erro, diz o que houve em linguagem de gente e deixa tentar de novo.', 'On error, it says what happened in plain words and lets you try again.') : c.erro === 'cru' ? chk(false, 'Mostra a exceção crua: assusta e não diz o que fazer.', 'It shows the raw exception: scary and says nothing about what to do.') : chk(false, 'O erro não é tratado: tela em branco.', 'The error is not handled: blank screen.'),
        trata_lenta: c.limite === 'dez' && c.erro !== 'ignora' ? chk(true, 'Depois de 10 s desiste e explica.', 'After 10 s it gives up and explains.') : chk(false, 'Na rede lenta, a pessoa fica esperando para sempre.', 'On a slow network, the person waits forever.'),
        trata_vazio: c.vazio ? chk(true, 'Lista vazia vira uma mensagem que explica o porquê.', 'An empty list becomes a message that explains why.') : chk(false, 'Sem horários, a tela fica vazia e parece travada.', 'With no times, the screen is empty and looks frozen.'),
      },
    };
  },

  acessivel(c) {
    const alvo = Number(c.alvo);
    const cores = { claro: { hex: '#E0674E', contraste: 3.4 }, escuro: { hex: '#A8391F', contraste: 6.4 } };
    const cor = cores[c.cor];
    const telas = [1, 2].map(esc => ({ rot: L(`letra ${esc * 100}%`, `text ${esc * 100}%`), largura: 300, itens: [{ t: 'barra', texto: L('Pão integral', 'Wholegrain loaf') }, { t: 'texto', texto: L('Pão integral de fermentação natural', 'Sourdough wholegrain loaf'), escala: c.texto === 'sistema' ? esc : 1 }, { t: 'botao', texto: L('+ Adicionar', '+ Add'), alvo, cor: cor.hex, rotulo: c.rotulo === 'semantics' }] }));
    telas.push({ rot: L('leitor de tela', 'screen reader'), largura: 300, itens: [{ t: 'log', nivel: c.rotulo === 'semantics' ? 'ok' : 'alerta', texto: c.rotulo === 'semantics' ? L('TalkBack: "Adicionar pão ao carrinho, botão"', 'TalkBack: "Add bread to cart, button"') : L('TalkBack: "Botão"', 'TalkBack: "Button"') }] });
    return {
      telas,
      codigo: [`Tooltip(`, ...(c.rotulo === 'semantics' ? [`  message: 'Adicionar pão ao carrinho',`] : [`  message: '', // sem rótulo`]), `  child: FilledButton.icon(`, `    icon: const Icon(Icons.add),`, `    label: const Text('Adicionar'),`, `    style: FilledButton.styleFrom(`, `      minimumSize: const Size(${alvo}, ${alvo}),`, `      backgroundColor: const Color(0xFF${cor.hex.slice(1)}),`, `      foregroundColor: Colors.white,`, `    ),`, `    onPressed: adicionar,`, `  ),`, `)`, ...(c.texto === 'fixo' ? [``, `// no MaterialApp.builder:`, `MediaQuery(`, `  data: MediaQuery.of(context).copyWith(textScaler: TextScaler.noScaling),`, `  child: child!,`, `)`] : [])],
      checagens: {
        alvo_48: alvo >= 48 ? chk(true, 'Área de toque de 48 × 48, o mínimo do Material e do Android.', '48 × 48 tap area, the Material and Android minimum.') : chk(false, `Área de toque de ${alvo} × ${alvo}: dedo grande ou mão trêmula erra.`, `${alvo} × ${alvo} tap area: big fingers or shaky hands miss.`),
        rotulo: c.rotulo === 'semantics' ? chk(true, 'O leitor de tela diz o que o botão faz.', 'The screen reader says what the button does.') : chk(false, 'O leitor de tela só diz "botão": a pessoa não sabe o que ele faz.', 'The screen reader only says "button": the person cannot tell what it does.'),
        escala: c.texto === 'sistema' ? chk(true, 'Quem aumenta a letra no aparelho vê a letra maior no app.', 'People who enlarge text on the device see larger text in the app.') : chk(false, 'O app ignora a letra grande do aparelho: a Dona Lurdes não consegue ler.', "The app ignores the device's large text: Dona Lurdes can't read it."),
        contraste: cor.contraste >= 4.5 ? chk(true, `Contraste ${String(cor.contraste).replace('.', ',')}:1 entre o texto branco e o coral escuro: passa de 4,5:1.`, `Contrast ${cor.contraste}:1 between the white text and the dark coral: above 4.5:1.`) : chk(false, `Contraste ${String(cor.contraste).replace('.', ',')}:1 entre o texto branco "Adicionar" e o coral: abaixo de 4,5:1, o mínimo para texto normal (ícones e bordas pedem 3:1).`, `Contrast ${cor.contraste}:1 between the white "Add" text and the coral: below 4.5:1, the minimum for normal text (icons and borders need 3:1).`),
      },
    };
  },

  permissao(c) {
    const itens = [{ t: 'barra', texto: L('Farmácia', 'Pharmacy') }];
    itens.push({ t: 'log', nivel: c.quando === 'toque' ? 'ok' : 'alerta', texto: c.quando === 'toque' ? L('O pedido aparece quando a pessoa toca em "Enviar receita".', 'The prompt appears when the person taps "Send prescription".') : L('O pedido aparece na abertura, antes de a pessoa saber para que serve.', 'The prompt appears at launch, before the person knows what it is for.') });
    if (c.antes === 'explica') itens.push({ t: 'aviso', nivel: 'info', texto: L('Para ler a receita, o app precisa da câmera. A foto vai só para a farmácia.', 'To read the prescription, the app needs the camera. The photo only goes to the pharmacy.') });
    itens.push({ t: 'aviso', nivel: 'info', texto: c.pede === 'tudo' ? L('Sistema: permitir câmera? fotos? localização?', 'System: allow camera? photos? location?') : L('Sistema: permitir que Farmácia Kora use a câmera?', 'System: allow Kora Pharmacy to use the camera?') });
    itens.push({ t: 'log', nivel: c.negou === 'seletor' ? 'ok' : 'alerta', texto: c.negou === 'seletor' ? L('Negou: o app oferece escolher uma foto pelo seletor do sistema, que não precisa de permissão.', 'Denied: the app offers to pick a photo with the system picker, which needs no permission.') : L('Negou: a tela fecha e a pessoa não consegue enviar a receita.', 'Denied: the screen closes and the person cannot send the prescription.') });
    return {
      telas: [{ rot: L('fluxo', 'flow'), largura: 320, itens }],
      codigo: [`// ${c.quando === 'toque' ? 'no onPressed de "Enviar receita"' : 'no initState da primeira tela'}`, ...(c.antes === 'explica' ? [`final segue = await mostrarExplicacaoCamera(context);`, `if (!segue) return;`] : []), ...(c.pede === 'tudo' ? [`final r = await [Permission.camera, Permission.photos, Permission.location].request();`, `final status = r[Permission.camera]!;`] : [`final status = await Permission.camera.request();`]), `if (status.isGranted) {`, `  await abrirCamera();`, `} else {`, ...(c.negou === 'seletor' ? [`  // ImagePicker com ImageSource.gallery usa o seletor do sistema`, `  await escolherFotoDaGaleria();`] : [`  if (context.mounted) Navigator.pop(context);`]), `}`],
      checagens: {
        no_contexto: c.quando === 'toque' ? chk(true, 'Pede no momento em que a pessoa entende o motivo.', 'Asks at the moment the person understands why.') : chk(false, 'Pedir na abertura aumenta a recusa: a pessoa ainda não sabe para quê.', 'Asking at launch increases refusals: the person does not know what for yet.'),
        explica: c.antes === 'explica' ? chk(true, 'Explica o uso antes da caixa do sistema, que só pode aparecer poucas vezes.', 'Explains the use before the system dialog, which can only appear a few times.') : chk(false, 'Vai direto para a caixa do sistema; se a pessoa negar duas vezes, o Android não pergunta mais.', 'Goes straight to the system dialog; if the person denies twice, Android stops asking.'),
        minimo: c.pede === 'camera' ? chk(true, 'Pede só a câmera, o que a função usa.', 'Asks only for the camera, which the feature uses.') : chk(false, 'Pede fotos e localização sem precisar: a loja questiona, e a pessoa desconfia.', 'Asks for photos and location without needing them: the store questions it, and the person grows suspicious.'),
        plano_b: c.negou === 'seletor' ? chk(true, 'Negar não trava a tarefa: há outro caminho.', 'Denying does not block the task: there is another way.') : chk(false, 'Negar trava a tarefa inteira.', 'Denying blocks the whole task.'),
      },
    };
  },

  armazenar(c) {
    const itens = [{ t: 'barra', texto: L('Lista de compras', 'Shopping list') }];
    itens.push({ t: 'log', nivel: c.token === 'seguro' ? 'ok' : 'alerta', texto: c.token === 'seguro' ? L('Token no Keychain (iOS) e no Keystore (Android), cifrado.', 'Token in the Keychain (iOS) and Keystore (Android), encrypted.') : L('Token em texto puro num arquivo de preferências: backup ou aparelho com root leem.', 'Token in plain text in a preferences file: backups or rooted devices can read it.') });
    itens.push({ t: 'log', nivel: c.lista === 'banco' ? 'ok' : 'alerta', texto: c.lista === 'banco' ? L('Buscar "farinha" em 800 itens: consulta com índice, 3 ms.', 'Search "flour" in 800 items: indexed query, 3 ms.') : L('Buscar "farinha": lê e decodifica o JSON inteiro de 800 itens a cada busca.', 'Search "flour": reads and decodes the whole 800-item JSON on every search.') });
    itens.push({ t: 'log', nivel: c.versao === 'migracao' ? 'ok' : 'alerta', texto: c.versao === 'migracao' ? L('Versão 2 acrescenta a coluna "comprado": a migração roda uma vez e os dados ficam.', 'Version 2 adds the "bought" column: the migration runs once and the data stays.') : L('Versão 2 acrescenta a coluna "comprado": o app novo lê o formato antigo e quebra na abertura.', 'Version 2 adds the "bought" column: the new app reads the old format and crashes on launch.') });
    return {
      telas: [{ rot: L('depois da atualização', 'after the update'), largura: 320, itens }],
      codigo: [...(c.token === 'seguro' ? [`const cofre = FlutterSecureStorage();`, `await cofre.write(key: 'token', value: token);`] : [`final prefs = await SharedPreferences.getInstance();`, `await prefs.setString('token', token);`]), ``,
        ...(c.lista === 'banco' ? [`class Itens extends Table {`, `  IntColumn get id => integer().autoIncrement()();`, `  TextColumn get nome => text()();`, ...(c.versao === 'migracao' ? [`  BoolColumn get comprado => boolean().withDefault(const Constant(false))();`] : []), `}`] : [`await prefs.setString('lista', jsonEncode(itens));`]),
        ...(c.versao === 'migracao' ? [``, `@override`, `int get schemaVersion => 2;`, `@override`, `MigrationStrategy get migration => MigrationStrategy(`, `  onUpgrade: (m, de, para) async {`, `    if (de < 2) await m.addColumn(itens, itens.comprado);`, `  },`, `);`] : [])],
      checagens: {
        token_seguro: c.token === 'seguro' ? chk(true, 'Segredo vai para o armazenamento seguro do sistema.', 'Secrets go to the system secure storage.') : chk(false, 'Token de login em preferências comuns fica legível.', 'A login token in plain preferences is readable.'),
        lista_consultavel: c.lista === 'banco' ? chk(true, 'Dados estruturados e grandes ficam num banco, com consulta.', 'Large structured data lives in a database, with queries.') : chk(false, 'Preferências são para poucos valores pequenos, não para centenas de itens.', 'Preferences are for a few small values, not hundreds of items.'),
        migra: c.versao === 'migracao' ? chk(true, 'O formato tem versão, e cada mudança tem migração.', 'The format has a version, and every change has a migration.') : chk(false, 'Sem versão do esquema, a atualização quebra quem já tinha dados.', 'Without a schema version, the update breaks everyone who already had data.'),
      },
    };
  },

  publicar(c) {
    const itens = [{ t: 'barra', texto: 'Play Console' }];
    const recusa = c.versao === 'repete' ? L('Recusado: o versionCode 1 já foi usado.', 'Rejected: versionCode 1 has already been used.') : c.assinatura === 'debug' ? L('Recusado: o pacote foi assinado em modo debug.', 'Rejected: the bundle was signed in debug mode.') : null;
    itens.push({ t: 'log', nivel: recusa ? 'alerta' : 'ok', texto: recusa || L('Pacote aceito: versão 1.0.1 (2), assinado com a chave de upload.', 'Bundle accepted: version 1.0.1 (2), signed with the upload key.') });
    itens.push({ t: 'log', nivel: c.testes === 'ci' ? 'ok' : 'alerta', texto: c.testes === 'ci' ? L('CI: 142 testes de widget e 3 de integração passaram antes do envio.', 'CI: 142 widget tests and 3 integration tests passed before upload.') : L('Nenhum teste rodou: o botão "Finalizar pedido" quebrado só aparece com cliente.', 'No tests ran: the broken "Place order" button only shows up with customers.') });
    itens.push({ t: 'log', nivel: c.faixa === 'escalonada' ? 'ok' : 'alerta', texto: c.faixa === 'escalonada' ? L('Primeiro 5% das pessoas; o painel de falhas fica limpo por 2 dias, e então 100%.', 'First 5% of people; the crash dashboard stays clean for 2 days, then 100%.') : L('100% recebem de uma vez: se houver falha, todos têm o problema até a próxima versão.', '100% get it at once: if there is a crash, everyone has it until the next version.') });
    return {
      telas: [{ rot: L('envio', 'upload'), largura: 320, itens }],
      codigo: [`# pubspec.yaml`, `version: ${c.versao === 'sobe' ? '1.0.1+2' : '1.0.0+1'}`, ``, `# android/app/build.gradle.kts`, `buildTypes {`, `  release {`, `    signingConfig = signingConfigs.getByName("${c.assinatura === 'upload' ? 'release' : 'debug'}")`, `  }`, `}`, ``, `# terminal`, ...(c.testes === 'ci' ? [`flutter test`, `flutter test integration_test`] : []), `flutter build appbundle --release`],
      checagens: {
        aceita_loja: recusa ? chk(false, 'A loja recusa o pacote.', 'The store rejects the bundle.') : chk(true, 'A loja aceita: número de build novo e assinatura de release.', 'The store accepts it: new build number and release signing.'),
        testado: c.testes === 'ci' ? chk(true, 'Os testes rodam antes de cada envio.', 'Tests run before every upload.') : chk(false, 'Nada é testado antes de chegar às pessoas.', 'Nothing is tested before it reaches people.'),
        risco_baixo: c.faixa === 'escalonada' ? chk(true, 'Lançamento em etapas: um defeito atinge poucos e dá para parar.', 'Staged rollout: a defect reaches few people and can be halted.') : chk(false, 'Tudo de uma vez: um defeito atinge todo mundo.', 'All at once: a defect hits everyone.'),
      },
    };
  },
};

export function simular(cenario, cfg) {
  const o = OFICINAS[cenario];
  if (!o) throw new Error(`oficina desconhecida: ${cenario}`);
  const c = { ...o.padrao, ...cfg };
  for (const [k, vals] of Object.entries(o.controles)) if (!vals.map(String).includes(String(c[k]))) throw new Error(`${cenario}: valor inválido ${k}=${c[k]}`);
  return SIM[cenario](c);
}

export function cumpre(meta, r) {
  return meta.every(n => r.checagens[n] && r.checagens[n].ok);
}

export { txt as rotuloValor };

// nomes neutros das checagens (para a previsão da oficina: não dizem se passa)
export const NOMES = {
  aceita_loja: { pt: 'A loja aceita a versão', en: 'The store accepts the build' },
  aceita_valido: { pt: 'Aceita o dado válido', en: 'Accepts valid input' },
  alvo_48: { pt: 'Alvo de toque com 48 dp', en: '48 dp touch target' },
  aproveita: { pt: 'Aproveita a tela larga', en: 'Uses the wide screen' },
  celular_uma: { pt: 'Celular com uma coluna', en: 'Phone gets one column' },
  compila: { pt: 'O código compila', en: 'The code compiles' },
  constroi_pouco: { pt: 'Constrói só o que aparece', en: 'Builds only what shows' },
  contraste: { pt: 'Contraste suficiente', en: 'Enough contrast' },
  escala: { pt: 'Aguenta letra a 200%', en: 'Survives 200% text' },
  explica: { pt: 'Explica antes de pedir', en: 'Explains before asking' },
  legivel: { pt: 'Cartões legíveis', en: 'Readable cards' },
  lista_consultavel: { pt: 'Lista consultável sem rede', en: 'List readable offline' },
  mantem_filtro: { pt: 'O filtro continua ao voltar', en: 'Filter kept on return' },
  migra: { pt: 'Migra os dados antigos', en: 'Migrates old data' },
  minimo: { pt: 'Pede só o mínimo', en: 'Asks only the minimum' },
  mostra_3: { pt: 'O contador mostra 3', en: 'The counter shows 3' },
  no_contexto: { pt: 'Pede na hora do uso', en: 'Asks at the moment of use' },
  plano_b: { pt: 'Tem plano B se recusar', en: 'Has a plan B on refusal' },
  recebe_resultado: { pt: 'Recebe o resultado da tela', en: 'Gets the screen result' },
  recusa_invalido: { pt: 'Recusa o dado inválido', en: 'Rejects invalid input' },
  risco_baixo: { pt: 'Lançamento com risco baixo', en: 'Low-risk rollout' },
  rotulo: { pt: 'Leitor de tela diz o que é', en: 'Screen reader says what it is' },
  sem_erro: { pt: 'Sem erro no console', en: 'No error in the console' },
  sem_erro_inicio: { pt: 'Sem erro ao abrir', en: 'No error on open' },
  sem_estouro: { pt: 'Nada estoura', en: 'Nothing overflows' },
  sem_vazamento: { pt: 'Nada fica rodando depois', en: 'Nothing keeps running after' },
  teclado_certo: { pt: 'Teclado certo para o campo', en: 'Right keyboard for the field' },
  testado: { pt: 'Passou pelos testes', en: 'Went through testing' },
  token_seguro: { pt: 'Token guardado com segurança', en: 'Token stored safely' },
  trata_carregando: { pt: 'Mostra que está carregando', en: 'Shows loading' },
  trata_erro: { pt: 'Trata o erro', en: 'Handles the error' },
  trata_lenta: { pt: 'Aguenta rede lenta', en: 'Copes with slow network' },
  trata_vazio: { pt: 'Trata a lista vazia', en: 'Handles the empty list' },
  uma_linha: { pt: 'Nome em uma linha', en: 'Name on one line' },
};
