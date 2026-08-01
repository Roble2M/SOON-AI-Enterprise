import { initializeUpload } from "./upload.js";
import { initializeSearch } from "./search.js";
import { loadDocuments } from "./ui.js";
import { initializePreview } from "./preview.js";
import { initializeDetails } from "./details.js";

document.addEventListener("DOMContentLoaded", async () => {

    initializeUpload();

    initializeSearch();

    initializePreview();

    initializeDetails();

    await loadDocuments();

});