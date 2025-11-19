<html>
<html lang="en">
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PCC Donation Center - Login</title>
    <link rel="stylesheet" href="loginPage.css">
</head>
<body>
    <div class="header">
        PCC Donation Center
    </div>
    <div class="login-container">
        <div class="login-form">
            <h2 id="formTitle">Login</h2>
            <form id="loginForm">
                <input type="text" id="username" placeholder="Username" required>
                <input type="password" id="password" placeholder="Password" required>
                <button type="submit" id="submitBtn">Login</button>
            </form>
            <p id="message"></p>
            <button id="toggleBtn">Don't have an account? Register</button>
        </div>
    </div>
 
    <script>
         // Function to get users from localStorage (stored as JSON)
        function getUsers() {
            const usersJSON = localStorage.getItem('users');
            return usersJSON ? JSON.parse(usersJSON) : [];
        }

        // Function to save users to localStorage as JSON
        function saveUsers(users) {
            localStorage.setItem('users', JSON.stringify(users));
        }

        // Initialize with a default user if none exist
        let users = getUsers();
        if (users.length === 0) {
            users.push({ username: 'demo@example.com', password: 'password123' });
            saveUsers(users);
        }

        // Pre-fill the form with saved credentials if available (for demo)
        const savedUsername = localStorage.getItem('savedUsername') || '';
        const savedPassword = localStorage.getItem('savedPassword') || '';
        document.getElementById('username').value = savedUsername;
        document.getElementById('password').value = savedPassword;

        let isLogin = true; // Toggle between login and register

        // Toggle between login and register
        document.getElementById('toggleBtn').addEventListener('click', function() {
            isLogin = !isLogin;
            const formTitle = document.getElementById('formTitle');
            const submitBtn = document.getElementById('submitBtn');
            const toggleBtn = document.getElementById('toggleBtn');
            if (isLogin) {
                formTitle.textContent = 'Login';
                submitBtn.textContent = 'Login';
                toggleBtn.textContent = "Don't have an account? Register";
            } else {
                formTitle.textContent = 'Register';
                submitBtn.textContent = 'Register';
                toggleBtn.textContent = 'Already have an account? Login';
            }
            document.getElementById('message').textContent = '';
        });

        // Handle form submission
        document.getElementById('loginForm').addEventListener('submit', function(event) {
            event.preventDefault();
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            const message = document.getElementById('message');

            if (isLogin) {
                // Login logic
                const user = users.find(u => u.username === username && u.password === password);
                if (user) {
                    message.textContent = 'Login successful!';
                    // Save credentials to localStorage (for demo purposes only)
                    localStorage.setItem('savedUsername', username);
                    localStorage.setItem('savedPassword', password);
                } else {
                    message.textContent = 'Invalid credentials.';
                }
            } else {
                // Register logic
                const existingUser = users.find(u => u.username === username);
                if (existingUser) {
                    message.textContent = 'Username already exists.';
                } else {
                    users.push({ username, password });
                    saveUsers(users);
                    message.textContent = 'Registration successful! You can now login.';
                    // Switch back to login
                    document.getElementById('toggleBtn').click();
                }
            }
        });
    </script>
    </body>
    </html>
