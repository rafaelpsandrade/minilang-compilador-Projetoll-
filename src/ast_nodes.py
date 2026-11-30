"""Nós da AST; pontuação e parênteses redundantes são omitidos."""
from dataclasses import dataclass


@dataclass
class Program: statements: list
@dataclass
class Block: statements: list
@dataclass
class Assign: name: str; value: object
@dataclass
class Print: value: object
@dataclass
class If: condition: object; then_branch: object; else_branch: object | None
@dataclass
class While: condition: object; body: object
@dataclass
class For: initializer: Assign; condition: object; update: Assign; body: object
@dataclass
class Literal: value: object
@dataclass
class Variable: name: str
@dataclass
class Unary: operator: str; operand: object
@dataclass
class Binary: left: object; operator: str; right: object
