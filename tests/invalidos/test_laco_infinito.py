"""Esperado: limite de iterações interrompe laço infinito em 3 passagens."""
import unittest
from src.interpreter import run, SemanticError

class InfiniteLoopGuardTests(unittest.TestCase):
    def test_guard(self):
        with self.assertRaisesRegex(SemanticError,'Limite de 3 iterações'):
            run('while(true){print(1);}',max_loop_iterations=3)

if __name__=='__main__': unittest.main()
