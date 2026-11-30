"""Entradas fora do alfabeto léxico devem falhar durante a tokenização."""
import unittest
from src.lexer import tokenize, LexError

class LexerInvalidTests(unittest.TestCase):
    def test_at(self):
        with self.assertRaisesRegex(LexError,'Caractere inesperado'): tokenize('@')
    def test_number_identifier(self):
        with self.assertRaisesRegex(LexError,'começar por dígito'): tokenize('1x')
    def test_non_ascii_identifier(self):
        with self.assertRaisesRegex(LexError,'Caractere inesperado'): tokenize('ação')
    def test_unicode_whitespace_is_not_accepted(self):
        with self.assertRaisesRegex(LexError,'Caractere inesperado'): tokenize('x\u00a0=1;')
    def test_unclosed_block_comment(self):
        with self.assertRaisesRegex(LexError,'não fechado'): tokenize('/* sem fechar')

if __name__=='__main__': unittest.main()
