// Authentication functions
async function register(event) {
    event.preventDefault();

    const button = document.getElementById('regButton');
    const spinner = button.querySelector('.spinner-border');
    button.disabled = true;
    spinner.classList.remove('d-none');

    const first_name = document.getElementById('regFirstName').value.trim();
    const last_name = document.getElementById('regLastName').value.trim();
    const username = document.getElementById('regUsername').value.trim();
    const email = document.getElementById('regEmail').value.trim();
    const password = document.getElementById('regPassword').value;

    try {
        await apiRequest('/register', {
            method: 'POST',
            body: JSON.stringify({ first_name, last_name, username, email, password })
        });

        showToast('Registration successful! Please login.');
        showSection('login');

        // Clear form
        document.getElementById('regFirstName').value = '';
        document.getElementById('regLastName').value = '';
        document.getElementById('regUsername').value = '';
        document.getElementById('regEmail').value = '';
        document.getElementById('regPassword').value = '';

    } catch (error) {
        // Error is already shown by apiRequest
    } finally {
        button.disabled = false;
        spinner.classList.add('d-none');
    }
}

async function login(event) {
    event.preventDefault();

    const button = document.getElementById('loginButton');
    const spinner = button.querySelector('.spinner-border');
    button.disabled = true;
    spinner.classList.remove('d-none');

    const username = document.getElementById('loginUsername').value.trim();
    const password = document.getElementById('loginPassword').value;

    try {
        const data = await apiRequest('/token', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            body: new URLSearchParams({ username, password })
        });

        authToken = data.access_token;
        localStorage.setItem('authToken', authToken);

        // Get user info
        await loadUserInfo();

        showSection('home');
        showToast('Login successful!');

        // Clear form
        document.getElementById('loginUsername').value = '';
        document.getElementById('loginPassword').value = '';

    } catch (error) {
        authToken = null;
        currentUser = null;
        localStorage.removeItem('authToken');
        localStorage.removeItem('currentUser');
    } finally {
        button.disabled = false;
        spinner.classList.add('d-none');
    }
}

async function loadUserInfo() {
    const data = await apiRequest('/me');
    currentUser = data;
    localStorage.setItem('currentUser', JSON.stringify(currentUser));
    return data;
}

function showLoginModal() {
    showSection('login');
}

function showRegisterModal() {
    showSection('signup');
}

function closeModal(modalId) {
    showSection('home');
}

async function loadProfile() {
    if (!currentUser) return;
    document.getElementById('profileUsername').value = currentUser.username;
    document.getElementById('profileEmail').value = currentUser.email;
    loadProfileOrders();
}

async function loadProfileOrders() {
    try {
        const data = await apiRequest('/me/orders');
        const container = document.getElementById('profileOrders');
        if (data.length === 0) {
            container.innerHTML = '<p>No orders yet.</p>';
            return;
        }
        let html = '<ul class="list-group">';
        data.forEach(order => {
            html += `<li class="list-group-item">Order #${order.id} - Total: $${order.total_amount.toFixed(2)} - Status: ${order.status}</li>`;
        });
        html += '</ul>';
        container.innerHTML = html;
    } catch (error) {
        console.error('Error loading orders:', error);
    }
}

async function updateProfile(event) {
    event.preventDefault();
    const username = document.getElementById('profileUsername').value;
    const email = document.getElementById('profileEmail').value;
    const password = document.getElementById('profilePassword').value;

    const updateData = { username, email };
    if (password) updateData.password = password;

    try {
        const data = await apiRequest('/me', {
            method: 'PUT',
            body: JSON.stringify(updateData)
        });
        currentUser = data;
        localStorage.setItem('currentUser', JSON.stringify(currentUser));
        showToast('Profile updated successfully!');
        document.getElementById('profilePassword').value = '';
    } catch (error) {
        // Error handled by apiRequest
    }
}

// Attach event listener
document.getElementById('profileForm').addEventListener('submit', updateProfile);

// Password strength checker
document.getElementById('regPassword').addEventListener('input', function() {
    const password = this.value;
    const strengthDiv = document.getElementById('passwordStrength');
    let strength = 0;

    if (password.length >= 8) strength++;
    if (/[a-z]/.test(password)) strength++;
    if (/[A-Z]/.test(password)) strength++;
    if (/[0-9]/.test(password)) strength++;
    if (/[^A-Za-z0-9]/.test(password)) strength++;

    let color, text;
    if (strength < 2) {
        color = 'text-danger';
        text = 'Weak';
    } else if (strength < 4) {
        color = 'text-warning';
        text = 'Medium';
    } else {
        color = 'text-success';
        text = 'Strong';
    }

    strengthDiv.className = `mt-1 ${color}`;
    strengthDiv.textContent = `Password strength: ${text}`;
});