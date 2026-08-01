import { initializeUpload } from "./upload.js";
import { initializeSearch } from "./search.js";
import { loadDocuments } from "./ui.js";
import { initializePreview } from "./preview.js";

document.addEventListener("DOMContentLoaded", async () => {

    initializeUpload();

    initializeSearch();

    initializePreview();

    await loadDocuments();

});