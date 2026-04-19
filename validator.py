# validaytor.py 

class Validator:

    @staticmethod
    def validate_pixels_symbol(pixel_symbol: str) -> None:
        if not isinstance(pixel_symbol, str):
            raise TypeError(
                "Pixel symbol must be str"
            )
        if len(pixel_symbol) != 1:
            raise ValueError(
                "pixel_symbol must have 1 symbol"
            )
            