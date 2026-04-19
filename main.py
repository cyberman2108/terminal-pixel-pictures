from PIL import Image
import numpy as np

class ConsolePixelPicture:
    def __init__(
            self,
            image_path: str,
            pixels_per_side: str | tuple[int, int] | list[int, int]
            pixel_symbol: str = "#"
    ):
        Validator.validate_pixel_symbol(pixel_symbol)
        

class Vaidator:

    @staticmethod
    def validate_pixels_symbol(self, pixel_symbol: str) -> None:
        if not isinstance(pixel_symbol, str):
            raise TypeError(
                "Pixel symbol must be str"
            )
        if len(pixel_symbol) != 1:
            raise ValueError(
                "pixel_symbol must have 1 symbol"
            )
        