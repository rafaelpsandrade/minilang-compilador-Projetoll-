import unittest
from src.lexer import tokenize

class LexerValidTests(unittest.TestCase):
    def test_reserved_and_operators(self):
        kinds=[t.type for t in tokenize('while for <= >= == != true false // ok\n')]
        self.assertEqual(kinds,['WHILE','FOR','LE','GE','EQ','NE','TRUE','FALSE','EOF'])
    def test_only_ascii_whitespace_separates_tokens(self):
        ts=tokenize('x = 1;\t\r\ny = 2;')
        self.assertEqual([t.type for t in ts], ['IDENT','ASSIGN','INT','SEMI','IDENT','ASSIGN','INT','SEMI','EOF'])

    def test_block_comment_extension_and_positions(self):
        ts=tokenize('/* ok */\nx = 12;')
        self.assertEqual((ts[0].type,ts[0].line,ts[0].column),('IDENT',2,1))

if __name__=='__main__': unittest.main()
