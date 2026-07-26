// ========================================
// SOON AI Documents
// Page Controller
// ========================================

import {
    initializeUpload,
} from "./upload.js";

import {
    loadDocuments,
} from "./ui.js";


// ----------------------------------------
// Startup
// ----------------------------------------

window.addEventListener(

    "DOMContentLoaded",

    async () => {

        console.log(
            "Documents Center Loaded"
        );

        initializeUpload();

        await loadDocuments();

    }

);

