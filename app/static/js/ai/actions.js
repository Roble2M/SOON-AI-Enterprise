// ========================================
// SOON AI Chat Actions
// ========================================

import {
    renameChat,
    deleteChat,
    uploadAttachment,
} from "./api.js";

import {
    loadChats,
    getCurrentChatId,
} from "./sidebar.js";

let renameModal;
let deleteModal;

window.currentAttachment = null;

// ----------------------------------------
// Initialize
// ----------------------------------------

export function bindChatActions() {
                initializeAttachmentEvents();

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

// ----------------------------------------
// Attachment
// ----------------------------------------

export function initializeAttachment() {

    initializeAttachmentEvents();

}

function initializeAttachmentEvents() {

    const uploadButton =
        document.getElementById("upload-btn");

    const input =
        document.getElementById("attachment-input");

    const remove =
        document.getElementById("remove-attachment");

    uploadButton?.addEventListener(
        "click",
        () => input.click()
    );

    input?.addEventListener(
        "change",
        uploadSelectedFile
    );

    remove?.addEventListener(
        "click",
        clearAttachment
    );

}

async function uploadSelectedFile(e) {

    const file = e.target.files[0];

    if (!file)
        return;

    try {

const uploaded =
    await uploadAttachment(file);

window.currentAttachment = uploaded;

document.getElementById(
    "attachment-name"
).textContent =
    uploaded.original_name;

        document.getElementById(
            "attachment-preview"
        ).style.display = "block";

    }

    catch (err) {

        console.error(err);

        alert(
            "Unable to upload attachment."
        );

    }

}

function clearAttachment() {

    window.currentAttachment = null;

    document.getElementById(
        "attachment-input"
    ).value = "";

    document.getElementById(
        "attachment-preview"
    ).style.display = "none";

}