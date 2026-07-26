// ========================================
// SOON AI Enterprise
// Common Utilities
// ========================================

// ----------------------------------------
// Format File Size
// ----------------------------------------

export function formatFileSize(bytes) {

    if (!bytes)
        return "0 MB";

    const mb = bytes / 1024 / 1024;

    return `${mb.toFixed(2)} MB`;

}

// ----------------------------------------
// Format Date
// ----------------------------------------

export function formatDate(date) {

    return new Date(date).toLocaleString();

}

// ----------------------------------------
// Escape HTML
// ----------------------------------------

export function escapeHtml(text) {

    const div = document.createElement("div");

    div.textContent = text;

    return div.innerHTML;

}

// ----------------------------------------
// Generate Random ID
// ----------------------------------------

export function uuid() {

    return crypto.randomUUID();

}