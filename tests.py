import unittest
from validator import Validator, ImagePathValidator


class TestValidator(unittest.TestCase):
    def test_pixel_symbols_validator(self):
        print("\ntest pixel symbols validator output:")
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
    
    def test_image_path_validator(self):
        print("test image path validator output:")
        test_cases = {
            #(path: str, allowed_exts: tuple[str]): expected: bool
            ("examples/fut_city.jpeg", ("jpeg", )): True,
            ("fut_city.jpeg", ("jpeg", )): False,
            ((), ()): False,
            ("", ("txt", )): False,
            
            
        }
        for test_input, expected in test_cases.items():
            test_path, allowed_extensions = test_input

            try:
                ImagePathValidator(test_path ,allowed_extensions)
                is_valid  = True
                error_message = ""

            except Exception as e:
                is_valid = False
                error_message = str(e)
                print(error_message)

            self.assertEqual(is_valid, expected, error_message)


#class TestImagePathValidator(unittest.TestCase):
    

if __name__ == "__main__":
    unittest.main()