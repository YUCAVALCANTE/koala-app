# Segurança

Encontrou uma falha? Não abra uma issue pública. Use **Security → Report a vulnerability** neste repositório no GitHub (aviso privado).

## O que o jogo faz para se proteger

- **Conta a partir da segunda missão.** Sem conta, o progresso fica só no navegador (localStorage) e nada de login é carregado. Com conta (Google, GitHub ou Microsoft, pelo Supabase com PKCE), cada pessoa só lê e grava a própria linha em `progresso_app` (RLS). Apagar a conta apaga tudo (`apagar_minha_conta`).
- **Certificado conferido no servidor**: o código é emitido por uma função do banco que lê o progresso salvo; o navegador não grava na tabela de certificados.
- **Métricas anônimas**: só eventos (missão aberta, etapa concluída), nunca o que a pessoa digita.
- **Content Security Policy** em todas as páginas: nenhum script ou estilo inline, tudo servido do próprio site; conexões só com o Supabase e o contador GoatCounter. O jogo libera `'wasm-unsafe-eval'` e `worker-src 'self'` só para o motor Dart (WebAssembly do próprio site, num Web Worker).
- **Código da pessoa isolado**: o Dart dos exercícios roda num interpretador (dart_eval) dentro de um Web Worker; o interpretador não expõe a página, o armazenamento nem a rede ao programa; laço infinito é cortado por tempo e o worker é descartado. Nada do que a pessoa digita sai do navegador.
- **Biblioteca de login versionada** (`js/vendor/supabase.js`, supabase-js 2.119.2), conferida por SHA-256 no CI. Fontes locais.
- **CI só de leitura** (`permissions: contents: read`), checkout fixado por hash e sem credenciais persistidas; teste de segurança comum da Code Fauna (`seguranca.yml`).
- **Branch main protegida** por ruleset (`docs/github/ruleset-koala-app.json`): PR obrigatório, check `conteudo` verde, sem force push e sem exclusão.
