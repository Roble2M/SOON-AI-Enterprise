import { loadDashboardCards } from "./cards.js";

import {
    renderProviderChart,
    renderDailyChart,
    renderCostChart,
    renderTokenChart,
} from "./charts.js";

// =============================================
// Analytics Dashboard
// =============================================

export async function initializeAnalyticsDashboard() {

    console.log("Initializing Analytics Dashboard...");

    try {

        await loadDashboardCards();

        await renderProviderChart();

        await renderDailyChart();

        await renderCostChart();

        await renderTokenChart();

        console.log("Analytics Dashboard Ready");

    } catch (error) {

        console.error(
            "Analytics initialization failed:",
            error,
        );

    }

}

// =============================================
// Auto Refresh
// =============================================

export function enableAutoRefresh(interval = 30000) {

    setInterval(async () => {

        console.log("Refreshing Analytics...");

        await initializeAnalyticsDashboard();

    }, interval);

}