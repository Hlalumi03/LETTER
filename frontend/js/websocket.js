// WebSocket functionality for real-time features
let websocket = null;
let reconnectAttempts = 0;
const maxReconnectAttempts = 5;

function connectWebSocket() {
    if (!currentUser) return;

    const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
    const wsUrl = `${protocol}//${window.location.host}/ws/notifications/${currentUser.id}`;

    websocket = new WebSocket(wsUrl);

    websocket.onopen = function(event) {
        console.log('WebSocket connected');
        reconnectAttempts = 0;
        showToast('Connected to real-time updates', 'success');
    };

    websocket.onmessage = function(event) {
        try {
            const data = JSON.parse(event.data);
            handleWebSocketMessage(data);
        } catch (error) {
            console.error('Error parsing WebSocket message:', error);
        }
    };

    websocket.onclose = function(event) {
        console.log('WebSocket disconnected');
        websocket = null;

        // Attempt to reconnect if not a clean close
        if (!event.wasClean && reconnectAttempts < maxReconnectAttempts) {
            reconnectAttempts++;
            setTimeout(() => {
                console.log(`Attempting to reconnect WebSocket (${reconnectAttempts}/${maxReconnectAttempts})`);
                connectWebSocket();
            }, 2000 * reconnectAttempts); // Exponential backoff
        }
    };

    websocket.onerror = function(error) {
        console.error('WebSocket error:', error);
    };
}

function handleWebSocketMessage(data) {
    switch (data.type) {
        case 'order_status_update':
            handleOrderStatusUpdate(data);
            break;
        case 'new_recommendation':
            handleNewRecommendation(data);
            break;
        case 'notification':
            showToast(data.message, data.level || 'info');
            break;
        default:
            console.log('Unknown WebSocket message type:', data.type);
    }
}

function handleOrderStatusUpdate(data) {
    // Update order status in real-time
    const orderElement = document.querySelector(`[data-order-id="${data.order_id}"]`);
    if (orderElement) {
        const statusElement = orderElement.querySelector('.order-status');
        if (statusElement) {
            statusElement.textContent = data.status;
            statusElement.className = `order-status ${getStatusClass(data.status)}`;
        }
    }

    showToast(`Order #${data.order_id} status updated to: ${data.status}`, 'info');

    // Refresh orders if on orders page
    if (document.getElementById('orders').classList.contains('active')) {
        loadOrders();
    }
}

function handleNewRecommendation(data) {
    // Update recommendations in real-time
    if (document.getElementById('recommendations').classList.contains('active')) {
        loadRecommendations();
    }

    showToast('New recommendations available!', 'info');
}

function disconnectWebSocket() {
    if (websocket) {
        websocket.close();
        websocket = null;
    }
}

// Initialize WebSocket when user logs in
function initializeWebSocket() {
    if (currentUser) {
        connectWebSocket();
    }
}

// Clean up WebSocket when user logs out
function cleanupWebSocket() {
    disconnectWebSocket();
}