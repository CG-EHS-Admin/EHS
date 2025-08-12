/**
 * Main JavaScript file for EHS Electronic Journal
 * Handles common functionality across all pages
 */

// Global application object
window.EHSJournal = {
    // Configuration
    config: {
        apiBaseUrl: '/api',
        timeZone: 'America/New_York', // EST
        dateFormat: 'MM/DD/YYYY h:mm A'
    },
    
    // Utility functions
    utils: {},
    
    // Components
    components: {},
    
    // State management
    state: {
        user: null,
        sidebarCollapsed: localStorage.getItem('sidebarCollapsed') === 'true'
    }
};

/**
 * Initialize flash messages handling
 */
function initializeFlashMessages() {
    // Handle flash message close buttons
    document.querySelectorAll('.alert-close').forEach(button => {
        button.addEventListener('click', function() {
            const alert = this.closest('.alert');
            if (alert) {
                alert.style.animation = 'slideUp 0.3s ease-out forwards';
                setTimeout(() => alert.remove(), 300);
            }
        });
    });
    
    // Auto-hide success messages after 5 seconds
    document.querySelectorAll('.alert-success').forEach(alert => {
        setTimeout(() => {
            if (alert.parentNode) {
                alert.style.animation = 'slideUp 0.3s ease-out forwards';
                setTimeout(() => alert.remove(), 300);
            }
        }, 5000);
    });
}

/**
 * Initialize URL parameter messages
 */
function initializeUrlMessages() {
    const urlParams = new URLSearchParams(window.location.search);
    const messagesContainer = document.getElementById('url-messages');
    
    if (!messagesContainer) return;
    
    // Success messages
    if (urlParams.get('created') === 'true') {
        showMessage('success', 'Record created successfully!');
    }
    if (urlParams.get('updated') === 'true') {
        showMessage('success', 'Record updated successfully!');
    }
    if (urlParams.get('deleted') === 'true') {
        showMessage('success', 'Record deleted successfully!');
    }
    if (urlParams.get('password_changed') === 'true') {
        showMessage('success', 'Password changed successfully!');
    }
    
    // Clear URL parameters after showing messages
    if (urlParams.toString()) {
        const cleanUrl = window.location.pathname;
        window.history.replaceState({}, document.title, cleanUrl);
    }
}

/**
 * Show a message to the user
 */
function showMessage(type, message) {
    const messagesContainer = document.getElementById('url-messages') || 
                             document.querySelector('.flash-messages') ||
                             document.querySelector('.page-content');
    
    if (!messagesContainer) return;
    
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.innerHTML = `
        <i class="fas fa-${getIconForMessageType(type)}"></i>
        ${message}
        <button class="alert-close">&times;</button>
    `;
    
    // Insert at the beginning of the container
    messagesContainer.insertBefore(alertDiv, messagesContainer.firstChild);
    
    // Add close event listener
    const closeButton = alertDiv.querySelector('.alert-close');
    if (closeButton) {
        closeButton.addEventListener('click', function() {
            alertDiv.style.animation = 'slideUp 0.3s ease-out forwards';
            setTimeout(() => alertDiv.remove(), 300);
        });
    }
    
    // Auto-hide success messages
    if (type === 'success') {
        setTimeout(() => {
            if (alertDiv.parentNode) {
                alertDiv.style.animation = 'slideUp 0.3s ease-out forwards';
                setTimeout(() => alertDiv.remove(), 300);
            }
        }, 5000);
    }
}

/**
 * Get icon for message type
 */
function getIconForMessageType(type) {
    const icons = {
        'success': 'check-circle',
        'error': 'exclamation-triangle',
        'warning': 'exclamation-circle',
        'info': 'info-circle'
    };
    return icons[type] || 'info-circle';
}

/**
 * API helper functions
 */
EHSJournal.utils.api = {
    /**
     * Make an authenticated API request
     */
    async request(url, options = {}) {
        const token = localStorage.getItem('access_token');
        const defaultHeaders = {
            'Content-Type': 'application/json',
        };
        if (token) {
            defaultHeaders['Authorization'] = `Bearer ${token}`;
        }

        const mergedOptions = {
            ...options,
            headers: {
                ...defaultHeaders,
                ...(options.headers || {})
            }
        };

        try {
            const response = await fetch(url, mergedOptions);

            if (response.status === 401) {
                // Unauthorized - redirect to login
                window.location.href = '/api/auth/login';
                return null;
            }

            if (!response.ok) {
                const errorData = await response.json().catch(() => null);
                throw new Error(errorData?.detail || `HTTP ${response.status}`);
            }

            const contentType = response.headers.get('content-type');
            if (contentType && contentType.includes('application/json')) {
                return await response.json();
            }

            return response;
        } catch (error) {
            console.error('API request failed:', error);
            showMessage('error', `Request failed: ${error.message}`);
            throw error;
        }
    },

    /**
     * GET request
     */
    async get(url) {
        return this.request(url, { method: 'GET' });
    },

    /**
     * POST request
     */
    async post(url, data) {
        return this.request(url, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    },

    /**
     * PUT request
     */
    async put(url, data) {
        return this.request(url, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    },

    /**
     * DELETE request
     */
    async delete(url) {
        return this.request(url, { method: 'DELETE' });
    }
};

/**
 * Form validation utilities
 */
EHSJournal.utils.validation = {
    /**
     * Validate email format
     */
    isValidEmail(email) {
        const pattern = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
        return pattern.test(email);
    },
    
    /**
     * Validate phone number
     */
    isValidPhone(phone) {
        const digitsOnly = phone.replace(/\D/g, '');
        return digitsOnly.length === 10;
    },
    
    /**
     * Validate required fields
     */
    validateRequired(formData, requiredFields) {
        const errors = [];
        for (const field of requiredFields) {
            if (!formData[field] || formData[field].trim() === '') {
                errors.push(`${field} is required`);
            }
        }
        return errors;
    },

    /**
     * Show field validation error
     */
    showFieldError(field, message) {
        // Custom implementation
        alert(`${field}: ${message}`);
    }
};
