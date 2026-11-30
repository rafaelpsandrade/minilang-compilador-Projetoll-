"""Esperado: entradas rejeitadas sintaticamente, incluindo for incompleto."""
import unittest
from src.parser import parse, ParseError
from src.lexer import tokenize

class ParserInvalidTests(unittest.TestCase):
    def rejects(self, source):
        with self.assertRaises(ParseError): parse(tokenize(source))
    def test_missing_for_update(self): self.rejects('for(i=0; i<10){print(i);}')
    def test_bad_expression(self): self.rejects('x=(1+;')
    def test_chained_comparison(self): self.rejects('print(1<2<3);')

if __name__=='__main__': unittest.main()
