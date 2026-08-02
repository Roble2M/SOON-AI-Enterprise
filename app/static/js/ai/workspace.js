// ========================================
// SOON AI Workspace
// ========================================

import {
    loadChats,
    newChat,
    getCurrentChatId,
    initializeSearch,
} from "./sidebar.js";

import {
    loadConversation,
    sendCurrentMessage,
} from "./messages.js";

import {
    bindChatActions,
    initializeAttachment,
} from "./actions.js";

// ----------------------------------------
// Startup
// ----------------------------------------

window.addEventListener(
    "DOMContentLoaded",
    async () => {

        // Load sidebar
        await loadChats();
        initializeSearch();

        bindChatActions();
        initializeAttachment();
        // New Chat button
        document
            .getElementById("new-chat-btn")
            .addEventListener(
                "click",
                async () => {

                    await newChat();

                }
            );

        // Chat selected from sidebar
        document.addEventListener(
    "chat-selected",
    async (e) => {

        console.log("Chat selected:", e.detail);

        await loadConversation(e.detail);

    }
);

        // Send button
        document
            .getElementById("send-btn")
            .addEventListener(
                "click",
                async () => {

                    const chatId = getCurrentChatId();

                    if (!chatId) {

                        alert("Please create or select a chat.");

                        return;

                    }

                    await sendCurrentMessage(chatId);

                }
            );

        // Press Enter to send
        document
            .getElementById("prompt")
            .addEventListener(
                "keydown",
                async (e) => {

                    if (
                        e.key === "Enter" &&
                        !e.shiftKey
                    ) {

                        e.preventDefault();

                        const chatId = getCurrentChatId();

                        if (!chatId)
                            return;

                        await sendCurrentMessage(chatId);

                    }

                }
            );

    }
);