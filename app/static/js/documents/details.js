// ========================================
// SOON AI Enterprise
// Document Details
// ========================================

import {
    getDocument,
    deleteDocument
} from "./api.js";

let currentDocument = null;

// ----------------------------------------
// Initialize
// ----------------------------------------

export function initializeDetails() {

    document
        .querySelectorAll(".details-btn")
        .forEach(button => {

            button.addEventListener("click", async () => {

                const id = button.dataset.id;

                await openDetails(id);

            });

        });

    const closeButton =
        document.getElementById("closeModal");

    if (closeButton) {

        closeButton.addEventListener(
            "click",
            closeModal
        );

    }

    const overlay =
        document.getElementById("modalOverlay");

    if (overlay) {

        overlay.addEventListener("click", e => {

            if (e.target === overlay) {

                closeModal();

            }

        });

    }

const confirmDelete =
    document.getElementById("confirmDelete");

if (confirmDelete) {

    confirmDelete.addEventListener(
        "click",
        handleDelete
    );

}

}

// ----------------------------------------
// Open
// ----------------------------------------

async function openDetails(id) {

    try {

        currentDocument =
    await getDocument(id);

console.log(currentDocument);

populateModal(currentDocument);
        
openModal();

    }

    catch (error) {

        console.error(error);

        alert("Unable to load document.");

    }

}

// ----------------------------------------
// Populate
// ----------------------------------------

function populateModal(doc) {

     console.log("DOC =", doc);
    console.log("DOC ID =", doc.id);

    document.getElementById("modalTitle").textContent =
        doc.original_name;

  const aiButton = document.getElementById("modalAI");

console.log("AI Button =", aiButton);

console.log("Document ID =", doc.id);

aiButton.dataset.id = String(doc.id);

console.log("Dataset after =", aiButton.dataset.id);

    document.getElementById("detailType").textContent =
        doc.file_type.toUpperCase();

    document.getElementById("detailSize").textContent =
        formatSize(doc.file_size);

    document.getElementById("detailDate").textContent =
        formatDate(doc.created_at);

    document.getElementById("detailStatus").textContent =
        doc.status;

document
    .getElementById("aiSummaryContainer")
    .style.display = "none";

document
    .getElementById("aiSummaryContent")
    .textContent = "";

}

// ----------------------------------------
// Modal
// ----------------------------------------

function openModal() {

    document
        .getElementById("modalOverlay")
        .style.display = "flex";

}

function closeModal() {

    document
        .getElementById("modalOverlay")
        .style.display = "none";

    document
        .getElementById("aiSummaryContainer")
        .style.display = "none";

    document
        .getElementById("aiSummaryContent")
        .textContent = "";

}
// ----------------------------------------
// Delete
// ----------------------------------------

async function handleDelete() {

    if (!currentDocument)
        return;

    try {

        await deleteDocument(
            currentDocument.id
        );

        closeModal();

        location.reload();

    }

    catch (error) {

        console.error(error);

        alert(
            "Unable to delete document."
        );

    }

}

// ----------------------------------------
// Helpers
// ----------------------------------------

function formatSize(bytes) {

    return (
        bytes /
        1024 /
        1024
    ).toFixed(2) + " MB";

}

function formatDate(date) {

    return new Date(date)
        .toLocaleDateString();

}