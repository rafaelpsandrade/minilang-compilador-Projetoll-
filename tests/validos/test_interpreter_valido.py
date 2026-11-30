import unittest
from src.interpreter import run

class InterpreterValidTests(unittest.TestCase):
    def test_example(self):
        out,symbols=run('x=2; print(x+1); if(true){print(x);}else{print(0);}')
        self.assertEqual(out,[3,2]); self.assertEqual(symbols['x'],2)
    def test_while_and_for(self):
        out,_=run('i=0; while(i<2){print(i); i=i+1;} for(j=0;j<2;j=j+1){print(j);}')
        self.assertEqual(out,[0,1,0,1])

if __name__=='__main__': unittest.main()
