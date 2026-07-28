// ========================================
// SOON AI Enterprise
// Documents API
// ========================================

const API_URL = "/api/documents";


// ----------------------------------------
// Get All Documents
// ----------------------------------------

export async function getDocuments() {

    const response = await fetch(API_URL);

    if (!response.ok) {

        throw new Error(
            "Failed to load documents."
        );

    }

    return await response.json();

}


// ----------------------------------------
// Upload Document
// ----------------------------------------

export async function uploadDocument(file) {

    const formData = new FormData();

    formData.append(
        "file",
        file
    );

    const response = await fetch(
        API_URL,
        {
            method: "POST",
            body: formData,
        }
    );

    if (!response.ok) {

        const message =
            await response.text();

        throw new Error(
            message || "Upload failed."
        );

    }

    return await response.json();

}


// ----------------------------------------
// Get One Document
// ----------------------------------------

export async function getDocument(id) {

    const response = await fetch(
        `${API_URL}/${id}`
    );

    if (!response.ok) {

        throw new Error(
            "Document not found."
        );

    }

    return await response.json();

}


// ----------------------------------------
// Delete Document
// ----------------------------------------

export async function deleteDocument(id) {

    const response = await fetch(
        `${API_URL}/${id}`,
        {
            method: "DELETE",
        }
    );

    if (!response.ok) {

        throw new Error(
            "Unable to delete document."
        );

    }

    return await response.json();

}

// ----------------------------------------
// Download Document
// ----------------------------------------


export async function downloadDocument(id) {

    const response = await fetch(
        `/api/documents/${id}`
    );

    if (!response.ok) {
        throw new Error("Unable to download document.");
    }

    const document = await response.json();

    window.open(document.file_url, "_blank");

}