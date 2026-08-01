// ========================================
// SOON AI Enterprise
// Delete Document
// ========================================

let deleteCallback = null;

// ----------------------------------------
// Initialize
// ----------------------------------------

export function initializeDelete() {

    const deleteButton =
        document.getElementById("modalDelete");

    const cancelButton =
        document.getElementById("cancelDelete");

    const confirmButton =
        document.getElementById("confirmDelete");

    if (deleteButton) {

        deleteButton.addEventListener(
            "click",
            showConfirmation
        );

    }

    if (cancelButton) {

        cancelButton.addEventListener(
            "click",
            hideConfirmation
        );

    }

    if (confirmButton) {

        confirmButton.addEventListener(
            "click",
            () => {

                if (deleteCallback) {

                    deleteCallback();

                }

            }
        );

    }

}

// ----------------------------------------
// Show
// ----------------------------------------

export function openDeleteConfirmation(
    documentName,
    callback
) {

    deleteCallback = callback;

    document.getElementById(
        "deleteDocumentName"
    ).textContent = documentName;

    showConfirmation();

}

// ----------------------------------------
// UI
// ----------------------------------------

function showConfirmation() {

    document.getElementById(
        "deleteConfirmation"
    ).style.display = "block";

}

function hideConfirmation() {

    document.getElementById(
        "deleteConfirmation"
    ).style.display = "none";

}