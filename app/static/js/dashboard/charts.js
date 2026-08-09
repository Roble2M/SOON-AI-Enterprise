import {
    getProviders,
    getModels,
    getDaily,
    getCost,
    getTokens,
    getLatency,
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
// Daily Requests Chart
// =============================================

export async function renderDailyChart() {

    try {

        const data = await getDaily();

        console.log("Daily Data:", data);

        const element = document.querySelector("#dailyChart");

        console.log("Daily Element:", element);

        if (!element) return;

        destroyChart("daily");

        charts.daily = new ApexCharts(element, {

            chart: {

                type: "line",

                height: 320,

                toolbar: {

                    show: false,

                },

            },

            stroke: {

                curve: "smooth",

                width: 3,

            },

            series: [

                {

                    name: "Requests",

                    data: data.map(x => x.requests),

                },

            ],

            xaxis: {

                categories: data.map(x => x.date),

            },

            dataLabels: {

                enabled: false,

            },

            noData: {

                text: "No Data",

            },

        });

        console.log("Before rendering chart");

        await charts.daily.render();

        console.log("Daily chart rendered");

    }

    catch (error) {

        console.error(error);

    }

}

// =============================================
// Cost Chart
// =============================================

export async function renderCostChart() {

    try {

        const data = await getCost();

        const element = document.querySelector("#costChart");

        if (!element) return;

        destroyChart("cost");

        charts.cost = new ApexCharts(element, {

            chart: {
                type: "area",
                height: 320,
                toolbar: {
                    show: false,
                },
            },

            series: [
                {
                    name: "Cost ($)",
                    data: data.map(x => x.cost),
                },
            ],

            xaxis: {
                categories: data.map(x => x.date),
            },

            stroke: {
                curve: "smooth",
            },

            dataLabels: {
                enabled: false,
            },

            noData: {
                text: "No Cost Data",
            },

        });

        await charts.cost.render();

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

        const element = document.querySelector("#tokenChart");

        if (!element) return;

        destroyChart("token");

        charts.token = new ApexCharts(element, {

            chart: {
                type: "area",
                height: 320,
                toolbar: {
                    show: false,
                },
            },

            series: [
                {
                    name: "Tokens",
                    data: data.map(x => x.tokens),
                },
            ],

            xaxis: {
                categories: data.map(x => x.date),
            },

            stroke: {
                curve: "smooth",
            },

            dataLabels: {
                enabled: false,
            },

            noData: {
                text: "No Token Usage",
            },

        });

        await charts.token.render();

    }

    catch (error) {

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

// --------------------------------------------
// Latency Chart
// --------------------------------------------

export async function renderLatencyChart() {

    try {

        const data = await getLatency();

        const element = document.querySelector("#latencyChart");

        if (!element) return;

        destroyChart("latency");

        charts.latency = new ApexCharts(element, {

            chart: {
                type: "line",
                height: 320,
                toolbar: {
                    show: false,
                },
            },

            stroke: {
                curve: "smooth",
                width: 3,
            },

            series: [
                {
                    name: "Latency (s)",
                    data: data.map(x => x.latency),
                },
            ],

            xaxis: {
                categories: data.map(x => x.date),
            },

            dataLabels: {
                enabled: false,
            },

            noData: {
                text: "No Latency Data",
            },

        });

        await charts.latency.render();

    } catch (error) {

        console.error(error);

    }

}


// =============================================
// Initialize All Charts
// =============================================

export function initializeCharts() {

    console.log("Initializing Charts");

    renderProviderChart();
    renderModelChart();
    renderDailyChart();
    renderTokenChart();
    renderCostChart();
    renderLatencyChart();

}

