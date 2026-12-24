"""Koala.app: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato4.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json."""

def L(pt, en):
    return {"pt": pt, "en": en}

# ---------- contextos ----------
def recibos(*itens):
    return {"tipo": "recibos", "itens": [{"rot": r, "val": v} for r, v in itens]}
def tabela(colunas, linhas, legenda=None):
    return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None):
    return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}
def ficha(titulo, *linhas):
    return {"tipo": "ficha", "titulo": titulo, "linhas": [list(x) for x in linhas]}
def fluxo(colunas, legenda=None):
    """colunas = [[nó, nó], [nó], ...]; nó = L(...) ou (L(...), True) para destacar"""
    cols = [[{"t": n[0], "destaque": True} if isinstance(n, tuple) else {"t": n} for n in c] for c in colunas]
    return {"tipo": "fluxo", "colunas": cols, **({"legenda": legenda} if legenda else {})}

def codigo(texto, titulo=None, arquivo=None):
    """Bloco de código Dart (ou YAML, Gradle, terminal). texto = string com quebras de linha; o mesmo em PT e EN,
    só os comentários e textos de interface podem mudar: passe L(pt, en) nesse caso."""
    t = texto if isinstance(texto, dict) else L(texto, texto)
    for v in t.values():
        assert "\t" not in v, "use espaços no código"
    return {"tipo": "codigo", "texto": t, **({"titulo": titulo} if titulo else {}), **({"arquivo": arquivo} if arquivo else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa)]"""
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

OFICINAS = {
    "linha": {"envolver": ["nada", "Expanded", "Flexible", "SizedBox220"], "corte": ["nenhum", "ellipsis"]},
    "rolagem": {"estrutura": ["Column", "ScrollColumn", "ListView", "ListViewBuilder"], "itens": [8, 60, 5000]},
    "responsivo": {"ponto": [360, 600, 840], "colunas": [2, 3, 4], "medida": ["MediaQuery", "LayoutBuilder"]},
    "estado": {"onde": ["build", "stateless", "state"], "atualiza": ["nao", "setState"]},
    "ciclo": {"guarda": ["nenhuma", "mounted"], "timer": ["esquece", "cancela"]},
    "rotas": {"abre": ["push", "pushReplacement"], "volta": ["pop", "popValor"], "espera": ["ignora", "await"]},
    "formulario": {"quando": ["disabled", "always", "onUserInteraction"], "regra": ["naoVazio", "onzeDigitos", "soNumeros"], "teclado": ["text", "phone"]},
    "rede": {"carregando": [False, True], "erro": ["ignora", "cru", "amigavel"], "limite": ["sem", "dez"], "vazio": [False, True]},
    "acessivel": {"alvo": [32, 40, 48], "rotulo": ["nenhum", "semantics"], "texto": ["fixo", "sistema"], "cor": ["claro", "escuro"]},
    "permissao": {"quando": ["abertura", "toque"], "antes": ["direto", "explica"], "pede": ["tudo", "camera"], "negou": ["fecha", "seletor"]},
    "armazenar": {"token": ["prefs", "seguro"], "lista": ["prefsJson", "banco"], "versao": ["sem", "migracao"]},
    "publicar": {"versao": ["repete", "sobe"], "assinatura": ["debug", "upload"], "testes": ["nenhum", "ci"], "faixa": ["producao", "escalonada"]},
}
CHECAGENS = {
    "linha": ["sem_estouro", "uma_linha"], "rolagem": ["sem_estouro", "constroi_pouco"], "responsivo": ["celular_uma", "aproveita", "legivel"],
    "estado": ["compila", "mostra_3"], "ciclo": ["sem_erro", "sem_vazamento"], "rotas": ["mantem_filtro", "recebe_resultado"],
    "formulario": ["sem_erro_inicio", "aceita_valido", "recusa_invalido", "teclado_certo"],
    "rede": ["trata_carregando", "trata_erro", "trata_lenta", "trata_vazio"], "acessivel": ["alvo_48", "rotulo", "escala", "contraste"],
    "permissao": ["no_contexto", "explica", "minimo", "plano_b"], "armazenar": ["token_seguro", "lista_consultavel", "migra"],
    "publicar": ["aceita_loja", "testado", "risco_baixo"],
}

def lab(enunciado, oficina, controles, inicial, meta, solucao, explica, pistas, apoio=None):
    """Oficina: um pedaço de app Flutter simulado (js/jogo/oficina.js). A pessoa mexe nos controles, vê o código Dart
    gerado e a prévia do celular. meta = lista de checagens que precisam passar; o CI confere que o inicial falha e a
    solução cumpre (testes/oficina.mjs). Valores fora dos controles ficam fixos no valor de inicial."""
    op = OFICINAS[oficina]
    assert set(controles) <= set(op) and set(inicial) <= set(op) and set(solucao) <= set(op), enunciado
    assert all(inicial[k] in op[k] for k in inicial) and all(solucao[k] in op[k] for k in solucao), enunciado
    assert meta and set(meta) <= set(CHECAGENS[oficina]), meta
    assert set(solucao) <= set(controles), "a solução só pode mexer nos controles visíveis"
    return _base("lab", enunciado, explica, pistas, None, apoio=apoio, oficina=oficina, controles=controles, inicial=inicial, meta=meta, solucao=solucao)

def linha(enunciado, cod, certa, explica, pistas, porques=None, contexto=None, apoio=None):
    """Ler código: a pessoa aponta a linha que responde à pergunta (o defeito, a que dispara o redesenho...).
    cod = texto do código (string); certa = número da linha, contando de 1; porques = {n: L(...)} para linhas tentadoras."""
    n = len(cod.split("\n"))
    assert 1 <= certa <= n, enunciado
    return _base("linha", enunciado, explica, pistas, contexto, apoio=apoio, codigo=cod, certa=certa,
                 porques={str(k): v for k, v in (porques or {}).items()})

def teste(rotulo, expr, espera):
    """Um teste de um exercício de Dart: expr é uma expressão Dart (pode usar await); espera é o texto que
    '${expr}' precisa dar (listas e mapas comparam pelo toString, como [1, 2] ou {a: 1})."""
    return {"rotulo": rotulo, "expr": expr, "espera": str(espera)}

def regra_codigo(padrao, pt, en):
    """Conferência do código-fonte (sem os comentários): padrao é uma expressão regular do JavaScript."""
    import re as _re
    _re.compile(padrao)
    return {"re": padrao, "pt": pt, "en": en}

def _sem_comentarios(c):
    import re as _re
    return _re.sub(r"//[^\n]*", "", _re.sub(r"/\*.*?\*/", "", c, flags=_re.S))

def _conferir_regras(nome, solucao, exige, proibe):
    import re as _re
    limpo = _sem_comentarios(solucao)
    for r in exige or []:
        assert _re.search(r["re"], limpo), (nome, "solução não cumpre exige", r["re"])
    for r in proibe or []:
        assert not _re.search(r["re"], limpo), (nome, "solução cai em proibe", r["re"])

def dart(enunciado, inicial, testes, solucao, explica, pistas, contexto=None, apoio=None, exige=None, proibe=None, widgets=False, preludio=None):
    """Escrever Dart de verdade: a pessoa edita `inicial` no navegador e o motor (dart_eval em WebAssembly) roda os testes.
    O CI confere que `inicial` falha em algum teste e que `solucao` passa em todos (testes/codigo.mjs).
    Sem imports de pacotes: só Dart puro (dart:core). Use para lógica: modelos, validação, cálculo, estado, async."""
    assert testes and all(set(t) == {"rotulo", "expr", "espera"} for t in testes), enunciado
    assert "\t" not in inicial and "\t" not in solucao
    _conferir_regras(enunciado, solucao, exige, proibe)
    return _base("dart", enunciado, explica, pistas, contexto, apoio=apoio, inicial=inicial, testes=testes, solucao=solucao,
                 exige=exige or None, proibe=proibe or None, widgets=True if widgets else None, preludio=preludio)

TELA_CHECAGENS = {"sem_estouro", "existe", "nao_existe", "textos", "rotulos", "construidos_max", "rola", "texto_sem_altura_fixa"}

def tela(enunciado, inicial, widget, checagens, solucao, explica, pistas, contexto=None, apoio=None, toques=None, exige=None, proibe=None, preludio=None):
    """Montar uma tela com widgets do Flutter (subconjunto em js/motor/kora_ui.dart). `widget` = nome da classe que o jogo
    desenha (ex.: 'CartaoPao'). checagens: {"tipo": "sem_estouro", "larguras": [320, 412], "escala": 1},
    {"tipo": "existe", "filtro": {"w": "ListView", "builder": True}, "min": 1, "rotulo": L(...)}, {"tipo": "nao_existe", "filtro": {...}},
    {"tipo": "textos", "textos": [...]}, {"tipo": "rotulos"}, {"tipo": "construidos_max", "max": 30}, {"tipo": "rola"}.
    O CI confere que `inicial` falha em alguma checagem e `solucao` passa em todas.
    toques = rótulos (texto do botão ou tooltip) tocados em ordem antes de conferir, com setState de verdade;
    "campo:Rótulo=texto" digita num TextField (onChanged). exige/proibe = [regra_codigo(...)] sobre o código-fonte."""
    assert all(c["tipo"] in TELA_CHECAGENS for c in checagens), enunciado
    assert f"class {widget} " in solucao, (enunciado, widget)
    _conferir_regras(enunciado, solucao, exige, proibe)
    return _base("tela", enunciado, explica, pistas, contexto, apoio=apoio, inicial=inicial, widget=widget, checagens=checagens, solucao=solucao,
                 toques=toques or None, exige=exige or None, proibe=proibe or None, preludio=preludio)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)

def termo(t, d):
    return {"t": t, "d": d}

def missao(id, mundo, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, resumo=None, desafio=False):
    assert quem in ("koala", "pipo", "lurdes")
    assert all(r["tipo"] in ("escolha", "linha", "dart", "ordenar", "classificar") for r in revisao) and revisao, id
    d = {"id": id, "mundo": mundo, "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if resumo: d["resumo"] = resumo
    if desafio: d["desafio"] = True
    return d

# ---------- mundos e atos (a ordem e os atos vêm do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Descobrir", "Discover")},
    {"nome": L("Fundamentar", "Lay foundations")},
    {"nome": L("Investigar", "Investigate")},
    {"nome": L("Entregar", "Deliver")},
]
MUNDOS = [
    (1, "Pocket", "lampada", L("Ecossistemas mobile e requisitos", "Mobile ecosystems and requirements")),
    (2, "Screens", "painel", L("Componentes e layout", "Components and layout")),
    (3, "Dart", "documento", L("Tipos, funções e coleções", "Types, functions and collections")),
    (4, "Widgets", "camadas", L("Árvore de widgets", "The widget tree")),
    (5, "State", "pulso", L("Estado e eventos", "State and events")),
    (6, "Routes", "ida-volta", L("Navegação e fluxos", "Navigation and flows")),
    (7, "Forms", "escudo-ok", L("Formulários e validação", "Forms and validation")),
    (8, "Storage", "banco", L("Persistência local", "Local persistence")),
    (9, "Network", "sino", L("APIs e tratamento de erro", "APIs and error handling")),
    (10, "Permissions", "cadeado", L("Permissões e privacidade", "Permissions and privacy")),
    (11, "Inclusive", "balao", L("Acessibilidade e adaptação", "Accessibility and adaptation")),
    (12, "Release", "pacote", L("Testes, distribuição e alternativas nativas", "Testing, distribution and native alternatives")),
]
