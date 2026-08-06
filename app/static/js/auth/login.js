// ========================================
// SOON AI Enterprise
// Login Page
// ========================================

import {
    saveToken,
} from "./auth.js";

const form = document.getElementById("login-form");

const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");

const loginButton = document.getElementById("login-btn");
const errorBox = document.getElementById("login-error");

form.addEventListener(
    "submit",
    async (e) => {

        e.preventDefault();

        errorBox.textContent = "";

        loginButton.disabled = true;
        loginButton.textContent = "Signing in...";

        try {

            const response = await fetch(
                "/auth/login",
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json",
                    },

                    body: JSON.stringify({
                        email: emailInput.value.trim(),
                        password: passwordInput.value,
                    }),
                }
            );

            const data = await response.json();

            if (!response.ok) {

                errorBox.textContent =
                    data.detail ??
                    "Login failed.";

                return;

            }

            saveToken(
                data.access_token
            );

            window.location.href = "/";

        }

        catch (err) {

            console.error(err);

            errorBox.textContent =
                "Unable to connect to server.";

        }

        finally {

            loginButton.disabled = false;
            loginButton.textContent = "Sign In";

        }

    }
);