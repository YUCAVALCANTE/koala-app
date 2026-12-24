# Acessibilidade · Koala.app

Meta: WCAG 2.2 nível AA no jogo, nas aulas e na ementa.

## Testes automáticos (rodam no CI em todo PR)

- `testes/acessibilidade-jogo.mjs`: axe-core com as regras WCAG 2.0, 2.1 e 2.2 A/AA e boas práticas em todas as telas do jogo (início, ajustes, mundo, diário, selos, certificado, revisão, "Já sei um pouco", projeto final, abertura de missão, cada tipo de exercício na pergunta, no aviso e no acerto, e o erro), nas aulas e na página 404. Roda no computador (1280 px), no iPhone 13 e em 320 px, em português e inglês, com e sem animação. Também confere rolagem lateral e alvos de toque de pelo menos 24 px.
- O mesmo teste usa só o teclado no editor de código: a caixa mostra o foco, Tab escreve dois espaços, Esc e depois Tab levam ao botão Rodar (que também mostra o foco) e Shift+Tab volta ao editor.
- `testes/acessibilidade.mjs`: a mesma auditoria na ementa, com todos os mundos abertos.

## O que o jogo faz

- Tudo funciona só com teclado, com foco visível e ordem de tabulação na ordem da leitura. Ao trocar de tela, o foco vai para o título.
- Editor de código: `<textarea>` de verdade, com rótulo e instrução ligada por `aria-describedby`. Tab escreve espaços para não atrapalhar quem programa; a saída do editor (Esc e Tab) está escrita logo abaixo dele.
- Resultados de código, acertos e erros são anunciados por uma região `aria-live`. Testes que passaram e que falharam têm texto, não só cor.
- Prévia das telas: cada celular desenhado tem legenda com a largura; o estouro de layout aparece com listras e também no nome acessível da prévia ("a tela estoura 24 px").
- Apontar a linha: cada linha é um botão de opção com o número da linha no nome acessível; as setas do teclado andam entre elas.
- Ajustes guardados no navegador: texto maior, alto contraste, animações (segue "reduzir movimento" do sistema) e sons.
- O conteúdo está em português e inglês, com `lang` marcado nos trechos no outro idioma. As aulas e a ementa são HTML estático, legíveis sem JavaScript.
- Mascote e personagens têm descrição em texto; a arte decorativa fica escondida dos leitores de tela.

## O que ainda falta

- Testes com pessoas e tecnologias assistivas (leitor de tela no celular e no computador, ampliação, controle por voz) antes de declarar conformidade total.
- Encontrou uma barreira? Abra uma issue contando a tela, o aparelho e a tecnologia que usa.
