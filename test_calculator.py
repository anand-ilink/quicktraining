import unittest
from unittest.mock import patch
from io import StringIO
import sys

# Import the calculator functions
from main import add, subtract, multiply, divide


class TestCalculatorFunctions(unittest.TestCase):
    """Test individual calculator functions"""
    
    # Addition tests
    def test_add_positive_numbers(self):
        """Test addition of positive numbers"""
        self.assertEqual(add(5, 3), 8)
    
    def test_add_negative_numbers(self):
        """Test addition of negative numbers"""
        self.assertEqual(add(-5, -3), -8)
    
    def test_add_mixed_numbers(self):
        """Test addition of positive and negative numbers"""
        self.assertEqual(add(10, -5), 5)
    
    def test_add_with_zero(self):
        """Test addition with zero"""
        self.assertEqual(add(5, 0), 5)
        self.assertEqual(add(0, 5), 5)
        self.assertEqual(add(0, 0), 0)
    
    def test_add_floats(self):
        """Test addition of floating point numbers"""
        self.assertAlmostEqual(add(1.5, 2.3), 3.8, places=5)
    
    # Subtraction tests
    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers"""
        self.assertEqual(subtract(10, 5), 5)
    
    def test_subtract_negative_numbers(self):
        """Test subtraction of negative numbers"""
        self.assertEqual(subtract(-10, -5), -5)
    
    def test_subtract_mixed_numbers(self):
        """Test subtraction with positive and negative numbers"""
        self.assertEqual(subtract(10, -5), 15)
        self.assertEqual(subtract(-10, 5), -15)
    
    def test_subtract_with_zero(self):
        """Test subtraction with zero"""
        self.assertEqual(subtract(5, 0), 5)
        self.assertEqual(subtract(0, 5), -5)
        self.assertEqual(subtract(0, 0), 0)
    
    def test_subtract_floats(self):
        """Test subtraction of floating point numbers"""
        self.assertAlmostEqual(subtract(5.5, 2.3), 3.2, places=5)
    
    # Multiplication tests
    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers"""
        self.assertEqual(multiply(5, 3), 15)
    
    def test_multiply_negative_numbers(self):
        """Test multiplication of negative numbers"""
        self.assertEqual(multiply(-5, -3), 15)
    
    def test_multiply_mixed_numbers(self):
        """Test multiplication with positive and negative numbers"""
        self.assertEqual(multiply(-5, 3), -15)
        self.assertEqual(multiply(5, -3), -15)
    
    def test_multiply_with_zero(self):
        """Test multiplication by zero"""
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 5), 0)
        self.assertEqual(multiply(0, 0), 0)
    
    def test_multiply_by_one(self):
        """Test multiplication by one"""
        self.assertEqual(multiply(5, 1), 5)
        self.assertEqual(multiply(1, 5), 5)
    
    def test_multiply_floats(self):
        """Test multiplication of floating point numbers"""
        self.assertAlmostEqual(multiply(2.5, 4.0), 10.0, places=5)
    
    # Division tests
    def test_divide_positive_numbers(self):
        """Test division of positive numbers"""
        self.assertEqual(divide(10, 2), 5)
    
    def test_divide_negative_numbers(self):
        """Test division of negative numbers"""
        self.assertEqual(divide(-10, -2), 5)
    
    def test_divide_mixed_numbers(self):
        """Test division with positive and negative numbers"""
        self.assertEqual(divide(-10, 2), -5)
        self.assertEqual(divide(10, -2), -5)
    
    def test_divide_by_zero(self):
        """Test division by zero - should return error message"""
        result = divide(10, 0)
        self.assertEqual(result, "Error! Division by zero.")
    
    def test_divide_zero_by_number(self):
        """Test zero divided by a number"""
        self.assertEqual(divide(0, 5), 0)
    
    def test_divide_floats(self):
        """Test division of floating point numbers"""
        self.assertAlmostEqual(divide(7.5, 2.5), 3.0, places=5)
    
    def test_divide_fractional_result(self):
        """Test division resulting in a fraction"""
        self.assertAlmostEqual(divide(10, 3), 3.333333, places=5)
    
    def test_divide_result_less_than_one(self):
        """Test division resulting in value less than 1"""
        self.assertAlmostEqual(divide(1, 2), 0.5, places=5)
    
    # Edge cases
    def test_very_large_numbers(self):
        """Test operations with very large numbers"""
        self.assertEqual(add(1000000, 2000000), 3000000)
        self.assertEqual(multiply(1000000, 2), 2000000)
    
    def test_very_small_numbers(self):
        """Test operations with very small numbers"""
        self.assertAlmostEqual(add(0.0001, 0.0002), 0.0003, places=5)
    
    def test_scientific_notation(self):
        """Test operations with scientific notation numbers"""
        self.assertEqual(add(1e5, 2e5), 3e5)


class TestCalculatorIntegration(unittest.TestCase):
    """Integration tests for the calculator function"""
    
    @patch('builtins.input')
    def test_valid_addition_input(self, mock_input):
        """Test valid addition through calculator function"""
        mock_input.side_effect = ['1', '5', '3', '0']  # choice, num1, num2, then exit choice
        
        from main import calculator
        with patch('sys.stdout', new=StringIO()) as fake_out:
            calculator()
            output = fake_out.getvalue()
            self.assertIn("5.0 + 3.0 = 8.0", output)
    
    @patch('builtins.input')
    def test_valid_subtraction_input(self, mock_input):
        """Test valid subtraction through calculator function"""
        mock_input.side_effect = ['2', '10', '3', '0']
        
        from main import calculator
        with patch('sys.stdout', new=StringIO()) as fake_out:
            calculator()
            output = fake_out.getvalue()
            self.assertIn("10.0 - 3.0 = 7.0", output)
    
    @patch('builtins.input')
    def test_valid_multiplication_input(self, mock_input):
        """Test valid multiplication through calculator function"""
        mock_input.side_effect = ['3', '4', '5', '0']
        
        from main import calculator
        with patch('sys.stdout', new=StringIO()) as fake_out:
            calculator()
            output = fake_out.getvalue()
            self.assertIn("4.0 * 5.0 = 20.0", output)
    
    @patch('builtins.input')
    def test_valid_division_input(self, mock_input):
        """Test valid division through calculator function"""
        mock_input.side_effect = ['4', '20', '5', '0']
        
        from main import calculator
        with patch('sys.stdout', new=StringIO()) as fake_out:
            calculator()
            output = fake_out.getvalue()
            self.assertIn("20.0 / 5.0 = 4.0", output)
    
    @patch('builtins.input')
    def test_division_by_zero_input(self, mock_input):
        """Test division by zero through calculator function"""
        mock_input.side_effect = ['4', '10', '0', '0']
        
        from main import calculator
        with patch('sys.stdout', new=StringIO()) as fake_out:
            calculator()
            output = fake_out.getvalue()
            self.assertIn("Error! Division by zero.", output)
    
    @patch('builtins.input')
    def test_invalid_choice_input(self, mock_input):
        """Test invalid operation choice"""
        mock_input.side_effect = ['5', '0']  # Invalid choice, then exit
        
        from main import calculator
        with patch('sys.stdout', new=StringIO()) as fake_out:
            calculator()
            output = fake_out.getvalue()
            self.assertIn("Invalid input", output)
    
    @patch('builtins.input')
    def test_invalid_choice_letter(self, mock_input):
        """Test invalid choice with letter"""
        mock_input.side_effect = ['a', '0']
        
        from main import calculator
        with patch('sys.stdout', new=StringIO()) as fake_out:
            calculator()
            output = fake_out.getvalue()
            self.assertIn("Invalid input", output)
    
    @patch('builtins.input')
    def test_invalid_number_input(self, mock_input):
        """Test invalid number input"""
        mock_input.side_effect = ['1', 'abc', '0']
        
        from main import calculator
        with self.assertRaises(ValueError):
            calculator()


if __name__ == '__main__':
    unittest.main()
