import {
    getOverview,
    getDashboardOverview,
    getProviders,
    getModels,
    getToday,
    getCost,
} from "./api.js";

let dashboardState = {
    overview: null,
    providers: [],
    models: [],
    today: [],
    cost: null,
};


// -----------------------------------------
// Load Dashboard
// -----------------------------------------

export async function initializeAnalyticsDashboard() {

    console.log("Loading Dashboard...");

    await refreshAnalyticsDashboard();

}


// -----------------------------------------
// Refresh Dashboard Data
// -----------------------------------------

export async function refreshAnalyticsDashboard() {

    console.log("Refreshing Analytics Dashboard...");

    try {

        // -----------------------------------------
        // Analytics Data
        // -----------------------------------------

        const analyticsOverview =
            await getOverview();

        const providers =
            await getProviders();

        const models =
            await getModels();

        const today =
            await getToday();

        const cost =
            await getCost();


        // -----------------------------------------
        // Enterprise Dashboard Data
        // -----------------------------------------

        const dashboardOverview =
            await getDashboardOverview();


        // -----------------------------------------
        // Merge Overview Data
        // -----------------------------------------

        dashboardState.overview = {
            ...analyticsOverview,
            ...dashboardOverview,
        };


        // -----------------------------------------
        // Store Analytics Data
        // -----------------------------------------

        dashboardState.providers =
            providers;

        dashboardState.models =
            models;

        dashboardState.today =
            today;

        dashboardState.cost =
            cost;


        // -----------------------------------------
        // Debug
        // -----------------------------------------

        console.log(
            "Analytics Overview:",
            analyticsOverview
        );

        console.log(
            "Dashboard Overview:",
            dashboardOverview
        );

        console.log(
            "Providers:",
            providers
        );

        console.log(
            "Models:",
            models
        );

        console.log(
            "Today:",
            today
        );

        console.log(
            "Cost:",
            cost
        );


        // -----------------------------------------
        // Update KPI Cards
        // -----------------------------------------

        try {

            const cardsModule =
                await import("./cards.js");

            cardsModule.updateCards();

        } catch (error) {

            console.warn(
                "Unable to update KPI cards:",
                error
            );

        }


        // -----------------------------------------
        // Dashboard Timestamp
        // -----------------------------------------

        updateLastUpdated();


        return dashboardState;

    } catch (error) {

        console.error(
            "Dashboard Refresh Failed",
            error
        );

        updateDashboardStatus(false);

        throw error;

    }

}


// -----------------------------------------
// Dashboard State
// -----------------------------------------

export function getDashboardState() {

    return dashboardState;

}


// -----------------------------------------
// Last Updated
// -----------------------------------------

function updateLastUpdated() {

    const element =
        document.getElementById(
            "dashboardLastUpdated"
        );

    if (!element)
        return;

    const now = new Date();

    element.textContent =
        `Last updated: ${now.toLocaleTimeString()}`;

    updateDashboardStatus(true);

}


// -----------------------------------------
// Dashboard Status
// -----------------------------------------

function updateDashboardStatus(healthy) {

    const status =
        document.getElementById(
            "dashboardSystemStatus"
        );

    if (!status)
        return;

    if (healthy) {

        status.className =
            "badge bg-success";

        status.innerHTML = `
            <i class="bi bi-check-circle-fill"></i>
            System Healthy
        `;

    } else {

        status.className =
            "badge bg-danger";

        status.innerHTML = `
            <i class="bi bi-exclamation-circle-fill"></i>
            System Error
        `;

    }

}