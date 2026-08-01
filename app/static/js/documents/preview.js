// ========================================
// SOON AI Enterprise
// Preview Module
// ========================================

import { getDocument } from "./api.js";

export function initializePreview() {

    document
        .querySelectorAll(".preview-btn")
        .forEach(button => {

            button.addEventListener("click", async () => {

                try {

                    const id = button.dataset.id;

                    const document =
                        await getDocument(id);

                    if (!document.file_url) {

                        alert(
                            "Preview unavailable."
                        );

                        return;

                    }

                    window.open(
                        document.file_url,
                        "_blank"
                    );

                }

                catch (error) {

                    console.error(error);

                    alert(
                        "Unable to preview document."
                    );

                }

            });

        });

}