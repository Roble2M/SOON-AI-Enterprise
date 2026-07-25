// ========================================
// SOON AI Components
// ========================================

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

                ${content}

            </div>

        </div>
    `;

    return wrapper;
}


export function createTypingIndicator() {

    const div = document.createElement("div");

    div.className = "assistant-message";

    div.innerHTML = `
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

    return div;
}