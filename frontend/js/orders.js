// Orders functionality
let userOrders = [];

async function loadOrders() {
    if (!currentUser) {
        showToast('Please login to view orders', 'error');
        return;
    }

    try {
        const data = await apiRequest('/orders/');
        userOrders = data;
        renderOrders();
    } catch (error) {
        console.error('Error loading orders:', error);
    }
}

function renderOrders() {
    const ordersContainer = document.getElementById('ordersList');

    if (userOrders.length === 0) {
        ordersContainer.innerHTML = '<p>You have no orders yet.</p>';
        return;
    }

    let html = '';

    userOrders.forEach(order => {
        const orderDate = new Date(order.created_at).toLocaleDateString();
        const statusClass = getStatusClass(order.status);
        const total = calculateOrderTotal(order.items);

        html += `
            <div class="order-card">
                <div class="order-header">
                    <div class="order-info">
                        <h3>Order #${order.id}</h3>
                        <span class="order-date">${orderDate}</span>
                    </div>
                    <span class="order-status ${statusClass}">${order.status}</span>
                </div>
                <div class="order-items">
                    ${renderOrderItems(order.items)}
                </div>
                <div class="order-total">
                    <strong>Total: ${formatPrice(total)}</strong>
                </div>
            </div>
        `;
    });

    ordersContainer.innerHTML = html;
}

function renderOrderItems(items) {
    return items.map(item => `
        <div class="order-item">
            <div class="order-item-info">
                <div class="order-item-name">${item.clothing.name}</div>
                <div>Quantity: ${item.quantity}</div>
                <div class="order-item-price">${formatPrice(item.price)}</div>
            </div>
        </div>
    `).join('');
}

function calculateOrderTotal(items) {
    return items.reduce((total, item) => total + (item.price * item.quantity), 0);
}

function getStatusClass(status) {
    const statusClasses = {
        'pending': 'status-pending',
        'processing': 'status-processing',
        'shipped': 'status-shipped',
        'delivered': 'status-delivered',
        'cancelled': 'status-cancelled'
    };
    return statusClasses[status] || 'status-pending';
}

async function cancelOrder(orderId) {
    if (!confirm('Are you sure you want to cancel this order?')) {
        return;
    }

    try {
        await apiRequest(`/orders/${orderId}`, {
            method: 'DELETE'
        });

        showToast('Order cancelled successfully');
        loadOrders();
    } catch (error) {
        // Error already shown by apiRequest
    }
}