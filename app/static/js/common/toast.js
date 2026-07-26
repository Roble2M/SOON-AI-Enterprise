// ========================================
// SOON AI Enterprise
// Toast Notifications
// ========================================

let container = null;


// ----------------------------------------
// Container
// ----------------------------------------

function getContainer() {

    if (container)
        return container;

    container = document.createElement("div");

    container.id = "toast-container";

    container.style.position = "fixed";
    container.style.top = "20px";
    container.style.right = "20px";
    container.style.zIndex = "9999";

    document.body.appendChild(container);

    return container;

}


// ----------------------------------------
// Toast
// ----------------------------------------

export function showToast(

    message,

    type = "success",

    duration = 3000,

) {

    const toast =
        document.createElement("div");

    toast.className =
        `soon-toast ${type}`;

    toast.textContent = message;

    Object.assign(
        toast.style,
        {

            minWidth: "260px",

            marginBottom: "12px",

            padding: "14px 18px",

            borderRadius: "12px",

            color: "#fff",

            fontWeight: "600",

            boxShadow:
                "0 8px 24px rgba(0,0,0,.18)",

            opacity: "0",

            transform:
                "translateX(40px)",

            transition:
                ".25s",

        }
    );

    switch (type) {

        case "success":

            toast.style.background =
                "#10b981";

            break;

        case "error":

            toast.style.background =
                "#ef4444";

            break;

        case "warning":

            toast.style.background =
                "#f59e0b";

            break;

        default:

            toast.style.background =
                "#2563eb";

    }

    getContainer()
        .appendChild(toast);

    requestAnimationFrame(() => {

        toast.style.opacity = "1";

        toast.style.transform =
            "translateX(0)";

    });

    setTimeout(() => {

        toast.style.opacity = "0";

        toast.style.transform =
            "translateX(40px)";

        setTimeout(() => {

            toast.remove();

        }, 250);

    }, duration);

}