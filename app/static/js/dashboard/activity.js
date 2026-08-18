// =========================================================
// SOON AI Enterprise
// Dashboard Activity
// Live Activity Refresh
// =========================================================

let dashboardActivityTimer = null;


// ---------------------------------------------------------
// Load Dashboard Activity
// ---------------------------------------------------------

async function loadDashboardActivity() {

    const container =
        document.getElementById(
            "dashboardActivityList"
        );

    if (!container) return;

    try {

        const response =
            await fetch(
                "/api/dashboard/activity?limit=20",
                {
                    headers: {
                        "Accept": "application/json"
                    },
                    credentials: "same-origin",
                    cache: "no-store"
                }
            );

        if (!response.ok) {
            throw new Error(
                `Activity request failed: ${response.status}`
            );
        }

        const result =
            await response.json();

        const activities =
            result.activities ||
            result.data ||
            [];

        renderDashboardActivity(
            container,
            activities
        );

    } catch (error) {

        console.error(
            "Dashboard activity error:",
            error
        );

        container.innerHTML = `
            <div class="alert alert-danger mb-0">
                Unable to load recent activity.
            </div>
        `;
    }
}


// ---------------------------------------------------------
// Render Activity
// ---------------------------------------------------------

function renderDashboardActivity(
    container,
    activities
) {

    if (!activities.length) {

        container.innerHTML = `
            <div class="text-center text-muted py-4">
                <i class="bi bi-clock-history fs-3 d-block mb-2"></i>
                No recent activity.
            </div>
        `;

        return;
    }

    container.innerHTML = "";

    activities.forEach(activity => {

        const item =
            document.createElement("div");

        item.className =
            "d-flex align-items-start mb-4";

        const icon =
            escapeHTML(
                activity.icon ||
                "bi-activity"
            );

        const title =
            escapeHTML(
                activity.title ||
                "Activity"
            );

        const description =
            escapeHTML(
                activity.description ||
                ""
            );

        const date =
            formatActivityDate(
                activity.created_at
            );

        item.innerHTML = `

            <div
                class="rounded-circle
                       bg-primary-subtle
                       text-primary
                       d-flex
                       align-items-center
                       justify-content-center
                       me-3"
                style="
                    width:42px;
                    height:42px;
                    min-width:42px;
                "
            >
                <i class="bi ${icon}"></i>
            </div>

            <div class="flex-grow-1">

                <div class="fw-semibold">
                    ${title}
                </div>

                <div class="text-muted small">
                    ${description}
                </div>

                <small class="text-muted">
                    ${date}
                </small>

            </div>
        `;

        container.appendChild(item);
    });
}


// ---------------------------------------------------------
// Format Date
// ---------------------------------------------------------

function formatActivityDate(value) {

    if (!value) return "-";

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
        return value;
    }

    return date.toLocaleString();
}


// ---------------------------------------------------------
// Escape HTML
// ---------------------------------------------------------

function escapeHTML(value) {

    const div =
        document.createElement("div");

    div.textContent =
        value ?? "";

    return div.innerHTML;
}


// ---------------------------------------------------------
// Live Activity Refresh
// ---------------------------------------------------------

function startDashboardActivityRefresh() {

    if (dashboardActivityTimer) {
        return;
    }

    dashboardActivityTimer =
        setInterval(
            () => {

                // Don't make unnecessary requests
                // while the browser tab is hidden.

                if (
                    document.visibilityState ===
                    "visible"
                ) {
                    loadDashboardActivity();
                }

            },
            5000
        );
}


// ---------------------------------------------------------
// Stop Activity Refresh
// ---------------------------------------------------------

function stopDashboardActivityRefresh() {

    if (!dashboardActivityTimer) {
        return;
    }

    clearInterval(
        dashboardActivityTimer
    );

    dashboardActivityTimer = null;
}


// ---------------------------------------------------------
// Public Functions
// ---------------------------------------------------------

window.loadDashboardActivity =
    loadDashboardActivity;

window.startDashboardActivityRefresh =
    startDashboardActivityRefresh;

window.stopDashboardActivityRefresh =
    stopDashboardActivityRefresh;


// ---------------------------------------------------------
// Dashboard Initialization
// ---------------------------------------------------------

document.addEventListener(
    "DOMContentLoaded",
    () => {

        loadDashboardActivity();

        startDashboardActivityRefresh();

    }
);


// ---------------------------------------------------------
// Visibility Handling
// ---------------------------------------------------------

document.addEventListener(
    "visibilitychange",
    () => {

        if (
            document.visibilityState ===
            "visible"
        ) {

            loadDashboardActivity();

            startDashboardActivityRefresh();

        } else {

            stopDashboardActivityRefresh();

        }

    }
);