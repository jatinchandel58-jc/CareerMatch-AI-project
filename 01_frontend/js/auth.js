// Django API URLs
const API_BASE = "http://127.0.0.1:8000/api/accounts/";

const LOGIN_URL = API_BASE + "login/";
const REGISTER_URL = API_BASE + "register/";

// Display API errors
function showMessage(element, message, success = false) {
    element.textContent = message;
    element.style.color = success ? "green" : "red";
}

// LOGIN
const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;
        const message = document.getElementById("loginMessage");

        try {
            const response = await fetch(LOGIN_URL, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    email: email,
                    password: password
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.detail ||
                    data.message ||
                    "Login failed. Check your email and password."
                );
            }

            // Save tokens for this browser session
            sessionStorage.setItem("access_token", data.access);
            sessionStorage.setItem("refresh_token", data.refresh);

            showMessage(message, "Login successful!", true);

            window.location.href = "dashboard.html";

        } catch (error) {
            showMessage(message, error.message);
        }
    });
}


// REGISTRATION
const registerForm = document.getElementById("registerForm");

if (registerForm) {
    registerForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const firstName = document.getElementById("firstName").value;
        const lastName = document.getElementById("lastName").value;
        const email = document.getElementById("registerEmail").value;
        const password = document.getElementById("registerPassword").value;
        const message = document.getElementById("registerMessage");

        try {
            const response = await fetch(REGISTER_URL, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    first_name: firstName,
                    last_name: lastName,
                    email: email,
                    password: password
                })
            });

            const data = await response.json();

            if (!response.ok) {
                const errorMessage = data.message ||
                    data.detail ||
                    JSON.stringify(data);

                throw new Error(errorMessage);
            }

            showMessage(
                message,
                "Registration successful! Please login.",
                true
            );

            registerForm.reset();

            setTimeout(function () {
                window.location.href = "login.html";
            }, 1500);

        } catch (error) {
            showMessage(message, error.message);
        }
    });
}