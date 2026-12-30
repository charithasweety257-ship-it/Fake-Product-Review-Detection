import os
from PIL import Image, UnidentifiedImageError


def analyze_product_image(image_path):

    if not os.path.exists(image_path):
        return {
            "status": "Error",
            "message": "Image not found"
        }

    try:
        with Image.open(image_path) as image:
            image.verify()

        with Image.open(image_path) as image:

            width, height = image.size
            image_format = image.format

            if width <= 0 or height <= 0:
                raise ValueError("Invalid image dimensions")

            return {
                "status": "Success",
                "message": "Image uploaded and validated successfully",
                "width": width,
                "height": height,
                "size": os.path.getsize(image_path),
                "format": image_format
            }

    except (UnidentifiedImageError, OSError, ValueError) as error:
        return {
            "status": "Error",
            "message": str(error)
        }

    except Exception as error:
        return {
            "status": "Error",
            "message": str(error)
        }


if __name__ == "__main__":
    print("Product Image Detection Module Ready")