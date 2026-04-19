import unittest
from validator import Validator


class TestValidator(unittest.TestCase):
    def test_pixel_symbols_validator(self):
        test_cases = {
            "#": True, "": False, "ret": False, "long input": False,
            (2): False, 1: False, 'a': True ,'1': True, '!': True, '': False,
            'ab': False,'abc': False, 1: False, None: False, True: False,
            ' ': True
         }
        for test_symbol, expected in test_cases.items():
                try:
                    Validator.validate_pixels_symbol(test_symbol)
                    result =True
                    error_message = ""
                except Exception as e:
                    result = False
                    error_message = str(e)
                    print(f"{e} - '{test_symbol}'")
                self.assertEqual(expected, result, error_message)
                


if __name__ == "__main__":
    unittest.main()