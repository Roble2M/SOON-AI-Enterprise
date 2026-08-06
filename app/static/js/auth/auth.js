// ========================================
// SOON AI Enterprise
// Authentication Manager
// ========================================

const TOKEN_KEY = "soon_ai_access_token";

// ----------------------------------------
// Save Token
// ----------------------------------------

export function saveToken(token) {
    localStorage.setItem(TOKEN_KEY, token);
}

// ----------------------------------------
// Get Token
// ----------------------------------------

export function getToken() {
    return localStorage.getItem(TOKEN_KEY);
}

// ----------------------------------------
// Remove Token
// ----------------------------------------

export function removeToken() {
    localStorage.removeItem(TOKEN_KEY);
}

// ----------------------------------------
// Check Login
// ----------------------------------------

export function isAuthenticated() {
    return getToken() !== null;
}

// ----------------------------------------
// Logout
// ----------------------------------------

export async function logout() {

    await fetch("/auth/logout", {
        method: "POST",
        credentials: "include"
    });

    removeToken();

    window.location.href = "/login";
}

// ----------------------------------------
// Authorization Header
// ----------------------------------------

export function authHeaders() {

    const token = getToken();

    if (!token) {
        return {};
    }

    return {
        Authorization: `Bearer ${token}`,
    };
}

// ----------------------------------------
// Route Guard
// ----------------------------------------

export function requireAuth() {

    if (!isAuthenticated()) {

        window.location.href = "/login";

    }

}