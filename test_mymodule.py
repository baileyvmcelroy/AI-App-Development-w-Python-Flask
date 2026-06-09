import unittest

from mymodule import square, double

class TestSquare(unittest.TestCase): 

    def test1(self): 
        self.assertEqual(square(2), 4) # test when 2 is given as input the output is 4.
        self.assertEqual(square(3.0), 9.0)  # test when 3.0 is given as input the output is 9.0.
        self.assertNotEqual(square(-3), -9)  # test when -3 is given as input the output is not -9.

class TestDouble(unittest.TestCase): 

    def test1(self): 
        self.assertEqual(double(2), 4) # test when 2 is given as input the output is 4.
        self.assertEqual(double(-3.1), -6.2) # test when -3.1 is given as input the output is -6.2
        self.assertEqual(double(0), 0) # test when 0 is given as input the output is 0.
        
unittest.main()

class TestAddFunction(unittest.TestCase):

    def test_add_integers(self):
        self.assertEqual(square(2,4),6)
    
    def test_add_zeros(self):
        self.assertEqual(add(0, 0), 0)
    
    def test_add_floats(self):
        self.assertAlmostEqual(add(2.3, 3.6), 5.9, places=7)
    
    def test_add_strings(self):
        self.assertEqual(add('hello', 'world'), 'helloworld')
    
    def test_add_floats_with_trailing_zeros(self):
        self.assertAlmostEqual(add(2.3000, 4.300), 6.6, places=7)
    
    def test_add_negative_numbers_not_zero(self):
        self.assertNotEqual(add(-2, -2), 0)

if __name__ == '__main__':
    unittest.main()