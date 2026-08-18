// ========================================
// SOON AI Enterprise
// Chat Controller
// ========================================

import {
    createChat,
    getChats,
    getChatHistory,
    sendMessage,
    renameChat,
    deleteChat
} from "./chat_api.js";


import {
    renderChats,
    renderMessages,
    appendMessage,
    appendAssistantResponse,
    setChatTitle,
    showTyping,
    hideTyping,
    setSending,
    clearInput,
    getInputValue,
    focusInput,
    initializeInputResize,
    filterChats
} from "./chat_ui.js";


// ========================================
// State
// ========================================

let chats = [];

let activeChatId = null;

let sending = false;


// ========================================
// DOM
// ========================================

const newChatButton =
    document.getElementById(
        "newChatButton"
    );


const renameChatButton =
    document.getElementById(
        "renameChatButton"
    );


const deleteChatButton =
    document.getElementById(
        "deleteChatButton"
    );


const sendButton =
    document.getElementById(
        "sendButton"
    );


const messageInput =
    document.getElementById(
        "messageInput"
    );


const chatList =
    document.getElementById(
        "chatList"
    );


const chatSearch =
    document.getElementById(
        "chatSearch"
    );


// ========================================
// Initialize
// ========================================

async function initialize() {

    console.log(
        "SOON AI Chat initializing..."
    );


    initializeInputResize();


    registerEvents();


    try {

        await loadChats();

    }

    catch (error) {

        console.error(
            "Chat initialization failed:",
            error
        );

    }


    focusInput();

}


// ========================================
// Register Events
// ========================================

function registerEvents() {


    // ------------------------------------
    // New Chat
    // ------------------------------------

    if (newChatButton) {

        newChatButton.addEventListener(
            "click",
            createNewChat
        );

    }


    // ------------------------------------
    // Send
    // ------------------------------------

    if (sendButton) {

        sendButton.addEventListener(
            "click",
            sendCurrentMessage
        );

    }


    // ------------------------------------
    // Enter
    // ------------------------------------

    if (messageInput) {

        messageInput.addEventListener(
            "keydown",
            event => {

                if (
                    event.key === "Enter" &&
                    !event.shiftKey
                ) {

                    event.preventDefault();

                    sendCurrentMessage();

                }

            }
        );

    }


    // ------------------------------------
    // Chat List
    // ------------------------------------

    if (chatList) {

        chatList.addEventListener(
            "click",
            event => {

                const item =
                    event.target.closest(
                        ".chat-item"
                    );


                if (!item)
                    return;


                const id =
                    Number(item.dataset.id);


                if (!id)
                    return;


                openChat(id);

            }
        );

    }


    // ------------------------------------
    // Rename
    // ------------------------------------

    if (renameChatButton) {

        renameChatButton.addEventListener(
            "click",
            renameCurrentChat
        );

    }


    // ------------------------------------
    // Delete
    // ------------------------------------

    if (deleteChatButton) {

        deleteChatButton.addEventListener(
            "click",
            deleteCurrentChat
        );

    }


    // ------------------------------------
    // Search
    // ------------------------------------

    if (chatSearch) {

        chatSearch.addEventListener(
            "input",
            () => {

                filterChats(
                    chatSearch.value
                );

            }
        );

    }

}


// ========================================
// Load Chats
// ========================================

async function loadChats() {

    chats =
        await getChats();


    renderChats(
        chats,
        activeChatId
    );


    if (chats.length > 0) {

        await openChat(
            chats[0].id
        );

    }

}


// ========================================
// Create New Chat
// ========================================

async function createNewChat() {

    try {

        const chat =
            await createChat(
                "New Chat"
            );


        chats.unshift(chat);


        activeChatId =
            chat.id;


        renderChats(
            chats,
            activeChatId
        );


        setChatTitle(
            chat.title
        );


        renderMessages([]);


        focusInput();

    }

    catch (error) {

        console.error(error);

        alert(
            `Unable to create chat: ${error.message}`
        );

    }

}


// ========================================
// Open Chat
// ========================================

async function openChat(
    chatId
) {

    try {

        activeChatId =
            Number(chatId);


        const chat =
            await getChat(
                activeChatId
            );


        setChatTitle(
            chat.title
        );


        renderChats(
            chats,
            activeChatId
        );


        const history =
            await getChatHistory(
                activeChatId
            );


        renderMessages(
            history
        );


        focusInput();

    }

    catch (error) {

        console.error(error);

        alert(
            `Unable to load chat: ${error.message}`
        );

    }

}


// ========================================
// Send Message
// ========================================

async function sendCurrentMessage() {

    if (sending)
        return;


    const prompt =
        getInputValue();


    if (!prompt)
        return;


    // ------------------------------------
    // Create Chat if necessary
    // ------------------------------------

    if (!activeChatId) {

        try {

            const chat =
                await createChat(
                    "New Chat"
                );


            chats.unshift(chat);


            activeChatId =
                chat.id;


            renderChats(
                chats,
                activeChatId
            );


            setChatTitle(
                chat.title
            );

        }

        catch (error) {

            console.error(error);

            alert(
                `Unable to create chat: ${error.message}`
            );

            return;

        }

    }


    // ------------------------------------
    // User Message
    // ------------------------------------

    appendMessage(
        "user",
        prompt
    );


    clearInput();


    sending = true;

    setSending(true);

    showTyping();


    try {

        const result =
            await sendMessage(
                activeChatId,
                prompt
            );


        hideTyping();


        appendAssistantResponse(
            result
        );


        // --------------------------------
        // Update chat list
        // --------------------------------

        const currentChat =
            chats.find(
                chat =>
                    Number(chat.id) ===
                    Number(activeChatId)
            );


        if (currentChat) {

            currentChat.updated_at =
                new Date().toISOString();

        }


        renderChats(
            chats,
            activeChatId
        );


        // --------------------------------
        // Dashboard Event
        // --------------------------------

        window.dispatchEvent(

            new CustomEvent(
                "soon-ai:chat-message",
                {
                    detail: result
                }
            )

        );

    }

    catch (error) {

        console.error(error);

        hideTyping();


        appendMessage(
            "assistant",
            `⚠️ ${error.message}`
        );

    }

    finally {

        sending = false;

        setSending(false);

        focusInput();

    }

}


// ========================================
// Rename Current Chat
// ========================================

async function renameCurrentChat() {

    if (!activeChatId) {

        alert(
            "Please select a chat first."
        );

        return;

    }


    const current =
        chats.find(
            chat =>
                Number(chat.id) ===
                Number(activeChatId)
        );


    const currentTitle =
        current?.title ||
        "New Chat";


    const title =
        prompt(
            "Enter new chat name:",
            currentTitle
        );


    if (title === null)
        return;


    const cleanTitle =
        title.trim();


    if (!cleanTitle)
        return;


    try {

        const updated =
            await renameChat(
                activeChatId,
                cleanTitle
            );


        const index =
            chats.findIndex(
                chat =>
                    Number(chat.id) ===
                    Number(activeChatId)
            );


        if (index !== -1) {

            chats[index] =
                updated;

        }


        setChatTitle(
            updated.title
        );


        renderChats(
            chats,
            activeChatId
        );

    }

    catch (error) {

        console.error(error);

        alert(
            `Unable to rename chat: ${error.message}`
        );

    }

}


// ========================================
// Delete Current Chat
// ========================================

async function deleteCurrentChat() {

    if (!activeChatId) {

        alert(
            "Please select a chat first."
        );

        return;

    }


    const confirmed =
        confirm(
            "Delete this chat?"
        );


    if (!confirmed)
        return;


    try {

        await deleteChat(
            activeChatId
        );


        chats =
            chats.filter(
                chat =>
                    Number(chat.id) !==
                    Number(activeChatId)
            );


        activeChatId =
            null;


        renderChats(
            chats,
            null
        );


        if (chats.length > 0) {

            await openChat(
                chats[0].id
            );

        }

        else {

            setChatTitle(
                "New Chat"
            );

            renderMessages([]);

        }

    }

    catch (error) {

        console.error(error);

        alert(
            `Unable to delete chat: ${error.message}`
        );

    }

}


// ========================================
// Start
// ========================================

initialize();