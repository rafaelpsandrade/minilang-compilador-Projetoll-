import unittest
from src.interpreter import run

class LoopBoundaryTests(unittest.TestCase):
    def test_zero_iterations(self): self.assertEqual(run('while(false){print(1);} for(i=0; false; i=i+1){print(i);}')[0],[])
    def test_one_iteration(self): self.assertEqual(run('i=0; while(i<1){print(i);i=i+1;}')[0],[0])
    def test_n_iterations(self): self.assertEqual(run('for(i=0;i<5;i=i+1){print(i);}')[0],[0,1,2,3,4])
    def test_update_changes_control(self): self.assertEqual(run('for(i=1;i<=3;i=i+1){print(i);}')[0],[1,2,3])

if __name__=='__main__': unittest.main()
