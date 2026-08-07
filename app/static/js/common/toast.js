// ----------------------------------------
// Bootstrap Toast Utility
// ----------------------------------------

export function showToast(message, type = "success") {

    const containerId = "toastContainer";

    let container = document.getElementById(containerId);

    if (!container) {

        container = document.createElement("div");

        container.id = containerId;

        container.className =
            "toast-container position-fixed top-0 end-0 p-3";

        container.style.zIndex = "9999";

        document.body.appendChild(container);

    }

    const toast = document.createElement("div");

    toast.className =
        `toast align-items-center text-bg-${type} border-0`;

    toast.role = "alert";

    toast.innerHTML = `

        <div class="d-flex">

            <div class="toast-body">

                ${message}

            </div>

            <button
                type="button"
                class="btn-close btn-close-white me-2 m-auto"
                data-bs-dismiss="toast">
            </button>

        </div>

    `;

    container.appendChild(toast);

    const bsToast = new bootstrap.Toast(toast, {
        delay: 3000,
    });

    bsToast.show();

    toast.addEventListener("hidden.bs.toast", () => {
        toast.remove();
    });

}