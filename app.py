from flask import Flask, render_template, request
import joblib
import os
import uuid
from werkzeug.utils import secure_filename
from product_analysis import analyze_product

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "static/uploads"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

model = joblib.load("model/fake_review_model.pkl")

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    review = request.form.get("review", "").strip()

    if not review:
        return render_template(
            "result.html",
            prediction="Please enter a review",
            review=""
        )

    result = model.predict([review])[0]

    prediction = (
        "Fake Review" if result == 1
        else "Genuine Review"
    )

    return render_template(
        "result.html",
        prediction=prediction,
        review=review
    )


@app.route("/analyze-product", methods=["POST"])
def analyze_product_route():

    file = request.files.get("product_image")

    category = request.form.get("category", "").strip()
    brand = request.form.get("brand", "").strip()
    product = request.form.get("product", "").strip()
    barcode = request.form.get("barcode", "").strip()

    if not file or file.filename == "":
        return "Please capture or upload a product image", 400

    if not allowed_file(file.filename):
        return "Upload PNG, JPG, JPEG or WEBP only", 400

    filename = secure_filename(file.filename)
    extension = filename.rsplit(".", 1)[1].lower()

    unique_name = f"{uuid.uuid4().hex}.{extension}"

    image_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        unique_name
    )

    file.save(image_path)

    result = analyze_product(image_path)

    return render_template(
        "product_result.html",
        result=result,
        image_url="/" + image_path.replace("\\", "/"),
        category=category or "Not provided",
        brand=brand or "Not provided",
        product=product or "Not provided",
        barcode=barcode or "Not provided"
    )


@app.errorhandler(413)
def file_too_large(error):
    return "Image is too large. Maximum size is 5 MB.", 413


if __name__ == "__main__":
    app.run(debug=True)
