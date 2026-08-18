// ========================================
// SOON AI Enterprise
// Chat API
// ========================================

const API_BASE = "/api/chat";


// ----------------------------------------
// Create Chat
// ----------------------------------------

export async function createChat(title = "New Chat") {

    const response = await fetch(API_BASE, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            title: title
        })

    });

    if (!response.ok) {

        const error = await readError(response);

        throw new Error(error);

    }

    return await response.json();
}


// ----------------------------------------
// List Chats
// ----------------------------------------

export async function getChats() {

    const response = await fetch(API_BASE);

    if (!response.ok) {

        const error = await readError(response);

        throw new Error(error);

    }

    return await response.json();
}


// ----------------------------------------
// Get Chat
// ----------------------------------------

export async function getChat(chatId) {

    const response = await fetch(
        `${API_BASE}/${chatId}`
    );

    if (!response.ok) {

        const error = await readError(response);

        throw new Error(error);

    }

    return await response.json();
}


// ----------------------------------------
// Get History
// ----------------------------------------

export async function getChatHistory(chatId) {

    const response = await fetch(
        `${API_BASE}/${chatId}/history`
    );

    if (!response.ok) {

        const error = await readError(response);

        throw new Error(error);

    }

    return await response.json();
}


// ----------------------------------------
// Send Message
// ----------------------------------------

export async function sendMessage(
    chatId,
    prompt,
    documentId = null
) {

    const response = await fetch(
        `${API_BASE}/${chatId}/message`,
        {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                prompt: prompt,

                document_id: documentId

            })

        }
    );

    if (!response.ok) {

        const error = await readError(response);

        throw new Error(error);

    }

    return await response.json();
}


// ----------------------------------------
// Rename Chat
// ----------------------------------------

export async function renameChat(
    chatId,
    title
) {

    const response = await fetch(
        `${API_BASE}/${chatId}`,
        {

            method: "PUT",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                title: title
            })

        }
    );

    if (!response.ok) {

        const error = await readError(response);

        throw new Error(error);

    }

    return await response.json();
}


// ----------------------------------------
// Delete Chat
// ----------------------------------------

export async function deleteChat(chatId) {

    const response = await fetch(
        `${API_BASE}/${chatId}`,
        {
            method: "DELETE"
        }
    );

    if (!response.ok) {

        const error = await readError(response);

        throw new Error(error);

    }

    return await response.json();
}


// ----------------------------------------
// Error Handler
// ----------------------------------------

async function readError(response) {

    try {

        const data = await response.json();

        return (
            data.detail ||
            data.error ||
            data.message ||
            `Request failed (${response.status})`
        );

    }

    catch {

        return `Request failed (${response.status})`;

    }

}