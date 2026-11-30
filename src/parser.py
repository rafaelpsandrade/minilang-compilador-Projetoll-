"""Parser descendente recursivo para a gramática MiniLang."""
from .ast_nodes import *


class ParseError(Exception): pass


class Parser:
    def __init__(self, tokens): self.tokens, self.i = tokens, 0
    @property
    def current(self): return self.tokens[self.i]
    def match(self, *types):
        if self.current.type in types:
            t = self.current; self.i += 1; return t
        return None
    def expect(self, kind, expected=None):
        t = self.match(kind)
        if t: return t
        want = expected or kind
        raise ParseError(f"Esperado {want}, encontrado {self.current.type} ({self.current.value!r}) em {self.current.line}:{self.current.column}")
    def parse(self):
        items=[]
        while self.current.type != "EOF": items.append(self.statement())
        return Program(items)
    def statement(self):
        if self.match("LBRACE"):
            items=[]
            while self.current.type not in ("RBRACE", "EOF"): items.append(self.statement())
            self.expect("RBRACE", "'}'"); return Block(items)
        if self.match("PRINT"):
            self.expect("LPAREN"); value=self.expression(); self.expect("RPAREN"); self.expect("SEMI"); return Print(value)
        if self.match("IF"):
            self.expect("LPAREN"); cond=self.expression(); self.expect("RPAREN"); then=self.statement()
            if not isinstance(then, Block): raise ParseError("O corpo de if deve ser um bloco entre chaves")
            other=self.statement() if self.match("ELSE") else None
            if other is not None and not isinstance(other, Block): raise ParseError("O corpo de else deve ser um bloco entre chaves")
            return If(cond, then, other)
        if self.match("WHILE"):
            self.expect("LPAREN"); cond=self.expression(); self.expect("RPAREN")
            body=self.statement()
            if not isinstance(body, Block): raise ParseError("O corpo de while deve ser um bloco entre chaves")
            return While(cond, body)
        if self.match("FOR"):
            self.expect("LPAREN"); init=self.assignment(False); self.expect("SEMI", "';' após inicialização do for")
            cond=self.expression(); self.expect("SEMI", "';' após condição do for")
            update=self.assignment(False); self.expect("RPAREN"); body=self.statement()
            if not isinstance(body, Block): raise ParseError("O corpo de for deve ser um bloco entre chaves")
            return For(init, cond, update, body)
        if self.current.type == "IDENT": return self.assignment(True)
        raise ParseError(f"Comando inválido: {self.current.type} em {self.current.line}:{self.current.column}")
    def assignment(self, semicolon):
        name=self.expect("IDENT", "identificador").value; self.expect("ASSIGN", "'='"); value=self.expression()
        if semicolon: self.expect("SEMI", "';'")
        return Assign(name,value)
    def expression(self): return self.comparison()
    def comparison(self):
        left=self.addition()
        if self.current.type in ("LT","GT","LE","GE","EQ","NE"):
            op=self.current.value; self.i+=1; right=self.addition()
            if self.current.type in ("LT","GT","LE","GE","EQ","NE"):
                raise ParseError("Comparações encadeadas não são permitidas; use parênteses explícitos")
            return Binary(left,op,right)
        return left
    def addition(self):
        node=self.multiplication()
        while self.current.type in ("PLUS","MINUS"):
            op=self.current.value; self.i+=1; node=Binary(node,op,self.multiplication())
        return node
    def multiplication(self):
        node=self.unary()
        while self.current.type in ("STAR","SLASH"):
            op=self.current.value; self.i+=1; node=Binary(node,op,self.unary())
        return node
    def unary(self):
        if self.match("MINUS"): return Unary("-",self.unary())
        return self.primary()
    def primary(self):
        t=self.match("INT")
        if t: return Literal(t.value)
        if self.match("TRUE"): return Literal(True)
        if self.match("FALSE"): return Literal(False)
        t=self.match("IDENT")
        if t: return Variable(t.value)
        if self.match("LPAREN"):
            node=self.expression(); self.expect("RPAREN", "')'"); return node
        raise ParseError(f"Expressão inválida: {self.current.type} em {self.current.line}:{self.current.column}")


def parse(tokens): return Parser(tokens).parse()
