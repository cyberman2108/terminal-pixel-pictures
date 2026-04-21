# validator.py 
import os


class Validator:

    @staticmethod
    def validate_pixels_symbol(
            pixel_symbol: str
     ) -> None:
        if not isinstance(pixel_symbol, str):
            raise TypeError(
                "Pixel symbol must be str"
            )
        if len(pixel_symbol) != 1:
            raise ValueError(
                "pixel_symbol must have 1 symbol"
            )

    @staticmethod    
    def validate_image_path(
            self,
            image_path: str,
            allwed_extensions: tuple[str] | list[str]
    ) -> None:
        pass
#        if not isinstance(image_path, str):
#        if len(image_path) <= 3:
#            raise ValueError(
#                "Image path must have length > 3"
#           )
#        if not os.path.exists(image_path):
#           raise FileNotFoundError(
#               "Image is not exists"
#           )
#        image_extension = os.splittext(image_path)[-1]
#        if not image_extension in allowed_extensions:
#           raise TypeError(
#               f"Incorrect image extension {image_extension}. Support is only {allowed_image_extensions}"
#           )
#        
        # validate path type, existing and valid extension (by pathlib)
 

# TODO: вынести image_path type_hint в custom_types


class ImagePathError(Exception):
    pass

class ExtensionError(Exception):
    pass


# DESCRIPTION:
    #class ImagePathValidator:
        #init (img_path, allowed_exts)
        #validate:
            #validate by all params
        #_valdate_path_type:
            #validate path type, length
        #_validate_extension
        #_check_for_existing
        #_check_for_reading_permission

class ImagePathValidator:
    def __init__(self, image_path: str, allowed_extensions: str):
        self.__path = image_path
        self.__allowed_extensions = allowed_extensions
        self._validate_extenstions()
        self.validate()
    
    def validate(self) -> None:
        self._validate_path_type()
        self._check_for_existing()
        
    def _validate_extenstions(self):
        if not isinstance(self.__allowed_extensions, (tuple, list)):
            raise TypeError(
                "Image extensions must be tuple ot list"
            )
        if not self.__allowed_extensions:
            raise ValueError(
                "Image extensions must have length > 0"
            )
        #if len(self.__allowed_extensions) == 1 and isinstance(self.__allowed_extensions, tuple):
        for ext in self.__allowed_extensions:
            if not isinstance(ext, str):
                raise ExtensionError(
                    f"Incorrect type of  image extension: {ext}, must be str"
                )
            if len(ext) <= 2:
                raise ExtensionError(
                    f"Extension must have length > 3, not {len(ext)}"
                )
         
            
    
    def _validate_path_type(self) -> None:
        if not isinstance(self.__path, str):
            raise TypeError(
                "Incorrect type of image_path, must be str"
            )
        min_extension_length = len(min(self.__allowed_extensions))
        if len(self.__path) <= min_extension_length + 1:
            raise ImagePathError(
                "Image path is very short"
            )

    def _check_for_existing(self) -> None:
        if not os.path.exists(self.__path):
            raise FileNotFoundError(
                "Image path is not found"
            )

