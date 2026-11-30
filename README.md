# MiniLang - Compilador-intérprete didático

Projeto da Unidade II da disciplina **Linguagens Formais e Compiladores**. A MiniLang é uma linguagem didática com inteiros, booleanos, variáveis, atribuição, expressões, `print`, `if/else`, blocos e laços `while` e `for`.

## Integrantes

- Rafael Pereira Santos de Andrade
- Yago Carvalho
- Bruno Valença Gama de Jesus

## Video da apresentação

link: https://youtu.be/R7P0IVuBjGA

## Arquitetura

O processamento segue o pipeline **código-fonte → lexer → parser descendente recursivo → AST → interpretador**.

- `src/lexer.py`: reconhece tokens e informa posição de erros léxicos.
- `src/parser.py`: reconhece a gramática e constrói a AST respeitando precedência e associatividade.
- `src/ast_nodes.py`: define os nós executáveis da AST, incluindo `While` e `For`.
- `src/interpreter.py`: mantém a tabela de símbolos, verifica tipos e executa os comandos.
- `src/main.py`: interface de linha de comando.

## Requisitos

- Python 3.10 ou superior.
- A implementação utiliza somente a biblioteca padrão do Python; não há dependências externas obrigatórias.

## Execução

Na raiz do repositório, execute:

```bash
# Exemplo válido: deve imprimir 12
python -m src.main exemplos/programa_valido.ml

# Exemplo inválido: deve informar erro sintático no for incompleto
python -m src.main exemplos/programa_invalido.ml

# Suíte automatizada
python -m unittest discover -s tests -v
```

O interpretador limita cada laço a 10.000 iterações por padrão para evitar que um programa de teste infinito trave a execução. Em uso programático, o limite pode ser alterado com `run(source, max_loop_iterations=N)`, importado de `src.interpreter`.

## Escopo e decisões da MiniLang

- Inteiros decimais, booleanos `true` e `false`, identificadores ASCII, atribuição e `print`.
- Operadores `+`, `-`, `*`, `/`, unário `-`, comparações `<`, `>`, `<=`, `>=`, `==` e `!=`.
- `if/else`, blocos, `while` e `for` com inicialização, condição e atualização obrigatórias.
- Comentários de linha `//`; comentários de bloco `/* ... */` são uma extensão implementada para diagnosticar comentário não fechado.
- São ignorados somente espaço ASCII (U+0020), tabulação (U+0009), CR (U+000D) e LF (U+000A). Outros espaços Unicode são rejeitados.
- Condições de `if`, `while` e `for` devem ser booleanas. Variáveis precisam receber valor antes da leitura.
- A divisão `/` entre inteiros utiliza divisão inteira com arredondamento para baixo.
- Funções, escopos aninhados, tipos compostos, geração de código nativo e recuperação após o primeiro erro não fazem parte do escopo.

## Documentação e testes

- `docs/gramatica.md`: alfabeto, tokens, EBNF, precedência/associatividade, autômato, árvores, AST, semântica e catálogo de erros.
- `docs/relatorio.pdf`: relatório técnico de três páginas, com fundamentação, decisões, erros, testes e análise crítica do uso de IA.
- `docs/diario_de_bordo.md`: registro retrospectivo por etapas técnicas e responsabilidades a confirmar pelos integrantes.
- `tests/validos/` e `tests/invalidos/`: testes por etapa e testes de fronteira dos laços.
- `exemplos/`: programas de demonstração.
- `declaracao_IA.md`: declaração obrigatória da ferramenta e das finalidades de uso.

## Publicação e apresentação

O repositório deve permanecer público. Cada integrante deve postar individualmente o link no espaço indicado no Teams. O vídeo de apresentação de cinco minutos deve ser adicionado em `docs/apresentacao.mp4` ou disponibilizado por link público registrado no README. O vídeo está disponível em [docs/apresentacao.mp4](docs/apresentacao.mp4); duração de 3min22s (inferior aos cinco minutos solicitados). Todos os integrantes devem executar o projeto e conseguir explicar suas decisões técnicas.

## Uso de IA

Foi utilizado ChatGPT (GPT-6) como apoio à organização da gramática, revisão de código, sugestão de testes e documentação. As finalidades específicas estão declaradas em `declaracao_IA.md`; a análise crítica e as correções identificadas durante esta revisão estão no relatório técnico.
