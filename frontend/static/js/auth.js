/**
 * Authentication-specific JavaScript
 * Contains functions needed for the login screens
 */

// Import functions from main.js if needed
// If these functions are defined in the global scope in main.js, they should be available here

// Ensure these functions are available even if main.js fails to load
if (typeof initializeFlashMessages !== 'function') {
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
}

if (typeof initializeUrlMessages !== 'function') {
    function initializeUrlMessages() {
        const urlParams = new URLSearchParams(window.location.search);
        const messagesContainer = document.getElementById('url-messages') || 
                                document.getElementById('messages-container');
        
        if (!messagesContainer) return;
        
        // Authentication-specific messages
        if (urlParams.get('logout') === 'true') {
            showMessage('success', 'You have been logged out successfully');
        }
        if (urlParams.get('session_expired') === 'true') {
            showMessage('warning', 'Your session has expired. Please log in again.');
        }
        if (urlParams.get('access_denied') === 'true') {
            showMessage('error', 'Access denied. Please log in to continue.');
        }
        
        // Clear URL parameters after showing messages
        if (urlParams.toString()) {
            const cleanUrl = window.location.pathname;
            window.history.replaceState({}, document.title, cleanUrl);
        }
    }
}

if (typeof showMessage !== 'function') {
    function showMessage(type, message) {
        const messagesContainer = document.getElementById('url-messages') || 
                                document.getElementById('messages-container') ||
                                document.querySelector('.flash-messages') ||
                                document.querySelector('.page-content');
        
        if (!messagesContainer) return;
        
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type}`;
        
        // Determine icon based on message type
        let icon = 'info-circle';
        if (type === 'success') icon = 'check-circle';
        else if (type === 'error') icon = 'exclamation-triangle';
        else if (type === 'warning') icon = 'exclamation-circle';
        
        alertDiv.innerHTML = `
            <i class="fas fa-${icon}"></i>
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
}

// Add animation styles if they don't exist
if (!document.querySelector('style#auth-animations')) {
    const style = document.createElement('style');
    style.id = 'auth-animations';
    style.textContent = `
        @keyframes slideUp {
            from {
                opacity: 1;
                transform: translateY(0);
                max-height: 100px;
            }
            to {
                opacity: 0;
                transform: translateY(-20px);
                max-height: 0;
                padding: 0;
                margin: 0;
            }
        }
    `;
    document.head.appendChild(style);
}
