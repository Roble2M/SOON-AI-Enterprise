// ===============================
// Sidebar
// ===============================

import {
    getChats,
    createChat,
} from "./api.js";

let allChats = [];
let currentChatId = null;

// -----------------------------
// Load Chats
// -----------------------------

export async function loadChats() {

    try {

        allChats = await getChats();

renderChats(allChats);

    } catch (err) {

        console.error(err);

        document.getElementById("chat-list").innerHTML = `
            <div class="text-danger text-center py-3">
                Unable to load chats.
            </div>
        `;

    }

}

// -----------------------------
// Render
// -----------------------------

export function renderChats(chats) {

    const list = document.getElementById("chat-list");

    list.innerHTML = "";

    if (!chats.length) {

        list.innerHTML = `
            <div class="text-center text-muted py-3">
                No chats yet.
            </div>
        `;

        return;

    }

    chats.forEach(chat => {

        const item = document.createElement("div");

        item.className = "chat-item";

        if (chat.id === currentChatId)
            item.classList.add("active");

        item.dataset.id = chat.id;

        item.innerHTML = `
            💬 ${chat.title}
        `;

        item.addEventListener(
            "click",
            () => {

                currentChatId = chat.id;

                renderChats(chats);

                document.dispatchEvent(
                    new CustomEvent(
                        "chat-selected",
                        {
                            detail: chat.id
                        }
                    )
                );

            }
        );

        list.appendChild(item);

    });

}

// -----------------------------
// New Chat
// -----------------------------

export async function newChat() {

    try {

        const chat = await createChat();

        currentChatId = chat.id;

        await loadChats();

        document.dispatchEvent(
            new CustomEvent(
                "chat-selected",
                {
                    detail: chat.id
                }
            )
        );

    }

    catch (err) {

        console.error(err);

    }

}

export function getCurrentChatId() {

    return currentChatId;

}

// -----------------------------
// Search
// -----------------------------

export function initializeSearch() {

    const input = document.getElementById("chat-search");

    if (!input) return;

    input.addEventListener("input", () => {

        const keyword = input.value
            .trim()
            .toLowerCase();

        const filtered = allChats.filter(chat =>
            chat.title.toLowerCase().includes(keyword)
        );

        renderChats(filtered);

    });

}