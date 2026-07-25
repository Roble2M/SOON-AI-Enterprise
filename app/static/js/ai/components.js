// ========================================
// SOON AI Components
// ========================================

// ----------------------------------------
// Escape HTML
// ----------------------------------------

export function escapeHtml(text = "") {

    const div = document.createElement("div");

    div.textContent = text;

    return div.innerHTML;

}

// ----------------------------------------
// Format Time
// ----------------------------------------

export function formatTime(date) {

    if (!date)
        return "";

    return new Date(date).toLocaleTimeString([], {

        hour: "2-digit",

        minute: "2-digit",

    });

}

// ----------------------------------------
// Create Message
// ----------------------------------------

export function createMessage(role, content, time = "") {

    const wrapper = document.createElement("div");

    wrapper.className =
        role === "user"
            ? "user-message"
            : "assistant-message";

    wrapper.innerHTML = `
        <div class="avatar">

            ${role === "user" ? "👤" : "🤖"}

        </div>

        <div class="bubble">

            <div class="message-header">

                <strong>

                    ${role === "user" ? "You" : "SOON AI"}

                </strong>

                <small class="text-muted ms-2">

                    ${time}

                </small>

            </div>

            <div class="message-content">

                ${escapeHtml(content)}

            </div>

        </div>
    `;

    return wrapper;

}

// ----------------------------------------
// Typing Indicator
// ----------------------------------------

export function createTypingIndicator() {

    const wrapper = document.createElement("div");

    wrapper.className = "assistant-message";

    wrapper.innerHTML = `
        <div class="avatar">

            🤖

        </div>

        <div class="bubble">

            <div class="typing-indicator">

                <span></span>
                <span></span>
                <span></span>

            </div>

        </div>
    `;

    return wrapper;

}

// ----------------------------------------
// Welcome Screen
// ----------------------------------------

export function createWelcomeScreen() {

    const wrapper = document.createElement("div");

    wrapper.className = "welcome-screen";

    wrapper.innerHTML = `
        <div class="welcome-icon">

            🤖

        </div>

        <h2>

            Welcome to SOON AI Enterprise

        </h2>

        <p>

            Select an existing conversation or create a new one.

        </p>
    `;

    return wrapper;

}

// ----------------------------------------
// Toast Notification
// ----------------------------------------

export function createToast(message) {

    const toast = document.createElement("div");

    toast.className = "toast-message";

    toast.textContent = message;

    document.body.appendChild(toast);

    setTimeout(() => {

        toast.remove();

    }, 2500);

}