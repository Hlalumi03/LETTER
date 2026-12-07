// API Configuration
const API_BASE = 'http://localhost:8000/api/v1';
let currentUser = null;
let authToken = null;

// DOM Elements
const navLinks = document.getElementById('navLinks');
const authModal = document.getElementById('authModal');
const toast = document.getElementById('toast');

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    loadAuthState();
    showSection('home');
    loadCategories();
    loadHomeProducts();
});

// Navigation functions
function showSection(sectionId) {
    // Hide all sections
    document.querySelectorAll('.section').forEach(section => {
        section.classList.remove('active');
    });

    // Show selected section
    document.getElementById(sectionId).classList.add('active');

    // Update navigation
    document.querySelectorAll('.nav-links a').forEach(link => {
        link.classList.remove('active');
    });

    // Load section data
    switch(sectionId) {
        case 'products':
            loadProducts();
            break;
        case 'cart':
            loadCart();
            break;
        case 'orders':
            loadOrders();
            break;
        case 'recommendations':
            loadRecommendations();
            break;
        case 'profile':
            loadProfile();
            break;
    }
}

function toggleNav() {
    navLinks.classList.toggle('active');
}

// Authentication state management
function loadAuthState() {
    const token = localStorage.getItem('authToken');
    const user = localStorage.getItem('currentUser');

    if (token && user) {
        authToken = token;
        currentUser = JSON.parse(user);
        updateUIForLoggedInUser();
    }
}

function updateUIForLoggedInUser() {
    document.getElementById('loginLink').style.display = 'none';
    document.getElementById('logoutLink').style.display = 'inline';
    document.getElementById('ordersLink').style.display = 'inline';
    document.getElementById('recommendationsLink').style.display = 'inline';
    document.getElementById('profileLink').style.display = 'inline';
    document.getElementById('checkoutBtn').style.display = 'block';

    // Reload home products to update buttons
    loadHomeProducts();

    // Connect to WebSocket for real-time updates
    connectWebSocket();
}

function logout() {
    localStorage.removeItem('authToken');
    localStorage.removeItem('currentUser');
    authToken = null;
    currentUser = null;

    document.getElementById('loginLink').style.display = 'inline';
    document.getElementById('logoutLink').style.display = 'none';
    document.getElementById('ordersLink').style.display = 'none';
    document.getElementById('recommendationsLink').style.display = 'none';
    document.getElementById('profileLink').style.display = 'none';
    document.getElementById('checkoutBtn').style.display = 'none';

    // Reload home products to update buttons
    loadHomeProducts();

    showSection('home');
    showToast('Logged out successfully');
}

// API helper functions
async function apiRequest(endpoint, options = {}) {
    const url = `${API_BASE}${endpoint}`;
    const config = {
        headers: {
            'Content-Type': 'application/json',
            ...options.headers
        },
        ...options
    };

    if (authToken) {
        config.headers.Authorization = `Bearer ${authToken}`;
    }

    try {
        const response = await fetch(url, config);
        const data = await response.json();

        if (!response.ok) {
            const detail = Array.isArray(data.detail)
                ? data.detail.map(error => {
                    const location = Array.isArray(error.loc) ? error.loc.slice(1).join('.') : '';
                    return `${location ? location + ': ' : ''}${error.msg || 'Invalid value'}`;
                }).join('; ')
                : data.detail;
            throw new Error(detail || `API request failed (${response.status})`);
        }

        return data;
    } catch (error) {
        console.error('API Error:', error);
        showToast(error.message, 'error');
        throw error;
    }
}

// Toast notifications
function showToast(message, type = 'success') {
    toast.textContent = message;
    toast.className = `toast ${type}`;
    toast.classList.add('show');

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Utility functions
function formatPrice(price) {
    return `$${price.toFixed(2)}`;
}

function getProductIcon(type) {
    const icons = {
        'Shirt': 'fas fa-tshirt',
        'Pants': 'fas fa-socks',
        'Shoes': 'fas fa-shoe-prints',
        'Hat': 'fas fa-hat-cowboy',
        'Jacket': 'fas fa-vest',
        'Dress': 'fas fa-female',
        'default': 'fas fa-tshirt'
    };
    return icons[type] || icons.default;
}

function globalSearch(event) {
    event.preventDefault();
    const query = document.getElementById('globalSearchInput').value.trim();
    document.getElementById('searchInput').value = query;
    showSection('products');
    searchProducts();
    document.getElementById('globalSearchInput').value = '';
}

// Close modal when clicking outside
window.onclick = function(event) {
    if (event.target === authModal) {
        closeModal();
    }
}