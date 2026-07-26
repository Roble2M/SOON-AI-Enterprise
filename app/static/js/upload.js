// ========================================
// SOON AI Enterprise
// Document Upload
// ========================================

import {
    uploadDocument,
} from "./api.js";

import {
    loadDocuments,
} from "./ui.js";

import {
    showToast,
} from "../common/toast.js";


// ----------------------------------------
// DOM
// ----------------------------------------

function getUploadZone() {

    return document.getElementById(
        "upload-zone"
    );

}

function getBrowseButton() {

    return document.getElementById(
        "browse-btn"
    );

}

function getFileInput() {

    return document.getElementById(
        "file-input"
    );

}

function getProgress() {

    return document.getElementById(
        "upload-progress"
    );

}

function getProgressBar() {

    return document.getElementById(
        "upload-bar"
    );

}

// ----------------------------------------
// Initialize
// ----------------------------------------

export function initializeUpload() {

    const zone = getUploadZone();

    const browse = getBrowseButton();

    const input = getFileInput();

    if (!zone || !browse || !input)
        return;

    browse.addEventListener(
        "click",
        () => input.click()
    );

    input.addEventListener(
        "change",
        async () => {

            if (!input.files.length)
                return;

            await uploadFiles(input.files);

            input.value = "";

        }
    );

    initializeDragAndDrop();

}

// ----------------------------------------
// Upload
// ----------------------------------------

async function uploadFiles(files) {

    showProgress(0);

    try {

        let completed = 0;

        for (const file of files) {

            await uploadDocument(file);

            completed++;

            const percent = Math.round(

                (completed / files.length) * 100

            );

            showProgress(percent);

        }

        showToast(

            "Documents uploaded successfully."

        );

        await loadDocuments();

    }

    catch (err) {

        console.error(err);

        showToast(

            err.message,

            "error"

        );

    }

    finally {

        setTimeout(

            hideProgress,

            800

        );

    }

}

// ----------------------------------------
// Progress
// ----------------------------------------

function showProgress(percent) {

    const progress = getProgress();

    const bar = getProgressBar();

    progress.classList.remove("d-none");

    bar.style.width = percent + "%";

    bar.textContent = percent + "%";

}

function hideProgress() {

    getProgress()

        .classList.add("d-none");

}

// ----------------------------------------
// Drag & Drop
// ----------------------------------------

function initializeDragAndDrop() {

    const zone = getUploadZone();

    if (!zone)
        return;

    zone.addEventListener(
        "dragover",
        e => {

            e.preventDefault();

            zone.classList.add(
                "dragover"
            );

        }
    );

    zone.addEventListener(
        "dragleave",
        () => {

            zone.classList.remove(
                "dragover"
            );

        }
    );

    zone.addEventListener(
        "drop",
        async e => {

            e.preventDefault();

            zone.classList.remove(
                "dragover"
            );

            const files =
                e.dataTransfer.files;

            if (!files.length)
                return;

            await uploadFiles(files);

        }
    );

}