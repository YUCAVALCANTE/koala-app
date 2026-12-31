"""Gera o index.html do jogo: a casca que o JavaScript preenche, com texto estático para busca (a lista dos 12 mundos
e das 37 missões, com link para as aulas), JSON-LD de curso e CSP sem script inline. A CSP libera 'wasm-unsafe-eval' e
worker-src 'self' porque o Dart dos exercícios roda num worker com WebAssembly (js/motor/).
Uso: python3 ferramentas/gerar_pagina.py [--conferir]"""
import html, json, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo" / "jogo.json").read_text(encoding="utf-8"))
e = lambda s: html.escape(str(s), quote=False)
URL = "https://yucavalcante.com/koala-app/"
DESC = ("Jogue o Koala.app: aprenda a criar apps com Flutter e Dart do zero, de graça, montando o app da vila de Kora com a Koala, "
        "o Pipo e a Dona Lurdes. Dart de verdade rodando no navegador, telas que você vê funcionar e um projeto final. Sem instalar nada e com a primeira missão sem conta.")
ld = {"@context": "https://schema.org", "@type": "Course", "name": "Koala.app · Curso de Flutter e Dart grátis",
      "description": "Desenvolvimento de apps do zero, jogando: requisitos e ecossistemas mobile, Dart, widgets e layout, navegação, estado, dados e APIs, testes, acessibilidade, segurança e publicação nas lojas. Dart de verdade rodando no navegador. Gratuito, em português e inglês.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "url": URL, "image": URL + "img/capa.png",
      "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "PT20H"},
      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {m['nome']}", "description": m["tema"]["pt"]} for m in C["mundos"]]}
lista = "\n".join(
    f'      <li><a href="aulas/{m["numero"]:02d}/">Mundo {m["numero"]} · <span lang="en">{e(m["nome"])}</span> · {e(m["tema"]["pt"])}</a>: '
    + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in m["missoes"]) + "</li>" for m in C["mundos"])
CSP = ("default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; worker-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; object-src 'none'; base-uri 'self'; form-action 'none'")
pagina = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>Curso de Flutter e Dart grátis, jogando · Koala.app</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#f6efe2">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
<link rel="alternate" hreflang="en" href="{URL}?lang=en">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="Koala.app · Flutter e Dart, jogando">
<meta property="og:description" content="Apps com Flutter e Dart do zero, grátis: monte o app da vila de Kora com Dart de verdade rodando no navegador.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/capa.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="fontes/outfit-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fontes/nunito-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/jogo.css?v=10">
<link rel="stylesheet" href="css/telas-flutter.css?v=1">
<link rel="modulepreload" href="js/jogo/app.js">
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Koala.app: curso de Flutter e Dart grátis, jogando</h1>
    <p>Aprenda a criar apps do zero montando o app da vila de Kora com a coala Koala, o petauro Pipo e a Dona Lurdes da padaria. Doze mundos em quatro atos, 37 missões, Dart de verdade rodando no navegador e um projeto final. Abrindo a vila…</p>
    <ol>
{lista}
    </ol>
    <noscript><p>O jogo precisa de JavaScript ligado. / The game needs JavaScript enabled. <a href="ementa/">Ver a ementa / See the syllabus</a> · <a href="aulas/">Ler as aulas / Read the lessons</a></p></noscript>
  </div>
</main>
<div id="anuncio" class="visualmente-oculto" aria-live="polite"></div>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
arq = RAIZ / "index.html"
if "--conferir" in sys.argv:
    if not arq.exists() or arq.read_text(encoding="utf-8") != pagina:
        sys.exit("index.html desatualizado: rode python3 ferramentas/gerar_pagina.py")
    print("index.html em dia.")
else:
    arq.write_text(pagina, encoding="utf-8")
    print("index.html gerado.")
