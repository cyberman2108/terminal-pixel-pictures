from PIL import Image
import numpy as np

from validator import Validator


class ImageProcessor:
    def __init__(self, image_path: str):
        self.__allowed_extensions = []
        Validator.valiadate_image_path(
            image_path, self.__allowed_extensions
        )
        self.__image = Image.open(image_path)
        
    def get_image_size(self) -> tuple[int, int]:
        return self.__image.size


if __name__ == "__main__":
    example_image_path = "examples/fut_city.jpeg"
    c = ImageProcessor(example_image_path)
    print(c.get_image_size)
    