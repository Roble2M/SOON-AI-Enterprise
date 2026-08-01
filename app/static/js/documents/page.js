import { initializeUpload } from "./upload.js";
import { initializeSearch } from "./search.js";
import { loadDocuments } from "./ui.js";
import { initializePreview } from "./preview.js";
import { initializeDetails } from "./details.js";
import { initializeDelete } from "./delete.js";

document.addEventListener("DOMContentLoaded", async () => {

    initializeUpload();

    initializeSearch();

    initializePreview();

    initializeDetails();

    initializeDelete();

    await loadDocuments();

});