import {
    getOverview,
} from "./api.js";

// =============================================
// Dashboard Cards
// =============================================

export async function loadDashboardCards() {

    try {

        const data = await getOverview();

        setValue("totalRequests", data.requests);
        setValue("totalTokens", data.tokens);
        setValue("totalCost", "$" + data.cost);
        setValue("averageLatency", data.latency + " ms");
        setValue("providerName", data.provider);
        setValue("modelName", data.model);

    } catch (error) {

        console.error(
            "Failed loading dashboard cards",
            error,
        );

    }

}

// =============================================

function setValue(id, value) {

    const element = document.getElementById(id);

    if (!element)
        return;

    element.textContent = value;

}