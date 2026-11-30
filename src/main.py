"""CLI mínima para executar um arquivo MiniLang."""
import sys
from pathlib import Path
from .interpreter import run
from .lexer import LexError
from .parser import ParseError
from .interpreter import SemanticError


def main(argv=None):
    argv=sys.argv[1:] if argv is None else argv
    if len(argv)!=1:
        print("Uso: python -m src.main <arquivo.ml>", file=sys.stderr); return 2
    path=Path(argv[0])
    try:
        output, symbols=run(path.read_text(encoding="utf-8"))
        for value in output: print(str(value).lower() if isinstance(value,bool) else value)
        return 0
    except (LexError, ParseError, SemanticError, OSError) as exc:
        print(f"Erro: {exc}", file=sys.stderr); return 1


if __name__ == "__main__": raise SystemExit(main())
