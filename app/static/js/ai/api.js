// ===============================
// SOON AI API Client
// ===============================

const API = "/api";

// ----------------------------
// Chat Sessions
// ----------------------------

export async function getChats() {

    const response = await fetch(`${API}/chats`);

    if (!response.ok)
        throw new Error("Unable to load chats.");

    return await response.json();
}


export async function createChat(title = "New Chat") {

    const response = await fetch(`${API}/chats`, {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            title
        }),

    });

    if (!response.ok)
        throw new Error("Unable to create chat.");

    return await response.json();
}


export async function getChat(chatId) {

    const response = await fetch(
        `${API}/chats/${chatId}`
    );

    if (!response.ok)
        throw new Error("Unable to load chat.");

    return await response.json();
}


export async function renameChat(chatId, title) {

    const response = await fetch(
        `${API}/chats/${chatId}`,
        {

            method: "PUT",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                title
            }),

        }
    );

    if (!response.ok)
        throw new Error("Unable to rename chat.");

    return await response.json();
}


export async function deleteChat(chatId) {

    const response = await fetch(
        `${API}/chats/${chatId}`,
        {
            method: "DELETE"
        }
    );

    if (!response.ok)
        throw new Error("Unable to delete chat.");

    return await response.json();
}


// ----------------------------
// Messages
// ----------------------------

export async function sendMessage(
    chatId,
    prompt,
    documentId = null,
) {

    const response = await fetch(
        `${API}/chats/${chatId}/message`,
        {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
    prompt,
    document_id: documentId,
}),

        }
    );

    if (!response.ok)
        throw new Error("Unable to send message.");

    return await response.json();
}

// ----------------------------
// Upload Attachment
// ----------------------------

export async function uploadAttachment(file) {

    const formData = new FormData();

    formData.append("file", file);

    const response = await fetch(
        `${API}/documents`,
        {
            method: "POST",
            body: formData,
        }
    );

    if (!response.ok)
        throw new Error("Unable to upload document.");

    return await response.json();

}