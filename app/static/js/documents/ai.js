// ========================================
// SOON AI Enterprise
// AI Summary
// ========================================

async function requestSummary(documentId) {

    const response = await fetch(
        `/api/document-ai/summary/${documentId}`
    );

    if (!response.ok) {

        throw new Error(
            "Unable to generate summary."
        );

    }

    return await response.json();

}


// ----------------------------------------
// Initialize
// ----------------------------------------

export function initializeAI() {

    const button =
        document.getElementById("modalAI");

    if (!button)
        return;

    button.addEventListener(

        "click",

        async () => {

            // Document-ka hadda ku jira Details Modal
            const documentId =
                button.dataset.id;

            if (!documentId)
                return;

            try {

                button.disabled = true;

                button.innerHTML =
                    `<span class="spinner-border spinner-border-sm"></span> Generating...`;

               const result =
    await requestSummary(documentId);

console.log(result);

document.getElementById(
    "aiSummaryContent"
).textContent =
    result.summary;

console.log(
    document.getElementById("aiSummaryContent").textContent
);

document.getElementById(
    "aiSummaryContainer"
).style.display = "block";

            }

            catch (error) {

                console.error(error);

                alert(
                    "Unable to generate summary."
                );

            }

            finally {

                button.disabled = false;

                button.innerHTML =
                    `<i class="bi bi-stars"></i> AI Summary`;

            }

        }

    );

}