export function renderPdf(document) {

    const container =
        document.getElementById("preview-container");

    container.innerHTML = `
        <iframe
            src="${document.file_url}"
            class="w-100 h-100 border-0">
        </iframe>
    `;

}