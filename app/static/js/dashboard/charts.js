import {
    getProviders,
    getDaily,
    getCost,
    getTokens,
} from "./api.js";

// =============================================
// Provider Chart
// =============================================

export async function renderProviderChart() {

    try {

        const data = await getProviders();

        console.log("Providers:", data);

    } catch (error) {

        console.error(error);

    }

}

// =============================================
// Daily Chart
// =============================================

export async function renderDailyChart() {

    try {

        const data = await getDaily();

        console.log("Daily:", data);

    } catch (error) {

        console.error(error);

    }

}

// =============================================
// Cost Chart
// =============================================

export async function renderCostChart() {

    try {

        const data = await getCost();

        console.log("Cost:", data);

    } catch (error) {

        console.error(error);

    }

}

// =============================================
// Token Chart
// =============================================

export async function renderTokenChart() {

    try {

        const data = await getTokens();

        console.log("Tokens:", data);

    } catch (error) {

        console.error(error);

    }

}