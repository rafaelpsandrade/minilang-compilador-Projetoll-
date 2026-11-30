import unittest
from src.parser import parse
from src.lexer import tokenize
from src.ast_nodes import Binary, For, Literal

class AstTests(unittest.TestCase):
    def test_grouping_is_preserved(self):
        expr=parse(tokenize('print((1+2)*3);')).statements[0].value
        self.assertEqual(expr.operator,'*')
        self.assertIsInstance(expr.left,Binary)
        self.assertEqual(expr.left.operator,'+')
    def test_for_keeps_three_clauses(self):
        node=parse(tokenize('for(i=0;i<2;i=i+1){}')).statements[0]
        self.assertIsInstance(node,For)
        self.assertEqual(node.condition.operator,'<')
        self.assertIsInstance(node.initializer.value,Literal)

if __name__=='__main__': unittest.main()
