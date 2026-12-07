// Cart functionality
let cartItems = [];

async function addToCart(productId) {
    if (!currentUser) {
        showToast('Please login to add items to cart', 'error');
        return;
    }

    try {
        const data = await apiRequest('/cart/', {
            method: 'POST',
            body: JSON.stringify({
                clothing_id: productId,
                quantity: 1
            })
        });

        showToast('Item added to cart!');
        updateCartCount();
        loadCart();

        // Record purchase intent
        recordUserAction(productId, 'added_to_cart');

    } catch (error) {
        // Error already shown by apiRequest
    }
}

async function loadCart() {
    if (!currentUser) return;

    try {
        const data = await apiRequest('/cart/');
        cartItems = data;
        renderCart();
        updateCartCount();
    } catch (error) {
        console.error('Error loading cart:', error);
    }
}

function renderCart() {
    const cartContainer = document.getElementById('cartItems');
    const cartTotal = document.getElementById('cartTotal');

    if (cartItems.length === 0) {
        cartContainer.innerHTML = '<p>Your cart is empty.</p>';
        cartTotal.innerHTML = '';
        return;
    }

    let html = '';
    let total = 0;

    cartItems.forEach(item => {
        const price = item.clothing.sale_price || item.clothing.original_price;
        const itemTotal = price * item.quantity;
        total += itemTotal;

        html += `
            <div class="cart-item">
                <div class="cart-item-info">
                    <div class="cart-item-name">${item.clothing.name}</div>
                    <div>Quantity: ${item.quantity}</div>
                    <div class="cart-item-price">${formatPrice(itemTotal)}</div>
                </div>
                <button class="btn btn-danger" onclick="removeFromCart(${item.id})">
                    <i class="fas fa-trash"></i> Remove
                </button>
            </div>
        `;
    });

    cartContainer.innerHTML = html;
    cartTotal.innerHTML = `
        <div class="cart-total">
            <h3>Total: <span class="total-price">${formatPrice(total)}</span></h3>
        </div>
    `;
}

async function removeFromCart(cartId) {
    try {
        await apiRequest(`/cart/${cartId}`, {
            method: 'DELETE'
        });

        showToast('Item removed from cart');
        loadCart();
    } catch (error) {
        // Error already shown by apiRequest
    }
}

function updateCartCount() {
    const count = cartItems.length;
    document.getElementById('cartCount').textContent = count;
}

async function checkout() {
    if (cartItems.length === 0) {
        showToast('Your cart is empty', 'error');
        return;
    }

    try {
        const orderData = {
            items: cartItems.map(item => ({
                clothing_id: item.clothing_id,
                quantity: item.quantity
            }))
        };

        const data = await apiRequest('/orders/', {
            method: 'POST',
            body: JSON.stringify(orderData)
        });

        showToast('Order placed successfully!');
        cartItems = [];
        updateCartCount();
        renderCart();
        showSection('orders');

    } catch (error) {
        // Error already shown by apiRequest
    }
}