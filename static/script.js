document.addEventListener("DOMContentLoaded", function () {

    const reviewBox = document.querySelector("textarea");

    if (reviewBox) {
        reviewBox.addEventListener("input", function () {
            console.log("Review entered:", reviewBox.value);
        });
    }

});