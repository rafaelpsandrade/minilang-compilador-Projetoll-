"""Lexer da MiniLang: converte caracteres em tokens com posição de origem."""
from dataclasses import dataclass


class LexError(Exception):
    pass


@dataclass(frozen=True)
class Token:
    type: str
    value: object
    line: int
    column: int

    def __repr__(self):
        return f"Token({self.type}, {self.value!r}, {self.line}:{self.column})"


KEYWORDS = {"true": "TRUE", "false": "FALSE", "print": "PRINT", "if": "IF",
            "else": "ELSE", "while": "WHILE", "for": "FOR"}
SINGLE = {"+": "PLUS", "-": "MINUS", "*": "STAR", "/": "SLASH", "(": "LPAREN",
          ")": "RPAREN", "{": "LBRACE", "}": "RBRACE", ";": "SEMI",
          "=": "ASSIGN", "<": "LT", ">": "GT"}
DOUBLE = {"<=": "LE", ">=": "GE", "==": "EQ", "!=": "NE"}
def _ascii_letter(ch): return "a" <= ch <= "z" or "A" <= ch <= "Z"
def _ascii_digit(ch): return "0" <= ch <= "9"


def tokenize(source: str) -> list[Token]:
    out, i, line, col = [], 0, 1, 1
    n = len(source)
    def emit(kind, value, start_line, start_col):
        out.append(Token(kind, value, start_line, start_col))
    def advance(fragment):
        nonlocal i, line, col
        for ch in fragment:
            if ch == "\n": line, col = line + 1, 1
            else: col += 1
        i += len(fragment)
    while i < n:
        ch = source[i]
        if ch in " \t\r\n": advance(ch); continue
        sl, sc = line, col
        if source.startswith("//", i):
            end = source.find("\n", i)
            advance(source[i:] if end < 0 else source[i:end]); continue
        if source.startswith("/*", i):
            end = source.find("*/", i + 2)
            if end < 0: raise LexError(f"Comentário de bloco não fechado em {sl}:{sc}")
            advance(source[i:end + 2]); continue
        if _ascii_digit(ch):
            j = i
            while j < n and _ascii_digit(source[j]): j += 1
            value = source[i:j]
            if j < n and (_ascii_letter(source[j]) or source[j] == "_"):
                bad = source[i:j + 1]
                raise LexError(f"Identificador não pode começar por dígito: {bad!r} em {sl}:{sc}")
            emit("INT", int(value), sl, sc); advance(value); continue
        if _ascii_letter(ch) or ch == "_":
            j = i + 1
            while j < n and (_ascii_letter(source[j]) or _ascii_digit(source[j]) or source[j] == "_"): j += 1
            value = source[i:j]
            emit(KEYWORDS.get(value, "IDENT"), value, sl, sc); advance(value); continue
        pair = source[i:i + 2]
        if pair in DOUBLE: emit(DOUBLE[pair], pair, sl, sc); advance(pair); continue
        if ch in SINGLE: emit(SINGLE[ch], ch, sl, sc); advance(ch); continue
        raise LexError(f"Caractere inesperado {ch!r} em {sl}:{sc}")
    out.append(Token("EOF", None, line, col))
    return out
