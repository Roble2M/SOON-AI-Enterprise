// ========================================
// SOON AI Messages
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

// ----------------------------------------
// Chat Window
// ----------------------------------------

function getChatWindow() {
    return document.getElementById("chat-window");
}

// ----------------------------------------
// Scroll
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

// ----------------------------------------
// Clear
// ----------------------------------------

function clearMessages() {

    const chatWindow = getChatWindow();

    if (!chatWindow)
        return;

    chatWindow.innerHTML = "";

}

// ----------------------------------------
// Load Conversation
// ----------------------------------------

export async function loadConversation(chatId) {

    const chatWindow = getChatWindow();

    if (!chatWindow)
        return;

    console.log("Loading conversation:", chatId);

    clearMessages();

if (sendButton)
    sendButton.disabled = false;

input.focus();

    try {

        const chat = await getChat(chatId);

        const title = getChatTitle();

        if (title) {

            title.textContent = chat.title;

        }

        if (!chat.messages || chat.messages.length === 0) {

            chatWindow.innerHTML = `
                <div class="welcome-screen">

                    <div class="welcome-icon">
                        🤖
                    </div>

                    <h2>New Conversation</h2>

                    <p>
                        Start chatting with SOON AI.
                    </p>

                </div>
            `;

            return;

        }

        renderConversation(chat.messages);

    }

    catch (err) {

        console.error(err);
        
if (sendButton)
    sendButton.disabled = false;

input.focus();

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

                <h2>New Conversation</h2>

                <p>
                    Start chatting with SOON AI.
                </p>

            </div>
        `;

        return;

    }

    const fragment = document.createDocumentFragment();

    messages.forEach(msg => {

        const element = createMessage(

            msg.role,

            msg.content,

            formatTime(msg.created_at)

        );

        fragment.appendChild(element);

    });

    chatWindow.appendChild(fragment);

    scrollBottom();

}

// ----------------------------------------
// Send Message
// ----------------------------------------

export async function sendCurrentMessage(chatId) {

    const input = getPromptInput();

const sendButton = document.getElementById("send-btn");

if (sendButton)
    sendButton.disabled = true;

    if (!input) return;

    const prompt = input.value.trim();

    if (!prompt) {

    input.focus();

    return;

}

    input.value = "";

    input.style.height = "52px";

    const chatWindow = getChatWindow();

    if (!chatWindow) return;

    // Show user message immediately

    chatWindow.appendChild(

        createMessage(
            "user",
            prompt,
            new Date().toLocaleTimeString([], {
                hour: "2-digit",
                minute: "2-digit",
            })
        )

    );

    scrollBottom();

    // Show typing indicator

    const typing = createTypingIndicator();

    chatWindow.appendChild(typing);

    scrollBottom();

    try {

        await sendMessage(
            chatId,
            prompt
        );

        typing.remove();

        // Reload full conversation

        await loadConversation(chatId);

    }

    catch (err) {

        console.error(err);

        typing.remove();

        chatWindow.appendChild(

            createMessage(
                "assistant",
                "❌ Unable to contact SOON AI."
            )

        );

        scrollBottom();

    }

}