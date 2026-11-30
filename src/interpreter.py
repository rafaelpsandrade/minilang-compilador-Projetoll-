"""Interpretador estrito da AST MiniLang com limite contra laços infinitos."""
from .ast_nodes import *
from .lexer import tokenize
from .parser import parse


class SemanticError(Exception): pass


class Interpreter:
    def __init__(self, max_loop_iterations=10000):
        self.symbols={}; self.output=[]; self.max_loop_iterations=max_loop_iterations
    def eval(self, node):
        if isinstance(node, Literal): return node.value
        if isinstance(node, Variable):
            if node.name not in self.symbols: raise SemanticError(f"Variável não definida: {node.name}")
            return self.symbols[node.name]
        if isinstance(node, Unary):
            value=self.eval(node.operand); self.require_int(value,"operador unário -"); return -value
        if isinstance(node, Binary):
            a,b=self.eval(node.left),self.eval(node.right); op=node.operator
            if op in ("+","-","*","/"):
                self.require_int(a, f"operador {op}"); self.require_int(b, f"operador {op}")
                if op=="+": return a+b
                if op=="-": return a-b
                if op=="*": return a*b
                if b==0: raise SemanticError("Divisão por zero")
                return a//b
            if op in ("<",">","<=",">="):
                self.require_int(a,f"comparação {op}"); self.require_int(b,f"comparação {op}")
                return {"<":a<b,">":a>b,"<=":a<=b,">=":a>=b}[op]
            if op in ("==","!="):
                if type(a) is not type(b): raise SemanticError("Comparação de valores com tipos incompatíveis")
                return a==b if op=="==" else a!=b
        raise SemanticError(f"Expressão não suportada: {type(node).__name__}")
    @staticmethod
    def require_int(value, context):
        if type(value) is not int: raise SemanticError(f"Tipo incompatível em {context}: esperado inteiro")
    def require_bool(self, value, context):
        if type(value) is not bool: raise SemanticError(f"Condição de {context} deve ser booleana")
    def assign(self, node): self.symbols[node.name]=self.eval(node.value)
    def exec_stmt(self,node):
        if isinstance(node,Program) or isinstance(node,Block):
            for stmt in node.statements: self.exec_stmt(stmt)
        elif isinstance(node,Assign): self.assign(node)
        elif isinstance(node,Print): self.output.append(self.eval(node.value))
        elif isinstance(node,If):
            cond=self.eval(node.condition); self.require_bool(cond,"if")
            self.exec_stmt(node.then_branch if cond else node.else_branch) if (cond or node.else_branch) else None
        elif isinstance(node,While):
            count=0
            while True:
                cond=self.eval(node.condition); self.require_bool(cond,"while")
                if not cond: break
                if count>=self.max_loop_iterations: raise SemanticError(f"Limite de {self.max_loop_iterations} iterações excedido em while")
                self.exec_stmt(node.body); count+=1
        elif isinstance(node,For):
            self.assign(node.initializer); count=0
            while True:
                cond=self.eval(node.condition); self.require_bool(cond,"for")
                if not cond: break
                if count>=self.max_loop_iterations: raise SemanticError(f"Limite de {self.max_loop_iterations} iterações excedido em for")
                self.exec_stmt(node.body); self.assign(node.update); count+=1
        else: raise SemanticError(f"Comando não suportado: {type(node).__name__}")
    def run(self, program): self.exec_stmt(program); return self.output


def run(source, max_loop_iterations=10000):
    tree=parse(tokenize(source)); machine=Interpreter(max_loop_iterations); return machine.run(tree), machine.symbols
