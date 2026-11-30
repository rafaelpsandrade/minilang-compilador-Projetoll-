# Especificação da MiniLang

## Alfabeto e tokens

O texto-fonte é lido como sequência de caracteres. Identificadores são limitados às letras ASCII e `_`, e dígitos decimais. O lexer ignora exatamente espaço ASCII (U+0020), tabulação (U+0009), carriage return/CR (U+000D) e line feed/LF (U+000A). Outros espaços Unicode, como U+00A0, não pertencem a essa classe e são rejeitados. As posições são contadas por linha e coluna começando em 1.

| Tipo | Padrão / lexema | Exemplo |
|---|---|---|
| `INT` | `[0-9]+` | `42` |
| `IDENT` | `[A-Za-z_][A-Za-z0-9_]*` exceto palavras reservadas | `total_1` |
| `TRUE`, `FALSE` | `true`, `false` | `true` |
| `PRINT`, `IF`, `ELSE`, `WHILE`, `FOR` | palavra completa reservada | `while` |
| `PLUS`, `MINUS`, `STAR`, `SLASH` | `+ - * /` | `*` |
| `LT`, `GT`, `LE`, `GE`, `EQ`, `NE` | `< > <= >= == !=` | `<=` |
| `ASSIGN` | `=` | `=` |
| `LPAREN`, `RPAREN`, `LBRACE`, `RBRACE`, `SEMI` | `( ) { } ;` | `{` |
| comentário | `//` até newline; extensão: `/* ... */` | `// nota` |
| `EOF` | fim da entrada | - |

O lexer aplica correspondência maximal-munch: tenta operadores de dois caracteres antes dos de um caractere; palavras completas são classificadas como reservadas após ler o identificador. `1x` é rejeitado como lexema malformado, e `@` como caractere não reconhecido. Comentários de bloco são extensão explícita ao escopo obrigatório, para diagnosticar o caso sem terminador.

## Gramática EBNF

```ebnf
program       = { statement } ;
statement     = assignment, ";"
              | print_stmt
              | if_stmt
              | while_stmt
              | for_stmt
              | block ;
assignment    = IDENT, "=", expression ;
print_stmt    = "print", "(", expression, ")", ";" ;
if_stmt       = "if", "(", expression, ")", block, [ "else", block ] ;
while_stmt    = "while", "(", expression, ")", block ;
for_stmt      = "for", "(", assignment, ";", expression, ";", assignment, ")", block ;
block         = "{", { statement }, "}" ;
expression    = comparison ;
comparison    = additive, [ ("<" | ">" | "<=" | ">=" | "==" | "!="), additive ] ;
additive      = multiplicative, { ("+" | "-"), multiplicative } ;
multiplicative= unary, { ("*" | "/"), unary } ;
unary         = "-", unary | primary ;
primary       = INT | "true" | "false" | IDENT | "(", expression, ")" ;
```

Na EBNF, `{}` significa zero ou mais repetições e `[]` significa opcional. As três cláusulas do `for` são obrigatórias; `assignment` nelas não inclui ponto e vírgula interno. A implementação exige bloco `{...}` em `if`, `while` e `for` (corpos não-bloco são rejeitados). A EBNF permite `else` somente após bloco de `if`.

## Precedência e associatividade

| Maior para menor | Operadores | Associatividade |
|---|---|---|
| 1 | unário `-` | prefixa, direita |
| 2 | `*`, `/` | esquerda |
| 3 | `+`, `-` binários | esquerda |
| 4 | `<`, `>`, `<=`, `>=`, `==`, `!=` | não associativos; no máximo um por expressão |

As produções em níveis separados implementam a precedência. Os ciclos `{...}` nos níveis aditivos e multiplicativos produzem associação à esquerda: `a-b-c` equivale a `(a-b)-c`. Comparação é opcional uma única vez; cadeias como `a < b < c` são erro sintático.

## Exemplos formais comentados

1. **Válido:** `x = 2 + 3 * 4; print(x);` - deriva por `assignment` e `print_stmt`; a árvore põe `*` abaixo de `+` na estrutura (`2 + (3 * 4)`).
2. **Válido:** `for (i = 0; i < 3; i = i + 1) { print(i); }` - deriva por `for_stmt`; inicialização, condição e atualização estão separadas por dois `;` e todas aparecem.
3. **Inválido léxico:** `x = 1 @ 2;` - `@` não pertence aos padrões de token; o lexer gera `LexError` antes da análise sintática.
4. **Inválido sintático:** `for (i = 0; i < 10) { print(i); }` - viola `for_stmt`, que requer `; assignment )` após a condição; falta a atualização e seu separador.
5. **Inválido sintático:** `x = (1 + ;` - viola `primary`/`expression`: após `+` espera-se uma expressão, mas ocorre `;`.
6. **Inválido semântico:** `print(nao_definida);` - tokens e gramática são válidos, mas a busca na tabela de símbolos falha porque a variável não recebeu valor.
7. **Inválido semântico:** `while (1) { print(1); }` - sintaxe válida, mas a condição de `while` deve ter valor booleano.

Arquivos completos de execução: `../exemplos/programa_valido.ml` e `../exemplos/programa_invalido.ml`.

## Lexer: expressões, estados e transições

Identificadores aceitam `[A-Za-z_][A-Za-z0-9_]*`, inteiros `[0-9]+`, pontuação é finita; somente U+0020, U+0009, U+000D e U+000A são ignorados como espaços em branco, além dos comentários. Cada padrão regular possui autômato finito reconhecedor; a implementação em varredura mantém um índice, consome o maior prefixo válido e mapeia palavras para reservadas. As rotinas de comentário detectam o terminador ou EOF. Uma entrada fora da união desses padrões é recusada, não emitida como token genérico.

Tabela de transições do autômato (classes de caracteres disjuntas; `S` é o estado inicial). `ACEITA` emite o token e reprocessa o primeiro caractere que encerra o lexema. `ERRO` interrompe a análise com a posição de origem.

| Estado | Entrada / condição | Próximo estado / ação |
|---|---|---|
| `S` | U+0020, U+0009, U+000D ou U+000A | `S`; descarta e atualiza linha/coluna |
| `S` | letra ASCII ou `_` | `ID`; inicia identificador |
| `ID` | letra ASCII, dígito ASCII ou `_` | `ID`; acumula |
| `ID` | outro caractere ou EOF | `ACEITA`: `IDENT` ou palavra reservada; reprocessa a fronteira |
| `S` | dígito ASCII | `NUM`; inicia inteiro |
| `NUM` | dígito ASCII | `NUM`; acumula |
| `NUM` | letra ASCII ou `_` | `ERRO`: número seguido de identificador (ex.: `1x`) |
| `NUM` | outro caractere ou EOF | `ACEITA`: `INT`; reprocessa a fronteira |
| `S` | `<`, `>`, `=`, `!` | `OP`; guarda o primeiro caractere |
| `OP` | `=` e prefixo `<`, `>`, `=`, `!` | `ACEITA`: `LE`, `GE`, `EQ`, `NE` (`<=`, `>=`, `==`, `!=`) |
| `OP` | outro caractere ou EOF e prefixo `<`, `>`, `=` | `ACEITA`: `LT`, `GT`, `ASSIGN`; reprocessa a fronteira |
| `OP` | outro caractere ou EOF e prefixo `!` | `ERRO`: `!` isolado não é token |
| `S` | `/` | examina o próximo caractere: `//`, `/*` ou divisão |
| `S` | `/` sem `/` ou `*` seguinte | `ACEITA`: `SLASH`; reprocessa a fronteira |
| `S` | `//` | `LINE_COMMENT`; descarta até newline ou EOF e retorna a `S` |
| `S` | `/*` | `BLOCK_COMMENT`; procura `*/` |
| `BLOCK_COMMENT` | caractere diferente de `*` | permanece em `BLOCK_COMMENT`; descarta |
| `BLOCK_COMMENT` | `*` | `BLOCK_STAR` |
| `BLOCK_STAR` | `/` | comentário encerrado; retorna a `S` |
| `BLOCK_STAR` | `*` | permanece em `BLOCK_STAR` |
| `BLOCK_STAR` | outro caractere | retorna a `BLOCK_COMMENT` |
| `BLOCK_COMMENT` ou `BLOCK_STAR` | EOF | `ERRO`: comentário de bloco não fechado (extensão) |
| `S` | `+ - * ( ) { } ;` | `ACEITA`: token simples correspondente |
| `S` | qualquer outro caractere | `ERRO`: caractere fora do alfabeto de tokens |

A varredura é determinística: em cada posição, a classe do próximo caractere determina a ação. A implementação testa operadores de dois caracteres antes dos simples (maximal-munch), lê o identificador inteiro antes de consultar `KEYWORDS` e não possui token genérico de fallback. A justificativa formal é que cada classe de lexema listada é regular e, portanto, reconhecível por autômato finito; o lexer executa a varredura equivalente sobre a união finita dessas classes e rejeita qualquer caractere sem transição válida. Os comentários são ignorados e não produzem tokens; `EOF` é emitido ao final da entrada.

## Parser e árvores sintáticas

A técnica é descida recursiva preditiva manual. Cada procedimento corresponde a um não-terminal e consome tokens da esquerda para a direita. Os níveis de chamada separam comparação, soma, produto, unário e primário, preservando precedência; laços nos níveis aditivo/multiplicativo preservam associação à esquerda. `while` e `for` têm palavras reservadas distintas, portanto o parser sabe qual produção usar sem backtracking. A verificação sequencial de delimitadores garante os três elementos do `for`.

```text
1 + 2 * 3                 (1 + 2) * 3
+                         *
├─ 1                      ├─ +
└─ *                      │  ├─ 1
   ├─ 2                   │  └─ 2
   └─ 3                   └─ 3
```

```text
While
├─ condition: Binary(Variable(x), <, Literal(3))
└─ body: Block
   └─ Assign(x, Binary(Variable(x), +, Literal(1)))

For
├─ initializer: Assign(i, Literal(0))
├─ condition: Binary(Variable(i), <, Literal(3))
├─ update: Assign(i, Binary(Variable(i), +, Literal(1)))
└─ body: Block
   └─ Print(Variable(i))
```

Comparada a LR/LL gerada por ferramenta, a descida recursiva é pequena, transparente e adequada à gramática em camadas; a limitação é manutenção manual, sem recuperação avançada nem mensagens tão robustas quanto geradores. Uma alternativa bottom-up LR/SLR oferece tratamento sistemático de gramáticas maiores, mas exige tabela/gerador e é menos didática neste núcleo pequeno. A escolha é compatível com os prefixos distintos de comandos e elimina recursão à esquerda nas expressões.

## AST e preservação semântica

A árvore sintática concreta contém delimitadores e detalhes da derivação. A AST retém estrutura executável: `Program`, `Block`, `Assign`, `Print`, `If`, `While(condition, body)`, `For(initializer, condition, update, body)`, `Literal`, `Variable`, `Unary`, `Binary`. Parênteses usados apenas para agrupamento e pontuação são removidos após terem definido a estrutura; nenhuma operação, ordem de avaliação, expressão de cláusula ou corpo é descartado. Por isso, cada nó da AST determina os mesmos valores e fluxos de controle da frase reconhecida.

Exemplo de AST: `{ x = 0; while (x < 2) { print(x); x = x + 1; } }`

```text
Program
└─ Block
   ├─ Assign(x, Literal(0))
   └─ While(Binary(Variable(x), <, Literal(2)), Block[
      Print(Variable(x)),
      Assign(x, Binary(Variable(x), +, Literal(1)))])
```

## Tabela de símbolos e semântica operacional

A tabela é um dicionário `nome → int|bool`, suficiente porque não há escopo aninhado, funções ou declarações. Atribuição calcula a expressão e insere/substitui o valor; leitura consulta o nome e gera erro se ausente. Operações aritméticas e relacionais de ordem exigem inteiros; igualdade exige tipos iguais; condições exigem booleano; divisão por zero falha.

- `print(e)`: avalia `e` e acrescenta o valor à saída.
- `if(c) B1 else B2`: exige booleano em `c`; executa exatamente um bloco.
- `while(c) B`: testa `c`; enquanto verdadeiro executa `B` e reavalia `c`.
- `for(Ai; c; Au) B`: executa inicialização `Ai`; testa `c`; se verdadeiro executa `B`, atualização `Au` e volta ao teste. Se falso termina.

Um limite configurável de iterações interrompe laço que não progride e fornece diagnóstico em vez de travar a suíte. Isso é proteção operacional, não uma prova de término do programa.

## Catálogo de erros e recuperação

| Categoria / mensagem | Causa | Exemplo |
|---|---|---|
| Léxico: `Caractere inesperado` | caractere fora do alfabeto | `x = @;` |
| Léxico: `Identificador não pode começar por dígito` | número seguido imediatamente de letra | `x = 1abc;` |
| Léxico: `Comentário de bloco não fechado` | falta `*/` (extensão documentada) | `/* nota` |
| Sintático: `Expressão inválida` | operador sem operando | `x = (1 + ;` |
| Sintático: `Esperado ';' após condição do for` | cláusula separadora ausente | `for(i=0; i<3 i=i+1){}` |
| Sintático: `Esperado ASSIGN`/fim inesperado | atribuição de atualização incompleta | `for(i=0; i<3; i+1){}` |
| Semântico: `Variável não definida` | leitura antes da primeira atribuição | `print(x);` |
| Semântico: `Condição ... deve ser booleana` | condição inteira | `while (1) {}` |
| Semântico: `Divisão por zero` | divisor avaliado como zero | `print(5 / 0);` |

O diagnóstico interrompe no primeiro erro fatal e inclui posição léxica/sintática disponível. A recuperação por sincronização foi deixada de fora para manter simples a correspondência entre erro e causa; o erro é explícito e evita executar AST parcial. Para editor educacional, uma etapa futura poderia sincronizar em `;` ou `}` e emitir múltiplos diagnósticos.
