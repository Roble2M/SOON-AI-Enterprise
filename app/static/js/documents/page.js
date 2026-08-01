import { initializeUpload } from "./upload.js";
import { initializeSearch } from "./search.js";
import { loadDocuments } from "./ui.js";

document.addEventListener("DOMContentLoaded", async () => {

    initializeUpload();

    initializeSearch();

    await loadDocuments();

});