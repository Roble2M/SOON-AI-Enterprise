import { getDashboardState } from "./analytics.js";


// -----------------------------------------
// Initialize KPI Cards
// -----------------------------------------

export function initializeCards() {

    updateCards();

}


// -----------------------------------------
// Update Cards
// -----------------------------------------

export function updateCards() {

    const state =
        getDashboardState();


    if (!state.overview) {

        console.warn(
            "Overview data not loaded."
        );

        return;

    }


    // -----------------------------------------
    // AI KPIs
    // -----------------------------------------

    setValue(
        "aiRequests",
        formatNumber(
            state.overview.requests ?? 0
        )
    );


    setValue(
        "aiTokens",
        formatNumber(
            state.overview.tokens ?? 0
        )
    );


    setValue(
        "aiLatency",
        formatLatency(
            state.overview.latency ?? 0
        )
    );


    setValue(
        "aiCost",
        formatCost(
            state.overview.cost ?? 0
        )
    );


    // -----------------------------------------
    // Network KPIs
    // -----------------------------------------

    setValue(
        "networkTotalDevices",
        formatNumber(
            state.overview.network_total_devices ?? 0
        )
    );


    setValue(
        "networkOnlineDevices",
        formatNumber(
            state.overview.network_online_devices ?? 0
        )
    );


    setValue(
        "networkOfflineDevices",
        formatNumber(
            state.overview.network_offline_devices ?? 0
        )
    );


    setValue(
        "networkOpenAlerts",
        formatNumber(
            state.overview.network_open_alerts ?? 0
        )
    );


    setValue(
        "networkCriticalAlerts",
        formatNumber(
            state.overview.network_critical_alerts ?? 0
        )
    );


    // -----------------------------------------
    // Network Activity
    // -----------------------------------------

    setNetworkActivity(
        state.overview.network_last_activity
    );

}


// -----------------------------------------
// Set Value
// -----------------------------------------

function setValue(
    id,
    value
) {

    const element =
        document.getElementById(id);


    if (!element) {

        console.warn(
            `Element #${id} not found`
        );

        return;

    }


    element.textContent = value;

}


// -----------------------------------------
// Number
// -----------------------------------------

function formatNumber(value) {

    return Number(value)
        .toLocaleString();

}


// -----------------------------------------
// Latency
// -----------------------------------------

function formatLatency(value) {

    return `${Number(value).toLocaleString()} ms`;

}


// -----------------------------------------
// Cost
// -----------------------------------------

function formatCost(value) {

    return `$${Number(value).toFixed(2)}`;

}


// -----------------------------------------
// Network Activity
// -----------------------------------------

function setNetworkActivity(value) {

    const element =
        document.getElementById(
            "networkLastActivity"
        );


    if (!element) {

        return;

    }


    if (!value) {

        element.textContent = "—";

        return;

    }


    const date =
        new Date(value);


    if (
        Number.isNaN(
            date.getTime()
        )
    ) {

        element.textContent = value;

        return;

    }


    element.textContent =
        date.toLocaleString();

}