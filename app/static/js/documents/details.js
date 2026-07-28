// ========================================
// SOON AI Enterprise
// Feature: Document Details
// Sprint: 4.3
// ========================================

import { getDocument } from "./api.js";
import { showToast } from "../common/toast.js";
import { downloadDocument } from "./api.js";

// ----------------------------------------
// Open Details
// ----------------------------------------

export async function openDocumentDetails(documentId) {

    try {

        currentDocument = await getDocument(documentId);

        populateDetails(currentDocument);

        openModal();

    } catch (error) {

        console.error(error);

        showToast(
            "Unable to load document.",
            "error"
        );

    }

}

// ----------------------------------------
// Load Document
// ----------------------------------------

async function currentDocument = await getDocument(documentId); {

    // API implementation
    // will be added next phase

    return {

        id: documentId,

        filename: "",

        original_name: "",

        file_type: "",

        file_size: 0,

        status: "",

        created_at: ""
        
        renderPreview(document);

    };

}

// ----------------------------------------
// Populate UI
// ----------------------------------------

import {
    formatFileSize,
    formatDate
} from "../common/utils.js";

function populateDetails(document) {

    document.getElementById(
        "document-title"
    ).textContent =
        document.original_name;

    document.getElementById(
        "document-type"
    ).textContent =
        document.file_type.toUpperCase();

    document.getElementById(
        "document-size"
    ).textContent =
        formatFileSize(document.file_size);

    document.getElementById(
        "document-date"
    ).textContent =
        formatDate(document.created_at);

    document.getElementById(
        "document-status"
    ).textContent =
        document.status;

}

// ----------------------------------------
// Modal
// ----------------------------------------

function openModal() {

    const modalElement =
        document.getElementById("previewModal");

    const modal =
        new bootstrap.Modal(modalElement);

    modal.show();

}

// ----------------------------------------
// DownLoad Document
// ----------------------------------------




const downloadButton =
    document.getElementById("download-button");

downloadButton.onclick = async () => {

    try {

        await downloadDocument(currentDocument.id);

    } catch (error) {

        console.error(error);

        alert("Download failed.");

    }

};