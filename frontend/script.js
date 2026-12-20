const productSelect = document.getElementById("product");

async function loadProducts() {

    try {

        const response = await fetch("http://127.0.0.1:5000/products");

        if (!response.ok) {
            throw new Error("Failed to load products");
        }

        const products = await response.json();

        productSelect.innerHTML = '<option value="">Select a product</option>';

        products.forEach(product => {

            const option = document.createElement("option");

            option.value = product.product_name;

            option.textContent =
                product.product_name + " - " + product.brand;

            productSelect.appendChild(option);

        });

    } catch (error) {

        productSelect.innerHTML =
            '<option value="">Unable to load products</option>';

        console.error("Product loading error:", error);

    }

}

loadProducts();
const analyzeBtn = document.getElementById("analyzeBtn");

analyzeBtn.addEventListener("click", async function () {

    const review = document.getElementById("review").value.trim();
    const rating = document.getElementById("rating").value;
    const product = document.getElementById("product").value;

    const result = document.getElementById("result");
    const sentiment = document.getElementById("sentiment");
    const message = document.getElementById("message");
    if (product === "") {
        alert("Please select a cosmetic product.");
        return;
    }
    if (review === "") {
        alert("Please enter your product review.");
        return;
    }

    if (rating === "") {
        alert("Please select a product rating.");
        return;
    }

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analyzing...";

    try {

        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                product: product,
                review: review,
                rating: Number(rating)
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        result.style.display = "block";
        sentiment.textContent = "Predicted Sentiment: " + data.predicted_sentiment;
        message.textContent = data.message;

        result.style.backgroundColor =
            data.predicted_sentiment === "positive" ? "#e3f8e8" : "#ffe5e5";

    } catch (error) {

        result.style.display = "block";
        sentiment.textContent = "Error";
        message.textContent = error.message;
        result.style.backgroundColor = "#ffe5e5";

    } finally {

        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Analyze Sentiment";

    }

});
