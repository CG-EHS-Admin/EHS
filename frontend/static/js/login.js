document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', async function(e) {
            e.preventDefault();

            const username = loginForm.elements['username'].value;
            const password = loginForm.elements['password'].value;

            try {
                // FIXED: Use the correct API endpoint
                const data = await EHSJournal.utils.api.post('api/auth/login.html', { username, password });
                if (data && data.access_token) {
                    localStorage.setItem('access_token', data.access_token);
                    window.location.href = '/dashboard';
                } else {
                    showMessage('error', 'Login failed: invalid response from server.');
                }
            } catch (error) {
                showMessage('error', 'Login failed: ' + error.message);
            }
        });
    }
});
