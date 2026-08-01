// ========================================
// SOON AI Enterprise
// Document Details
// ========================================

import { getDocument } from "./api.js";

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

}

// ----------------------------------------
// Open
// ----------------------------------------

async function openDetails(id) {

    try {

        currentDocument =
            await getDocument(id);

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

    document.getElementById("modalTitle").textContent =
        doc.original_name;

    document.getElementById("detailType").textContent =
        doc.file_type.toUpperCase();

    document.getElementById("detailSize").textContent =
        formatSize(doc.file_size);

    document.getElementById("detailDate").textContent =
        formatDate(doc.created_at);

    document.getElementById("detailStatus").textContent =
        doc.status;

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