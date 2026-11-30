# Diário de bordo — Projeto MiniLang

**Disciplina:** Linguagens Formais e Compiladores  
**Projeto:** Compilador-intérprete da linguagem MiniLang  
**Integrantes:** Rafael Pereira Santos de Andrade, Yago Carvalho e Bruno Valença Gama de Jesus  
**Período de consolidação registrado:** 28/11/2026  
**Repositório público:** https://github.com/rafixsftpsantos-png/minilang-compilador-Projetoll-

## Contexto do desenvolvimento

O desenvolvimento e a organização final do projeto foram concentrados na reta final do prazo. Este documento é um **registro retrospectivo por etapas técnicas**, organizado a partir dos arquivos e do funcionamento da versão entregue. Ele não representa quatro semanas de reuniões nem cria datas anteriores que não estejam comprovadas. O grupo deve complementar este arquivo caso possua mensagens, arquivos ou anotações que comprovem atividades em datas anteriores.

O repositório público do GitHub foi criado em **28/11/2026, às 17h22 (horário de Brasília)**. Na consulta feita durante esta revisão, o remoto ainda continha apenas o README inicial, sem os fontes, testes e documentos do projeto. Assim, a criação do repositório marca o início da publicação, não a evolução do desenvolvimento. O primeiro envio dos arquivos deve gerar o primeiro commit real do projeto; não foram criados commits retroativos.

## Organização das responsabilidades do trio

Para organizar a finalização e a apresentação técnica, as frentes de trabalho foram distribuídas conforme os componentes do compilador. Esta divisão indica a responsabilidade principal de cada integrante na organização da entrega; atividades de revisão e integração são compartilhadas. Os integrantes devem ajustar a descrição caso a participação efetiva tenha sido diferente.

| Integrante | Frente principal | Atividades e artefatos relacionados |
|---|---|---|
| **Rafael Pereira Santos de Andrade** | Especificação e integração | Conferência dos requisitos; organização da gramática EBNF, precedência e exemplos; integração do fluxo completo; revisão do README e da estrutura de entrega. Arquivos relacionados: `docs/gramatica.md`, `exemplos/`, `src/main.py` e `README.md`. |
| **Yago Carvalho** | Análise léxica e sintática | Organização dos tokens e palavras reservadas; reconhecimento de identificadores, números e operadores; análise de entradas inválidas; parser por descida recursiva e precedência. Arquivos relacionados: `src/lexer.py`, `src/parser.py` e testes léxicos/sintáticos. |
| **Bruno Valença Gama de Jesus** | AST e interpretação | Estrutura dos nós executáveis; tabela de símbolos; avaliação de expressões e comandos; regras semânticas e execução dos laços. Arquivos relacionados: `src/ast_nodes.py`, `src/interpreter.py` e testes semânticos/de laços. |
| **Todos** | Integração e validação | Revisão da correspondência entre gramática e código; execução dos programas de demonstração; conferência dos testes; preparação do relatório e do vídeo. |

## Etapa 1 — Especificação da MiniLang

**Data do registro de consolidação:** 28/11/2026  
**Objetivo:** transformar o enunciado em uma especificação que pudesse orientar o lexer, o parser e o interpretador.

**Trabalho técnico registrado nos artefatos:**

- Definição de inteiros, booleanos, identificadores, palavras reservadas, operadores e delimitadores.
- Organização da gramática EBNF e das regras de precedência e associatividade.
- Definição dos comandos de atribuição, `print`, `if/else`, blocos, `while` e `for`.
- Especificação das condições booleanas e das três cláusulas obrigatórias do `for`.
- Preparação de programas válidos e inválidos para orientar a validação.

**Responsabilidade principal na divisão do trio:** Rafael — consolidação da especificação; Yago Carvalho — conferência dos tokens e construções sintáticas; Bruno — conferência das estruturas de comando e regras de execução.

**Resultado verificável:** `docs/gramatica.md`, `exemplos/programa_valido.ml` e `exemplos/programa_invalido.ml`.

## Etapa 2 — Lexer e parser

**Data do registro de consolidação:** 28/11/2026  
**Objetivo:** transformar o código-fonte em tokens e verificar se a sequência de tokens respeita a gramática.

**Trabalho técnico registrado nos artefatos:**

- O lexer reconhece inteiros, identificadores ASCII, palavras reservadas, operadores simples e compostos e delimitadores.
- A leitura prioriza operadores de dois caracteres, como `<=`, `>=`, `==` e `!=`.
- Entradas como `@`, `1x` e identificadores fora do alfabeto ASCII são rejeitadas; comentário de bloco não fechado também é detectado como extensão.
- O parser usa descida recursiva, com níveis separados para comparação, soma, multiplicação, unário e expressões primárias.
- Os comandos `while` e `for` são reconhecidos por suas palavras reservadas. O `for` exige inicialização, condição e atualização, separadas pelos dois pontos e vírgulas.

**Responsabilidade principal na divisão do trio:** Yago Carvalho — lexer e parser; Rafael — alinhamento entre gramática, exemplos e integração; Bruno — conferência das estruturas de comandos e dos cenários inválidos.

**Resultado verificável:** `src/lexer.py`, `src/parser.py`, `tests/validos/test_lexer_valido.py`, `tests/invalidos/test_lexer_invalido.py`, `tests/validos/test_parser_valido.py` e `tests/invalidos/test_parser_invalido.py`.

## Etapa 3 — AST e interpretador

**Data do registro de consolidação:** 28/11/2026  
**Objetivo:** representar a estrutura sintática em nós executáveis e aplicar as regras semânticas da MiniLang.

**Trabalho técnico registrado nos artefatos:**

- Definição dos nós `Program`, `Block`, `Assign`, `Print`, `If`, `While`, `For`, `Literal`, `Variable`, `Unary` e `Binary`.
- O nó `While` armazena condição e corpo; o nó `For` armazena inicialização, condição, atualização e corpo.
- O interpretador usa uma tabela de símbolos global para armazenar valores de variáveis.
- A avaliação verifica variáveis não definidas, tipos incompatíveis, condições não booleanas e divisão por zero.
- O `while` testa a condição antes de cada execução. O `for` executa inicialização, teste, corpo, atualização e retorna ao teste.
- Há limite configurável de iterações para evitar que um laço infinito bloqueie os testes.

**Responsabilidade principal na divisão do trio:** Bruno — AST e interpretador; Yago Carvalho — conferência da estrutura produzida pelo parser; Rafael — integração do fluxo e conferência da semântica com a especificação.

**Resultado verificável:** `src/ast_nodes.py`, `src/interpreter.py`, `tests/validos/test_ast.py`, `tests/validos/test_interpreter_valido.py`, `tests/validos/test_lacos.py`, `tests/invalidos/test_interpreter_invalido.py` e `tests/invalidos/test_laco_infinito.py`.

## Etapa 4 — Integração e validação final

**Data do registro de consolidação:** 28/11/2026  
**Objetivo:** verificar o caminho completo desde o arquivo `.ml` até a execução ou o diagnóstico de erro.

**Verificações executadas na revisão técnica da versão incluída neste pacote:**

- A suíte `python -m unittest discover -s tests -v` concluiu com **29 testes aprovados**.
- `python -m src.main exemplos/programa_valido.ml` produziu a saída `12`.
- `python -m src.main exemplos/programa_invalido.ml` rejeitou o `for` incompleto por falta do separador/da cláusula obrigatória.
- Os módulos de `src/` e `tests/` passaram pela verificação sintática com `python -m compileall -q src tests`.
- Foram organizados o relatório técnico, a gramática, os exemplos e as instruções de execução.

**Responsabilidade principal na divisão do trio:** Rafael — integração e organização da entrega; Yago Carvalho — conferência de lexer/parser e entradas inválidas; Bruno — conferência da execução, semântica e laços. A revisão e a apresentação final são responsabilidades dos três.

**Resultado verificável:** suíte de testes, exemplos `.ml`, `README.md`, `docs/gramatica.md` e `docs/relatorio.pdf`.

## Uso da ferramenta de IA e revisão humana

Foi utilizado ChatGPT (GPT-6) como apoio para acelerar a organização da gramática, a revisão de trechos de código, a sugestão de casos de teste e a documentação. As sugestões não foram tratadas como respostas automaticamente corretas: foram confrontadas com a EBNF, com a implementação e com a execução dos testes. A análise dos pontos que exigiram maior atenção está no relatório técnico e na declaração `declaracao_IA.md`.

## Limitações do acompanhamento

- O desenvolvimento foi concentrado na reta final; este registro retrospectivo por etapas não deve ser apresentado como prova de quatro semanas de reuniões ou acompanhamento contínuo.
- O repositório GitHub foi criado em 28/11/2026. Na consulta desta revisão, ainda não havia código-fonte ou documentação do projeto no remoto. Os commits de publicação e alterações devem documentar apenas ações reais feitas a partir da criação.
- A divisão de responsabilidades acima organiza a participação técnica para a conclusão e defesa do projeto. O trio deve confirmar que ela corresponde ao trabalho de cada integrante e corrigir qualquer atribuição que não corresponda aos fatos.
- A gravação do vídeo e a postagem individual do link no Teams permanecem como tarefas do grupo.


## Ajuste de consistência léxica na revisão final

Na conferência cruzada entre `src/lexer.py` e `docs/gramatica.md`, foi identificada uma diferença na definição de espaços em branco: o método `isspace()` reconhecia caracteres Unicode adicionais, enquanto a tabela do autômato descrevia apenas espaço ASCII, tabulação, CR e LF. Para manter a implementação equivalente à especificação, o lexer passou a aceitar explicitamente apenas `" \t\r\n"`. Foram acrescentados testes para verificar a aceitação desses separadores e a rejeição de espaço Unicode U+00A0.

**Validação da versão final:** a quantidade de testes deve ser obtida pela execução de `python -m unittest discover -s tests -v` após a alteração. O repositório público foi criado em 28/11/2026; o histórico do Git registra a publicação a partir dessa data, sem commits retroativos.
