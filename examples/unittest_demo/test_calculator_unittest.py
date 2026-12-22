import unittest

from examples.unittest_demo.calculator_h import add_numbers, divide_numbers


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.first_number = 10
        self.second_number = 2
        print("Подготовили данные для теста калькулятора")

    def tearDown(self):
        print("Завершили тест калькулятора")

    def test_add_numbers(self):
        actual_result = add_numbers(self.first_number, self.second_number)
        self.assertEqual(actual_result, 12, "Получили неверную сумму")

    def test_add_different_numbers(self):
        test_data = [(0, 0, 0), (-5, 2, -3), (1.5, 2.5, 4.0)]

        for first_number, second_number, expected_result in test_data:
            with self.subTest(first_number=first_number, second_number=second_number):
                actual_result = add_numbers(first_number, second_number)
                self.assertEqual(actual_result, expected_result)

    def test_divide_numbers(self):
        actual_result = divide_numbers(self.first_number, self.second_number)
        self.assertEqual(actual_result, 5, "Получили неверный результат деления")

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide_numbers(self.first_number, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
