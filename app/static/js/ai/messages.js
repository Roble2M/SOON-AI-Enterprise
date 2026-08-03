// ========================================
// SOON AI Messages v3.0 Enterprise
// 
// ========================================

import {
    getChat,
    sendMessage,
} from "./api.js";

import {
    createMessage,
    createTypingIndicator,
} from "./components.js";

// ----------------------------------------
// DOM Helpers
// ----------------------------------------

function getChatWindow() {
    return document.getElementById("chat-window");
}

function getPromptInput() {
    return document.getElementById("prompt");
}

function getChatTitle() {
    return document.getElementById("chat-title");
}

function getSendButton() {
    return document.getElementById("send-btn");
}

// ----------------------------------------
// Utilities
// ----------------------------------------

function scrollBottom() {

    const chatWindow = getChatWindow();

    if (!chatWindow)
        return;

    chatWindow.scrollTo({
        top: chatWindow.scrollHeight,
        behavior: "smooth",
    });

}

function clearMessages() {

    const chatWindow = getChatWindow();

    if (!chatWindow)
        return;

    chatWindow.innerHTML = "";

}

function formatTime(dateString) {

    if (!dateString)
        return "";

    return new Date(dateString).toLocaleTimeString([], {

        hour: "2-digit",

        minute: "2-digit",

    });

}

// ----------------------------------------
// Load Conversation
// ----------------------------------------

export async function loadConversation(chatId) {

    const chatWindow = getChatWindow();

    if (!chatWindow)
        return;

    clearMessages();

    try {

        const chat = await getChat(chatId);

        const title = getChatTitle();

        if (title)
            title.textContent = chat.title;

        renderConversation(chat.messages);

    }

    catch (err) {

        console.error(err);

        chatWindow.innerHTML = `

            <div class="text-center text-danger mt-5">

                Unable to load conversation.

            </div>

        `;

    }

}
// ----------------------------------------
// Render Conversation
// ----------------------------------------

export function renderConversation(messages) {

    const chatWindow = getChatWindow();

    if (!chatWindow)
        return;

    clearMessages();

    if (!messages || messages.length === 0) {

        chatWindow.innerHTML = `

            <div class="welcome-screen">

                <div class="welcome-icon">

                    🤖

                </div>

                <h2>

                    New Conversation

                </h2>

                <p>

                    Start chatting with SOON AI Enterprise.

                </p>

            </div>

        `;

        return;

    }

    const fragment = document.createDocumentFragment();

    messages.forEach(msg => {

        const message = createMessage(

            msg.role,

            msg.content,

            formatTime(msg.created_at)

        );

        fragment.appendChild(message);

    });

    chatWindow.appendChild(fragment);

    scrollBottom();

}

// ----------------------------------------
// Append Message
// ----------------------------------------

function appendMessage(role, content, time = "") {

    const chatWindow = getChatWindow();

    if (!chatWindow)
        return;

    const message = createMessage(

        role,

        content,

        time

    );

    chatWindow.appendChild(message);

    scrollBottom();

}

// ----------------------------------------
// Typing Indicator
// ----------------------------------------

let typingElement = null;

function showTyping() {

    const chatWindow = getChatWindow();

    if (!chatWindow)
        return;

    typingElement = createTypingIndicator();

    chatWindow.appendChild(typingElement);

    scrollBottom();

}

function hideTyping() {

    if (typingElement) {

        typingElement.remove();

        typingElement = null;

    }

}
// ----------------------------------------
// Send Message
// ----------------------------------------

export async function sendCurrentMessage(chatId) {

    const input = getPromptInput();
    const sendButton = getSendButton();

    if (!input || !sendButton)
        return;

    const prompt = input.value.trim();

    if (!prompt) {

        input.focus();

        return;

    }

    // Disable send button
    sendButton.disabled = true;

    // Clear input
    input.value = "";
    input.style.height = "52px";

    // Show user message immediately
    appendMessage(

        "user",

        prompt,

        formatTime(new Date())

    );

    // Show typing animation
    showTyping();

    try {

  await sendMessage(
    chatId,
    prompt,
    window.currentAttachment?.id ?? null,
);

        hideTyping();

        // Reload latest conversation from server
        await loadConversation(chatId);
       
        window.currentAttachment = null;

        document.getElementById("attachment-input").value = "";

        document.getElementById("attachment-preview").style.display = "none";
 
    }

    catch (err) {

        console.error(err);

        hideTyping();

        appendMessage(

            "assistant",

            "❌ Unable to contact SOON AI."

        );

    }

    finally {

        sendButton.disabled = false;

        input.focus();

        scrollBottom();

    }

}