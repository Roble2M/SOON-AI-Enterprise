// ========================================
// SOON AI Enterprise
// Document Search
// ========================================

export function initializeSearch() {

    const input = document.getElementById("documentSearch");

    if (!input) {
        console.warn("Search input not found");
        return;
    }

    input.addEventListener("input", () => {

        const keyword = input.value.trim().toLowerCase();

        document.querySelectorAll(".document-card").forEach(card => {

            const title = card
                .querySelector(".document-title")
                ?.textContent
                .trim()
                .toLowerCase() || "";

            card.style.display = title.includes(keyword)
                ? ""
                : "none";

        });

    });

    console.log("Search initialized");

}