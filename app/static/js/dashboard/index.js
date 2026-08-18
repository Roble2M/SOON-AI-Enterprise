import { initializeAnalyticsDashboard } from "./analytics.js";
import { initializeCards } from "./cards.js";
import { initializeCharts } from "./charts.js";
import { initializeTables } from "./tables.js";
import { initializeFilters } from "./filters.js";
import { initializeAutoRefresh } from "./refresh.js";

document.addEventListener("DOMContentLoaded", async () => {

    console.log("SOON Dashboard Started");

    await initializeAnalyticsDashboard();

    initializeCards();
    initializeCharts();
    initializeTables();
    initializeFilters();
    initializeAutoRefresh();

    // NEW
    if (window.initializeChatDashboard) {
        window.initializeChatDashboard();
    }

    console.log("Dashboard Ready");

});