import { initializeUpload } from "./upload.js";
import { loadDocuments } from "./ui.js";

document.addEventListener("DOMContentLoaded", async () => {
    initializeUpload();
    await loadDocuments();
});