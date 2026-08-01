// ========================================
// SOON AI Documents
// Search
// ========================================

export function initializeSearch() {

    const input = document.getElementById("documentSearch");

    if (!input)
        return;

    input.addEventListener("input", () => {

        const keyword = input.value.trim().toLowerCase();

        document.querySelectorAll(".document-card").forEach(card => {

            const title = card
                .querySelector(".document-title")
                ?.textContent
                .toLowerCase() || "";

            card.style.display =
                title.includes(keyword) ? "" : "none";

        });

    });

}