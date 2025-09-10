import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def Calculator(self):
        pass
    def add(self, a: float, b: float) -> float:
            self.result = a + b
            return self.result
    def subtract(self, a: float, b: float) -> float:
            self.result = a - b
            return self.result
    def multiply(self, a: float, b: float) -> float:
            self.result = a * b
            return self.result
    def divide(self, a: float, b: float) -> float:
            if b == 0:
                raise ValueError("Cannot divide by zero")
            self.result = a / b
            return self.result
    def getResult(self) -> float:
            return self.result
    def clear(self) -> None:
            self.result = 0.0
class CalculatorUI:
    def __init__(self, calculator: Calculator=None):
        self.calculator = calculator if calculator else Calculator()
    def CalculatorUI(self):
        pass
    def start(self) -> None:
            print("=== Welcome to Calculator ===")
            while True:
                try:
                    self.showMenu()
                    choice = input("Enter your choice (1-6): ").strip()
                    if choice == '6':
                        print("Thank you for using Calculator!")
                        break
                    elif choice == '5':
                        self.calculator.clear()
                        print("Calculator cleared!")
                    elif choice in ['1', '2', '3', '4']:
                        self.performCalculation(choice)
                    else:
                        print("Invalid choice! Please enter 1-6.")
                except KeyboardInterrupt:
                    print("\nGoodbye!")
                    break
                except Exception as e:
                    print(f"Error: {e}")
    def showMenu(self) -> None:
            print("\n--- Calculator Menu ---")
            print("1. Addition (+)")
            print("2. Subtraction (-)")
            print("3. Multiplication (*)")
            print("4. Division (/)")
            print("5. Clear")
            print("6. Exit")
            print(f"Current result: {self.calculator.getResult()}")
    def getNumberInput(self, prompt: str) -> float:
            while True:
                try:
                    value = float(input(prompt))
                    return value
                except ValueError:
                    print("Please enter a valid number!")
    def performCalculation(self, choice: str) -> None:
            num1 = self.getNumberInput("Enter first number: ")
            num2 = self.getNumberInput("Enter second number: ")
            if choice == '1':
                result = self.calculator.add(num1, num2)
                print(f"{num1} + {num2} = {result}")
            elif choice == '2':
                result = self.calculator.subtract(num1, num2)
                print(f"{num1} - {num2} = {result}")
            elif choice == '3':
                result = self.calculator.multiply(num1, num2)
                print(f"{num1} * {num2} = {result}")
            elif choice == '4':
                try:
                    result = self.calculator.divide(num1, num2)
                    print(f"{num1} / {num2} = {result}")
                except ValueError as e:
                    print(f"Error: {e}")

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        result = self.calculator.add(12.34, 56.78)
        self.assertEqual(result, 69.12)
        self.assertEqual(self.calculator.getResult(), 69.12)

    def test_add_negative_floats(self):
        result = self.calculator.add(-12.34, -56.78)
        self.assertEqual(result, -69.12)
        self.assertEqual(self.calculator.getResult(), -69.12)

    def test_subtract_positive_floats(self):
        result = self.calculator.subtract(10.5, 5.25)
        self.assertEqual(result, 5.25)
        self.assertEqual(self.calculator.getResult(), 5.25)

    def test_subtract_negative_from_positive(self):
        result = self.calculator.subtract(5.0, -2.5)
        self.assertEqual(result, 7.5)
        self.assertEqual(self.calculator.getResult(), 7.5)

    def test_multiply_positive_floats(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative(self):
        result = self.calculator.multiply(3.0, -2.0)
        self.assertEqual(result, -6.0)
        self.assertEqual(self.calculator.getResult(), -6.0)

    def test_divide_positive_floats(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_floats(self):
        result = self.calculator.divide(-10.0, -2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_addition_then_clear_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "=== Welcome to Calculator ===\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Please enter a valid number!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Please enter a valid number!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): 10.0 + 5.0 = 15.0\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 15.0\n" \
                          "Enter your choice (1-6): Calculator cleared!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Thank you for using Calculator!\n"

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_by_zero_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "=== Welcome to Calculator ===\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Please enter a valid number!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Error: Cannot divide by zero\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Thank you for using Calculator!\n"

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "=== Welcome to Calculator ===\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Invalid choice! Please enter 1-6.\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Thank you for using Calculator!\n"

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtraction_then_clear_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "=== Welcome to Calculator ===\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Please enter a valid number!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): 10.0 - 5.0 = 5.0\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 5.0\n" \
                          "Enter your choice (1-6): Calculator cleared!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Thank you for using Calculator!\n"

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiplication_then_clear_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "=== Welcome to Calculator ===\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Please enter a valid number!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): 10.0 * 5.0 = 50.0\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 50.0\n" \
                          "Enter your choice (1-6): Calculator cleared!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Thank you for using Calculator!\n"

    @patch('builtins.input', side_effect=['4', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_then_clear_then_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "=== Welcome to Calculator ===\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Please enter a valid number!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): 10.0 / 5.0 = 2.0\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 2.0\n" \
                          "Enter your choice (1-6): Calculator cleared!\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Thank you for using Calculator!\n"

    @patch('builtins.input', side_effect=['a', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_get_number_input_invalid_input(self, mock_stdout, mock_input):
        with patch('builtins.input', side_effect=['a', '5.0']):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 5.0)

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "=== Welcome to Calculator ===\n" \
                          "\n--- Calculator Menu ---\n" \
                          "1. Addition (+)\n" \
                          "2. Subtraction (-)\n" \
                          "3. Multiplication (*)\n" \
                          "4. Division (/)\n" \
                          "5. Clear\n" \
                          "6. Exit\n" \
                          "Current result: 0.0\n" \
                          "Enter your choice (1-6): Thank you for using Calculator!\n"

if __name__ == '__main__':
    unittest.main()