import unittest
from src.parser import parse
from src.lexer import tokenize
from src.ast_nodes import Binary, For, While

class ParserValidTests(unittest.TestCase):
    def test_precedence(self):
        tree=parse(tokenize('print(1 + 2 * 3);'))
        expr=tree.statements[0].value
        self.assertEqual(expr.operator,'+')
        self.assertEqual(expr.right.operator,'*')
    def test_loops(self):
        tree=parse(tokenize('while (x < 2) { x=x+1; } for(i=0;i<2;i=i+1){print(i);}'))
        self.assertIsInstance(tree.statements[0],While)
        node=tree.statements[1]
        self.assertIsInstance(node,For)
        self.assertEqual((node.initializer.name,node.update.name),('i','i'))

if __name__=='__main__': unittest.main()
