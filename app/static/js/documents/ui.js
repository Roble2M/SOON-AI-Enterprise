// ========================================
// SOON AI Documents
// UI
// ========================================

import {
    getDocuments,
} from "./api.js";


// ----------------------------------------
// DOM
// ----------------------------------------

function getTable() {

    return document.getElementById(
        "documents-table"
    );

}

function getCount() {

    return document.getElementById(
        "document-count"
    );

}

function getStorage() {

    return document.getElementById(
        "storage-used"
    );

}


// ----------------------------------------
// Load Documents
// ----------------------------------------

export async function loadDocuments() {

    try {

        const documents =
            await getDocuments();

        renderDocuments(documents);

    }

    catch (err) {

        console.error(err);

    }

}

// ----------------------------------------
// Render
// ----------------------------------------

function renderDocuments(documents) {

    const table = getTable();

    if (!table)
        return;

    table.innerHTML = "";

    if (!documents.length) {

        table.innerHTML = `

            <tr>

                <td colspan="6">

                    <div class="empty-state">

                        <div class="empty-icon">

                            📄

                        </div>

                        <h5>

                            No documents found

                        </h5>

                        <p>

                            Upload your first document.

                        </p>

                    </div>

                </td>

            </tr>

        `;

        updateStats([]);

        return;

    }

    documents.forEach(doc => {

        table.appendChild(

            createRow(doc)

        );

    });

    updateStats(documents);

}

// ----------------------------------------
// Row
// ----------------------------------------

function createRow(doc) {

    const tr =
        document.createElement("tr");

    tr.innerHTML = `

        <td>

            ${doc.original_name}

        </td>

        <td>

            ${doc.file_type}

        </td>

        <td>

            ${formatSize(doc.file_size)}

        </td>

        <td>

            <span class="status-badge status-uploaded">

                ${doc.status}

            </span>

        </td>

        <td>

            ${formatDate(doc.created_at)}

        </td>

        <td>

            <button
                class="btn btn-sm btn-outline-primary">

                Preview

            </button>

        </td>

    `;

    return tr;

}


// ----------------------------------------
// Stats
// ----------------------------------------

function updateStats(documents) {

    getCount().textContent =
        documents.length;

    const total =
        documents.reduce(

            (sum, doc) =>

                sum + doc.file_size,

            0

        );

    getStorage().textContent =
        formatSize(total);

}

// ----------------------------------------
// Helpers
// ----------------------------------------

function formatSize(bytes) {

    if (!bytes)
        return "0 MB";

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

