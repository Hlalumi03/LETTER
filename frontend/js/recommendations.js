// Recommendations functionality
let recommendations = [];

async function loadRecommendations() {
    if (!currentUser) {
        showToast('Please login to see recommendations', 'error');
        return;
    }

    try {
        const data = await apiRequest('/recommendations/');
        recommendations = data;
        renderRecommendations();
    } catch (error) {
        console.error('Error loading recommendations:', error);
    }
}

function renderRecommendations() {
    const recommendationsContainer = document.getElementById('recommendationsList');

    if (recommendations.length === 0) {
        recommendationsContainer.innerHTML = '<p>No recommendations available yet. Start browsing to get personalized suggestions!</p>';
        return;
    }

    let html = '<h3>Recommended for You</h3><div class="products-grid">';

    recommendations.forEach(product => {
        const price = product.sale_price || product.original_price;
        const discount = product.sale_price ? Math.round((1 - product.sale_price / product.original_price) * 100) : 0;

        html += `
            <div class="product-card">
                <div class="product-image">
                    <img src="${product.image_url || '/static/images/placeholder.jpg'}" alt="${product.name}" loading="lazy" onerror="this.src='/static/images/placeholder.jpg'">
                    ${discount > 0 ? `<div class="discount-badge">${discount}% OFF</div>` : ''}
                </div>
                <div class="product-info">
                    <h3 class="product-name">${product.name}</h3>
                    <p class="product-description">${product.description || 'No description available'}</p>
                    <div class="product-price">
                        ${product.sale_price ? `<span class="original-price">${formatPrice(product.original_price)}</span>` : ''}
                        <span class="current-price">${formatPrice(price)}</span>
                    </div>
                    <div class="product-category">${product.category.name}</div>
                    <div class="product-rating">
                        <span class="stars">${renderStars(product.average_rating || 0)}</span>
                        <span class="rating-count">(${product.review_count || 0})</span>
                    </div>
                    <div class="product-actions">
                        <button class="btn btn-primary" onclick="addToCart(${product.id})">
                            <i class="fas fa-cart-plus"></i> Add to Cart
                        </button>
                        <button class="btn btn-secondary" onclick="viewProductDetails(${product.id})">
                            <i class="fas fa-eye"></i> View Details
                        </button>
                    </div>
                </div>
            </div>
        `;
    });

    html += '</div>';
    recommendationsContainer.innerHTML = html;
}

function renderStars(rating) {
    const fullStars = Math.floor(rating);
    const hasHalfStar = rating % 1 >= 0.5;
    const emptyStars = 5 - fullStars - (hasHalfStar ? 1 : 0);

    let stars = '';
    for (let i = 0; i < fullStars; i++) {
        stars += '<i class="fas fa-star"></i>';
    }
    if (hasHalfStar) {
        stars += '<i class="fas fa-star-half-alt"></i>';
    }
    for (let i = 0; i < emptyStars; i++) {
        stars += '<i class="far fa-star"></i>';
    }
    return stars;
}

async function viewProductDetails(productId) {
    try {
        const data = await apiRequest(`/clothing/${productId}`);
        showProductModal(data);
    } catch (error) {
        console.error('Error loading product details:', error);
    }
}

function showProductModal(product) {
    const modal = document.getElementById('productModal');
    const modalContent = modal.querySelector('.modal-content');

    const price = product.sale_price || product.original_price;
    const discount = product.sale_price ? Math.round((1 - product.sale_price / product.original_price) * 100) : 0;

    modalContent.innerHTML = `
        <div class="product-detail">
            <div class="product-detail-image">
                <img src="${product.image_url || '/static/images/placeholder.jpg'}" alt="${product.name}" loading="lazy" onerror="this.src='/static/images/placeholder.jpg'">
                ${discount > 0 ? `<div class="discount-badge">${discount}% OFF</div>` : ''}
            </div>
            <div class="product-detail-info">
                <h2>${product.name}</h2>
                <p class="product-description">${product.description || 'No description available'}</p>
                <div class="product-price">
                    ${product.sale_price ? `<span class="original-price">${formatPrice(product.original_price)}</span>` : ''}
                    <span class="current-price">${formatPrice(price)}</span>
                </div>
                <div class="product-category">Category: ${product.category.name}</div>
                <div class="product-rating">
                    <span class="stars">${renderStars(product.average_rating || 0)}</span>
                    <span class="rating-count">(${product.review_count || 0} reviews)</span>
                </div>
                <div class="product-stock">Stock: ${product.stock_quantity}</div>
                <div class="product-actions">
                    <button class="btn btn-primary" onclick="addToCart(${product.id}); closeModal()" ${product.stock_quantity <= 0 ? 'disabled' : ''}>
                        <i class="fas fa-cart-plus"></i> ${product.stock_quantity <= 0 ? 'Out of Stock' : 'Add to Cart'}
                    </button>
                </div>
            </div>
        </div>
    `;

    modal.style.display = 'block';
}