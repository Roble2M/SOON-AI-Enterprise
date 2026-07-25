// ========================================
// SOON AI Chat Actions
// ========================================

import {
    renameChat,
    deleteChat,
} from "./api.js";

import {
    loadChats,
    getCurrentChatId,
} from "./sidebar.js";

// ----------------------------------------
// Rename Chat
// ----------------------------------------

async function handleRename() {

    const chatId = getCurrentChatId();

    if (!chatId) {

        alert("Please select a chat.");

        return;

    }

    const title = prompt("Enter a new chat title:");

    if (!title || !title.trim())
        return;

    try {

        await renameChat(chatId, title.trim());

        await loadChats();

    }

    catch (err) {

        console.error(err);

        alert("Unable to rename chat.");

    }

}

// ----------------------------------------
// Delete Chat
// ----------------------------------------

async function handleDelete() {

    const chatId = getCurrentChatId();

    if (!chatId) {

        alert("Please select a chat.");

        return;

    }

    if (!confirm("Delete this chat?"))
        return;

    try {

        await deleteChat(chatId);

        await loadChats();

        document.getElementById("chat-window").innerHTML = `
            <div class="welcome-screen">

                <div class="welcome-icon">🤖</div>

                <h2>Chat deleted</h2>

                <p>Create a new chat to continue.</p>

            </div>
        `;

        document.getElementById("chat-title").textContent =
            "SOON AI Enterprise";

    }

    catch (err) {

        console.error(err);

        alert("Unable to delete chat.");

    }

}

// ----------------------------------------
// Bind Events
// ----------------------------------------

export function bindChatActions() {

    document
        .getElementById("rename-chat-btn")
        ?.addEventListener(
            "click",
            handleRename
        );

    document
        .getElementById("delete-chat-btn")
        ?.addEventListener(
            "click",
            handleDelete
        );

}