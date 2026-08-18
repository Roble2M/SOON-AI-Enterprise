import {
    refreshAnalyticsDashboard,
} from "./analytics.js";


// =====================================================
// SOON AI Enterprise
// Dashboard Auto Refresh
// =====================================================

const REFRESH_INTERVAL =
    30 * 1000; // 30 seconds


let refreshTimer = null;

let refreshInProgress = false;


// =====================================================
// Initialize
// =====================================================

export function initializeAutoRefresh() {

    console.log(
        "Dashboard Auto Refresh initialized."
    );

    // -----------------------------------------
    // Initial status
    // -----------------------------------------

    updateRefreshIndicator(
        "Live"
    );

    // -----------------------------------------
    // Start timer
    // -----------------------------------------

    startAutoRefresh();

    // -----------------------------------------
    // Manual refresh button
    // -----------------------------------------

    const button =
        document.getElementById(
            "dashboardRefreshButton"
        );

    if (button) {

        button.addEventListener(
            "click",
            async () => {

                await refreshDashboard();

            }
        );

    }

}


// =====================================================
// Start Auto Refresh
// =====================================================

function startAutoRefresh() {

    stopAutoRefresh();

    refreshTimer =
        setInterval(
            async () => {

                await refreshDashboard();

            },
            REFRESH_INTERVAL
        );

    console.log(
        "Dashboard auto refresh: every 30 seconds."
    );

}


// =====================================================
// Stop Auto Refresh
// =====================================================

function stopAutoRefresh() {

    if (refreshTimer) {

        clearInterval(
            refreshTimer
        );

        refreshTimer = null;

    }

}


// =====================================================
// Refresh Dashboard
// =====================================================

export async function refreshDashboard() {

    if (refreshInProgress) {

        console.log(
            "Dashboard refresh already running."
        );

        return;

    }

    refreshInProgress = true;

    updateRefreshIndicator(
        "Refreshing..."
    );

    try {

        // -----------------------------------------
        // Main Analytics
        // -----------------------------------------

        await refreshAnalyticsDashboard();


        // -----------------------------------------
        // Chat Analytics
        // -----------------------------------------

        if (
            typeof window.refreshChatDashboard ===
            "function"
        ) {

            await window.refreshChatDashboard();

        }


        // -----------------------------------------
        // Success
        // -----------------------------------------

        updateRefreshIndicator(
            "Live"
        );

        console.log(
            "Dashboard refresh completed."
        );

    }

    catch (error) {

        console.error(
            "Dashboard auto refresh failed:",
            error
        );

        updateRefreshIndicator(
            "Error"
        );

    }

    finally {

        refreshInProgress = false;

    }

}


// =====================================================
// Refresh Indicator
// =====================================================

function updateRefreshIndicator(
    status
) {

    const indicator =
        document.getElementById(
            "dashboardRefreshStatus"
        );

    if (!indicator)
        return;

    if (status === "Live") {

        indicator.innerHTML = `
            <span class="text-success">
                <i class="bi bi-circle-fill"
                   style="font-size:7px;"></i>
                Live
            </span>
        `;

    }

    else if (status === "Refreshing...") {

        indicator.innerHTML = `
            <span class="text-primary">
                <span
                    class="spinner-border spinner-border-sm me-1"
                    style="width:10px;height:10px;"
                ></span>
                Updating...
            </span>
        `;

    }

    else {

        indicator.innerHTML = `
            <span class="text-danger">
                <i class="bi bi-exclamation-circle"></i>
                Update failed
            </span>
        `;

    }

}