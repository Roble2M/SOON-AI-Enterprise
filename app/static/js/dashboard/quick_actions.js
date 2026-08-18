// =========================================================
// SOON AI Enterprise
// Dashboard Quick Actions
// =========================================================

document.addEventListener(
    "DOMContentLoaded",
    () => {

        initializeQuickActions();

    }
);


function initializeQuickActions() {

    const actions =
        document.querySelectorAll(
            "[data-dashboard-action]"
        );

    actions.forEach(action => {

        action.addEventListener(
            "click",
            () => {

                console.log(
                    "Dashboard action:",
                    action.dataset.dashboardAction
                );

            }
        );

    });

}