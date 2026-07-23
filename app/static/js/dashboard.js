document.addEventListener("DOMContentLoaded", () => {

    console.log("Dashboard JS Started");

    console.log(chartLabels);
    console.log(chartValues);

    const element = document.querySelector("#storageChart");

    console.log(element);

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

    console.log("Creating Chart...");

    try {

        const chart = new ApexCharts(element, options);

        console.log("Chart Object:", chart);

        chart.render();

        console.log("Chart Rendered Successfully");

    } catch (e) {

        console.error(e);

    }

});