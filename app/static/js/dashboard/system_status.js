// =========================================================
// SOON AI Enterprise
// Dashboard System Status
// =========================================================

async function loadSystemStatus() {

    const container =
        document.getElementById(
            "systemStatusList"
        );

    const overall =
        document.getElementById(
            "systemOverallStatus"
        );

    if (!container) return;

    try {

        const response =
            await fetch(
                "/api/dashboard/system-status",
                {
                    headers: {
                        "Accept": "application/json"
                    }
                }
            );

        if (!response.ok) {

            throw new Error(
                `System status failed: ${response.status}`
            );

        }

        const result =
            await response.json();

        const services =
            result.data || {};

        renderSystemStatus(
            container,
            overall,
            services
        );

    } catch (error) {

        console.error(
            "System status error:",
            error
        );

        if (overall) {

            overall.className =
                "badge bg-danger";

            overall.textContent =
                "System Error";
        }

        container.innerHTML = `
            <div class="col-12">
                <div class="alert alert-danger mb-0">
                    Unable to check system status.
                </div>
            </div>
        `;
    }
}


function renderSystemStatus(
    container,
    overall,
    services
) {

    container.innerHTML = "";

    let healthy = true;

    Object.values(services)
        .forEach(service => {

            const isHealthy =
                service.status === "healthy";

            if (!isHealthy) {
                healthy = false;
            }

            const col =
                document.createElement("div");

            col.className =
                "col-md-6 col-xl-4";

            const badgeClass =
                isHealthy
                    ? "bg-success-subtle text-success"
                    : "bg-danger-subtle text-danger";

            const icon =
                isHealthy
                    ? "bi-check-circle-fill"
                    : "bi-x-circle-fill";

            const count =
                service.count !== undefined
                    ? `
                        <div class="small text-muted mt-1">
                            Records: ${service.count}
                        </div>
                    `
                    : "";

            col.innerHTML = `

                <div
                    class="border rounded p-3 h-100"
                >

                    <div
                        class="d-flex
                               justify-content-between
                               align-items-center"
                    >

                        <strong>
                            ${escapeHTML(
                                service.label
                            )}
                        </strong>

                        <span
                            class="badge ${badgeClass}"
                        >
                            <i
                                class="bi ${icon}"
                            ></i>

                            ${isHealthy
                                ? "Healthy"
                                : "Error"}
                        </span>

                    </div>

                    ${count}

                </div>
            `;

            container.appendChild(col);

        });

    if (overall) {

        overall.className =
            healthy
                ? "badge bg-success"
                : "badge bg-danger";

        overall.textContent =
            healthy
                ? "All Systems Operational"
                : "Attention Required";
    }
}


function escapeHTML(value) {

    const div =
        document.createElement("div");

    div.textContent =
        value ?? "";

    return div.innerHTML;
}


window.loadSystemStatus =
    loadSystemStatus;


document.addEventListener(
    "DOMContentLoaded",
    () => {

        loadSystemStatus();

    }
);