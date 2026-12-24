# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conteúdo, tradução, acessibilidade, ideia de missão, exercício que não roda).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`, dizendo o que muda e como testar.
3. Missões ficam em `ferramentas/ato*.py` e o projeto final em `ferramentas/projeto_final.py` (guia em `ferramentas/AUTORIA.md`). Depois de editar, rode `python3 ferramentas/gerar_conteudo.py`, `python3 ferramentas/conferir_respostas.py`, `python3 ferramentas/gerar_pagina.py` e `python3 ferramentas/gerar_aulas.py`. Nunca edite `conteudo/jogo.json`, `index.html`, `aulas/` ou `ementa/index.html` à mão.
4. Exercício de código novo ou mudado: rode `node testes/codigo.mjs` (o código inicial precisa falhar e a solução passar no motor de verdade) e jogue a missão com `KOALA_MISSOES=<id> node testes/jogo.mjs`.
5. Rode os testes do README com o site servido localmente. O check `conteudo` do CI precisa passar; mudanças na bancada também passam pelo job `bancada` (`flutter analyze` e `flutter test`).

Regras de conteúdo: todo texto em português e inglês; casos realistas e fictícios (nenhuma empresa ou pessoa real); cada exercício com duas dicas e explicação de cada alternativa; toda missão com pelo menos um exercício em que se escreve código; cor nunca como único sinal; linguagem simples, para quem tem lógica básica e nunca fez um app. O currículo segue o GDD do Koala.app no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
