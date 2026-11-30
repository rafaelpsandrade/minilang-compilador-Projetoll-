"""Esperado: programas parseiam, mas falham na análise/execução semântica."""
import unittest
from src.interpreter import run, SemanticError

class InterpreterInvalidTests(unittest.TestCase):
    def rejects(self, source, message):
        with self.assertRaisesRegex(SemanticError,message): run(source)
    def test_undefined_variable(self): self.rejects('print(x);','não definida')
    def test_non_boolean_loop_condition(self): self.rejects('while(1){print(1);}','booleana')
    def test_division_by_zero(self): self.rejects('print(3/0);','Divisão por zero')
    def test_undefined_variable_in_for_body(self): self.rejects('for(i=0;i<1;i=i+1){print(z);}','não definida')
    def test_undefined_variable_in_for_condition(self): self.rejects('for(i=0;controle<1;i=i+1){print(i);}','não definida')
    def test_non_boolean_for_condition(self): self.rejects('for(i=0;i;i=i+1){print(i);}','booleana')
    def test_boolean_is_not_integer(self): self.rejects('print(true+1);','esperado inteiro')

if __name__=='__main__': unittest.main()
