// Products functionality
let categories = [];
let products = [];
let selectedCategory = null;

async function loadCategories() {
    try {
        const data = await apiRequest('/categories/');
        categories = data;
        renderCategories();
        populateCategoryFilter();
    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

function populateCategoryFilter() {
    const filter = document.getElementById('categoryFilter');
    filter.innerHTML = '<option value="">All Categories</option>';
    categories.forEach(category => {
        filter.innerHTML += `<option value="${category.id}">${category.name}</option>`;
    });
}

async function loadHomeProducts() {
    try {
        const data = await apiRequest('/clothing/');
        const featuredProducts = data.slice(0, 6); // Show first 6 products
        renderHomeProducts(featuredProducts);
    } catch (error) {
        console.error('Error loading home products:', error);
    }
}

function renderHomeProducts(products) {
    const container = document.getElementById('homeProducts');

    if (products.length === 0) {
        container.innerHTML = '<p>No products available</p>';
        return;
    }

    let html = '<div class="row">';
    products.forEach(product => {
        const imgSrc = product.image_url || `https://picsum.photos/300/300?random=${product.id}`;
        const imageHtml = `<img src="${imgSrc}" alt="${product.name}" class="card-img-top" loading="lazy" onerror="this.src='https://via.placeholder.com/300x300?text=No+Image'; this.nextElementSibling.style.display='block';">`;
        const icon = getProductIcon(product.type);
        const price = product.sale_price ? 
            `<span class="text-decoration-line-through">$${product.original_price.toFixed(2)}</span> <span class="text-danger fw-bold">$${product.sale_price.toFixed(2)}</span>` :
            `<span class="fw-bold">$${product.original_price.toFixed(2)}</span>`;

        html += `
            <div class="col-md-4 mb-4">
                <div class="card h-100">
                    <div class="position-relative">
                        ${imageHtml}
                        <i class="${icon} position-absolute top-50 start-50 translate-middle" style="display: ${product.image_url ? 'none' : 'block'}"></i>
                    </div>
                    <div class="card-body d-flex flex-column">
                        <h5 class="card-title">${product.name}</h5>
                        <p class="card-text text-muted">${product.type}</p>
                        <p class="card-text flex-grow-1">${product.description ? product.description.substring(0, 100) + (product.description.length > 100 ? '...' : '') : ''}</p>
                        <p class="card-text mt-auto">${price}</p>
                        <div class="d-flex gap-2">
                            ${currentUser ? `<button class="btn btn-primary flex-fill" onclick="addToCart(${product.id})">Add to Cart</button>` : `<button class="btn btn-outline-secondary flex-fill" onclick="showSection('login')">Login to Add to Cart</button>`}
                            <button class="btn btn-outline-secondary" onclick="showSection('products')">View Details</button>
                        </div>
                    </div>
                </div>
            </div>
        `;
    });
    html += '</div>';

    container.innerHTML = html;
}

function renderCategories() {
    const categoriesContainer = document.getElementById('categories');

    let html = '<div class="category-card active" onclick="filterByCategory(null)"><div class="category-image"><i class="fas fa-th-large"></i></div><div class="category-name">All</div></div>';

    categories.forEach(category => {
        const imgSrc = category.image_url || `https://picsum.photos/200/200?random=cat${category.id}`;
        const imageHtml = `<img src="${imgSrc}" alt="${category.name}" loading="lazy" onerror="this.src='https://via.placeholder.com/200x200?text=No+Image'; this.nextElementSibling.style.display='block';">`;
        const icon = '<i class="fas fa-tag"></i>';
        html += `
            <div class="category-card" onclick="filterByCategory(${category.id})">
                <div class="category-image">
                    ${imageHtml}
                    ${icon}
                </div>
                <div class="category-name">${category.name}</div>
            </div>
        `;
    });

    categoriesContainer.innerHTML = html;
}

function renderFilteredProducts(filteredProducts) {
    const productsContainer = document.getElementById('products');

    if (filteredProducts.length === 0) {
        productsContainer.innerHTML = '<p>No products found.</p>';
        return;
    }

    let html = '<div class="row">';
    filteredProducts.forEach(product => {
        const imgSrc = product.image_url || `https://picsum.photos/300/300?random=${product.id}`;
        const imageHtml = `<img src="${imgSrc}" alt="${product.name}" class="card-img-top" loading="lazy" onerror="this.src='https://via.placeholder.com/300x300?text=No+Image'; this.nextElementSibling.style.display='block';">`;
        const icon = getProductIcon(product.type);
        const priceHtml = product.sale_price
            ? `<span class="text-decoration-line-through">${formatPrice(product.original_price)}</span>
               <span class="text-danger fw-bold">${formatPrice(product.sale_price)}</span>`
            : `<span class="fw-bold">${formatPrice(product.original_price)}</span>`;

        html += `
            <div class="col-md-4 mb-4">
                <div class="card h-100">
                    <div class="position-relative">
                        ${imageHtml}
                        <i class="${icon} position-absolute top-50 start-50 translate-middle" style="display: ${product.image_url ? 'none' : 'block'}"></i>
                    </div>
                    <div class="card-body d-flex flex-column">
                        <h5 class="card-title">${product.name}</h5>
                        <p class="card-text text-muted">${product.type}</p>
                        <p class="card-text flex-grow-1">${product.description ? product.description.substring(0, 120) + (product.description.length > 120 ? '...' : '') : ''}</p>
                        <p class="card-text mt-auto">${priceHtml}</p>
                        <div class="d-flex gap-2">
                            <button class="btn btn-primary flex-fill" onclick="addToCart(${product.id})">
                                <i class="fas fa-cart-plus"></i> Add to Cart
                            </button>
                            <button class="btn btn-outline-secondary" onclick="recordUserAction(${product.id}, 'favorited')">
                                <i class="fas fa-heart"></i>
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        `;
    });
    html += '</div>';

    productsContainer.innerHTML = html;
}

async function loadProducts(categoryId = null) {
    try {
        let url = '/clothing/';
        if (categoryId !== null) {
            url = `/clothing/category/${categoryId}`;
        }
        const data = await apiRequest(url);
        products = data;
        filterProducts();
    } catch (error) {
        console.error('Error loading products:', error);
    }
}

function filterProducts() {
    const query = document.getElementById('searchInput').value.trim().toLowerCase();
    const categoryId = document.getElementById('categoryFilter').value;
    
    // If search query, use search endpoint
    if (query) {
        loadProductsBySearch(query, categoryId);
        return;
    }
    
    // If category selected, use filter endpoint
    if (categoryId) {
        loadProductsByFilter(categoryId);
        return;
    }
    
    // Otherwise, show all products (already loaded)
    renderFilteredProducts(products);
}

async function loadProductsBySearch(query, categoryId = null) {
    try {
        let data;
        if (categoryId) {
            // Search within category - load all and filter client-side
            data = await apiRequest('/clothing/');
            data = data.filter(product => 
                product.category_id == categoryId &&
                (product.name.toLowerCase().includes(query.toLowerCase()) || 
                 (product.description && product.description.toLowerCase().includes(query.toLowerCase())) ||
                 product.type.toLowerCase().includes(query.toLowerCase()))
            );
        } else {
            // Use search endpoint for broader search
            data = await apiRequest(`/clothing/search/?query=${encodeURIComponent(query)}`);
            // Also include type in client-side filter if needed
            data = data.filter(product => 
                product.name.toLowerCase().includes(query.toLowerCase()) || 
                (product.description && product.description.toLowerCase().includes(query.toLowerCase())) ||
                product.type.toLowerCase().includes(query.toLowerCase())
            );
        }
        renderFilteredProducts(data);
    } catch (error) {
        console.error('Error searching products:', error);
    }
}

async function loadProductsByFilter(categoryId) {
    try {
        const data = await apiRequest(`/clothing/filter/?category_id=${categoryId}`);
        renderFilteredProducts(data);
    } catch (error) {
        console.error('Error filtering products:', error);
    }
}

async function searchProducts() {
    filterProducts();
}

function filterByCategory(categoryId) {
    selectedCategory = categoryId;

    // Update active category card
    document.querySelectorAll('.category-card').forEach(card => card.classList.remove('active'));
    if (categoryId === null) {
        document.querySelector('.category-card').classList.add('active');
        document.getElementById('categoryFilter').value = '';
    } else {
        event.target.closest('.category-card').classList.add('active');
        document.getElementById('categoryFilter').value = categoryId;
    }

    loadProducts(categoryId);
}

async function recordUserAction(productId, action) {
    if (!currentUser) {
        showToast('Please login to interact with products', 'error');
        return;
    }

    try {
        await apiRequest('/choices/', {
            method: 'POST',
            body: JSON.stringify({
                clothing_id: productId,
                action: action
            })
        });

        showToast(`${action} recorded successfully!`);
    } catch (error) {
        // Error already shown by apiRequest
    }
}