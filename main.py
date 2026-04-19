from PIL import Image
import numpy as np

class ConsolePixelPicture:
    def __init__ (
            self,
            image_path: str,
            pixels_per_side: str | tuple[int, int] | list[int, int]
            pixel_symbol: str = "#"
    ):
        Validator.validate_pixel_symbol(pixel_symbol)
        

if __name__ == "__main__":
    # add an example image to folder examples (example.py, images)
    c = ConsolePixelPicture("d")