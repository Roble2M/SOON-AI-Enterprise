// ========================================
// SOON AI Enterprise
// Upload
// ========================================

import { uploadDocument } from "./api.js";
import { loadDocuments } from "./ui.js";

// ----------------------------------------
// Initialize
// ----------------------------------------

export function initializeUpload() {

    const input =
        document.getElementById("fileInput");

    const browse =
        document.getElementById("browseButton");

    console.log("Upload initialized");
    console.log(input);
    console.log(browse);

    if (!input || !browse)
        return;

 browse.addEventListener("click", () => {

    console.log("Browse button clicked");

    input.click();

    console.log("input.click() executed");

});

    input.addEventListener("change", async () => {

        if (!input.files.length)
            return;

        try {

            browse.disabled = true;
            browse.innerHTML =
                "Uploading...";

            for (const file of input.files) {

                await uploadDocument(file);

            }

            await loadDocuments();

        }

        catch (err) {

            console.error(err);

            alert(err.message);

        }

        finally {

            browse.disabled = false;
            browse.innerHTML =
                "Browse Files";

            input.value = "";

        }

    });

}