import {
    initializeAnalyticsDashboard,
} from "./dashboard/analytics.js";

document.addEventListener("DOMContentLoaded", async () => {

    console.log("Dashboard JS Started");

    console.log(chartLabels);
    console.log(chartValues);

    const element = document.querySelector("#storageChart");

    if (element) {

        const options = {

            chart: {
                type: "donut",
                width: "100%",
                height: 320,
                toolbar: {
                    show: false
                }
            },

            series: chartValues,

            labels: chartLabels,

            legend: {
                position: "bottom"
            }

        };

        const chart = new ApexCharts(
            element,
            options,
        );

        await chart.render();

        console.log("Storage Chart Ready");

    }

    await initializeAnalyticsDashboard();

});