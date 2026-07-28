export function renderImage(document) {

    const container =
        document.getElementById("preview-container");

    container.innerHTML = `
        <img
            src="${document.file_url}"
            class="img-fluid rounded"
            style="max-height:100%; max-width:100%;">
    `;

}