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

    const state = getDashboardState();

    if (!state.overview) {

        console.warn("Overview data not loaded.");

        return;

    }

    setValue("aiRequests", state.overview.requests);

    setValue("aiTokens", state.overview.tokens);

    setValue("aiLatency", state.overview.latency);

    setValue("aiCost", state.overview.cost);

}

// -----------------------------------------
// Helper
// -----------------------------------------

function setValue(id, value) {

    const element = document.getElementById(id);

    if (!element) {

        console.warn(`Element #${id} not found`);

        return;

    }

    element.textContent = value;

}