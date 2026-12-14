
async function loadJSON(path) {
    const response = await fetch(path);

    if (!response.ok) {
        throw new Error(`Could not load ${path}`);
    }

    return response.json();
}

function createProductCard(product, visualType) {
    const visual = visualType === "cold-brew"
        ? `
            <div class="product-visual cold-brew-art">
                <div class="bottle">
                    <div class="bottle-cap"></div>
                    <div class="bottle-neck"></div>
                    <div class="bottle-body">
                        <span class="bottle-brand">DAILY BREW</span>
                        <span class="bottle-name">COLD<br>BREW</span>
                        <span class="bottle-size">200 ML</span>
                    </div>
                </div>
            </div>
        `
        : `
            <div class="product-visual beans-art">
                <div class="coffee-bag">
                    <span class="bag-brand">DAILY BREW</span>
                    <span class="bag-name">PREMIUM<br>COFFEE</span>
                    <span class="bag-beans">☕</span>
                    <span class="bag-size">250 G</span>
                </div>
            </div>
        `;

    return `
        <article class="product-card">
            ${visual}

            <div class="product-info">
                <h3>${product.name}</h3>
                <p>${product.subtitle}</p>
                <p><strong>Pack Size:</strong> ${product.size}</p>

                <p class="price">
                    ${product.currency}${product.price}
                    <del>${product.currency}${product.mrp}</del>
                </p>

                <h4>Benefits</h4>
                <ul>
                    ${product.benefits.map(item => `<li>${item}</li>`).join("")}
                </ul>

                <h4>Ingredients</h4>
                <p>${product.ingredients.join(", ")}</p>

                <h4>Serving Instructions</h4>
                <p>${product.serving}</p>
            </div>
        </article>
    `;
}

function displayFAQs(products) {
    const allFAQs = products.flatMap(product =>
        product.faqs.map(faq => ({
            ...faq,
            productName: product.name
        }))
    );

    document.getElementById("all-faqs").innerHTML =
        allFAQs.map(faq => `
            <details class="faq-item">
                <summary>${faq.question}</summary>
                <small>About: ${faq.productName}</small>
                <p>${faq.answer}</p>
            </details>
        `).join("");
}

function displayReviews(products) {
    const allReviews = products.flatMap(product =>
        product.reviews.map(review => ({
            ...review,
            productName: product.name
        }))
    );

    document.getElementById("all-reviews").innerHTML =
        allReviews.map(review => `
            <article class="review">
                <strong>${review.name}</strong>
                <small>Review for: ${review.productName}</small>
                <p class="stars">
                    ${"★".repeat(review.rating)}${"☆".repeat(5 - review.rating)}
                </p>
                <p>${review.comment}</p>
            </article>
        `).join("");
}

async function loadProducts() {
    try {
        const products = await Promise.all([
            loadJSON("data/product1.json"),
            loadJSON("data/product2.json")
        ]);

        const container = document.getElementById("products-container");

        container.innerHTML = products.map((product, index) =>
            createProductCard(
                product,
                index === 0 ? "cold-brew" : "beans"
            )
        ).join("");

        displayFAQs(products);
        displayReviews(products);

    } catch (error) {
        console.error("Product loading error:", error);
        document.getElementById("products-container").textContent =
            "Unable to load products.";
    }
}

async function loadOffer() {
    try {
        const offer = await loadJSON("data/offer.json");

        const now = new Date();
        const start = new Date(offer.startDate);
        const end = new Date(offer.endDate);

        const banner = document.getElementById("offer-banner");

        if (offer.enabled && now >= start && now <= end) {
            document.getElementById("offer-title").textContent = offer.title;
            document.getElementById("offer-message").textContent = offer.message;
            document.getElementById("offer-discount").textContent = offer.discountText;
            banner.hidden = false;
        } else {
            banner.hidden = true;
        }

    } catch (error) {
        console.error("Offer loading error:", error);
    }
}

loadProducts();
loadOffer();
