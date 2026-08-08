import {
    getOverview,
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

    try {

        dashboardState.overview = await getOverview();

        dashboardState.providers = await getProviders();

        dashboardState.models = await getModels();

        dashboardState.today = await getToday();

        dashboardState.cost = await getCost();

        console.log(
            "Dashboard Loaded",
            dashboardState,
        );

    } catch (error) {

        console.error(
            "Dashboard Load Failed",
            error,
        );

    }

}

// -----------------------------------------
// Dashboard State
// -----------------------------------------

export function getDashboardState() {

    return dashboardState;

}