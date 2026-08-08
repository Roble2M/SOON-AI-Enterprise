import {
    getProviders,
    getModels,
    getDaily,
    getCost,
    getTokens,
} from "./api.js";

// =============================================
// Provider Chart
// =============================================

let charts = {};

function destroyChart(name) {

    if (charts[name]) {

        charts[name].destroy();

    }

}

// =============================================
// Provider Chart
// =============================================

export async function renderProviderChart() {

    try {

        const data = await getProviders();

        const element = document.querySelector("#providerChart");

        if (!element) return;

        destroyChart("provider");

        charts.provider = new ApexCharts(element, {

            chart: {

                type: "donut",

                height: 340,

                toolbar: {

                    show: false,

                },

            },

            labels: data.map(x => x.provider),

            series: data.map(x => x.requests),

            legend: {

                position: "bottom",

            },

            noData: {

                text: "No AI Usage",

            },

        });

        charts.provider.render();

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

// =============================================
// Model Usage Chart
// =============================================

export async function renderModelChart() {

    try {

        const data = await getModels();

        const element = document.querySelector("#modelChart");

        if (!element) return;

        destroyChart("model");

        charts.model = new ApexCharts(element, {

            chart: {

                type: "bar",

                height: 340,

                toolbar: {

                    show: false,

                },

            },

            series: [

                {

                    name: "Requests",

                    data: data.map(x => x.requests),

                },

            ],

            xaxis: {

                categories: data.map(x => x.model),

            },

            dataLabels: {

                enabled: false,

            },

            noData: {

                text: "No AI Usage",

            },

        });

        charts.model.render();

    }

    catch (error) {

        console.error(error);

    }

}

// =============================================
// Initialize All Charts
// =============================================

export function initializeCharts() {

    renderProviderChart();

    renderModelChart();

    renderDailyChart();

    renderTokenChart();

    renderCostChart();

}