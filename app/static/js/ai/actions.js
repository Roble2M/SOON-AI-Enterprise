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

let renameModal;
let deleteModal;

// ----------------------------------------
// Initialize
// ----------------------------------------

export function bindChatActions() {

    renameModal = new bootstrap.Modal(
        document.getElementById("renameChatModal")
    );

    deleteModal = new bootstrap.Modal(
        document.getElementById("deleteChatModal")
    );

    document
        .getElementById("rename-chat-btn")
        ?.addEventListener(
            "click",
            openRenameModal
        );

    document
        .getElementById("delete-chat-btn")
        ?.addEventListener(
            "click",
            openDeleteModal
        );

    document
        .getElementById("rename-chat-save")
        ?.addEventListener(
            "click",
            saveRename
        );

    document
        .getElementById("delete-chat-confirm")
        ?.addEventListener(
            "click",
            confirmDelete
        );

}

// ----------------------------------------
// Rename
// ----------------------------------------

function openRenameModal() {

    const chatId = getCurrentChatId();

    if (!chatId)
        return;

    document.getElementById(
        "rename-chat-input"
    ).value = "";

    renameModal.show();

}

async function saveRename() {

    const chatId = getCurrentChatId();

    if (!chatId)
        return;

    const input =
        document.getElementById(
            "rename-chat-input"
        );

    const title = input.value.trim();

    if (!title)
        return;

    try {

        await renameChat(
            chatId,
            title
        );

        renameModal.hide();

        await loadChats();

        document.getElementById(
            "chat-title"
        ).textContent = title;

    }

    catch (err) {

        console.error(err);

    }

}

// ----------------------------------------
// Delete
// ----------------------------------------

function openDeleteModal() {

    const chatId =
        getCurrentChatId();

    if (!chatId)
        return;

    deleteModal.show();

}

async function confirmDelete() {

    const chatId =
        getCurrentChatId();

    if (!chatId)
        return;

    try {

        await deleteChat(chatId);

        deleteModal.hide();

        await loadChats();

        document.getElementById(
            "chat-title"
        ).textContent =
            "SOON AI Enterprise";

        document.getElementById(
            "chat-window"
        ).innerHTML = `
            <div class="welcome-screen">

                <div class="welcome-icon">
                    🤖
                </div>

                <h2>

                    Chat deleted

                </h2>

                <p>

                    Create a new conversation.

                </p>

            </div>
        `;

    }

    catch (err) {

        console.error(err);

    }

}