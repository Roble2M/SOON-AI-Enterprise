export function renderUnsupported() {

    const container =
        document.getElementById("preview-container");

    container.innerHTML = `
        <div class="text-center text-muted">

            <i class="bi bi-file-earmark fs-1"></i>

            <p class="mt-3">

                Preview is not available for this file type.

            </p>

        </div>
    `;

}