from image_detection import analyze_product_image


def analyze_product(image_path):

    result = analyze_product_image(image_path)

    if result["status"] != "Success":
        return {
            "status": "Error",
            "image_width": 0,
            "image_height": 0,
            "image_size": 0,
            "authenticity": "Not Available",
            "condition": "Not Available",
            "message": result.get(
                "message", "Image analysis failed"
            )
        }

    return {
        "status": "Success",

        "image_width": result["width"],
        "image_height": result["height"],
        "image_size": result["size"],

        "image_format": result["format"],

        "authenticity": "Needs Verification",

        "condition": "Needs Inspection",

        "message": (
            "Image validated successfully. "
            "A trained product authenticity AI model "
            "and verified reference data are required "
            "to classify genuine and counterfeit products. "
            "Physical product condition requires inspection."
        )
    }


if __name__ == "__main__":
    print("Product Analysis Module Ready")