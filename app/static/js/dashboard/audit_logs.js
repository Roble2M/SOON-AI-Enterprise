async function loadAuditLogs() {

    try {

        const response = await fetch("/api/audit-logs");

        const logs = await response.json();

        const table = document.getElementById("auditLogsTable");

        table.innerHTML = "";

        if (!logs.length) {

            table.innerHTML = `
                <tr>
                    <td colspan="7" class="text-center text-muted">
                        No audit logs found.
                    </td>
                </tr>
            `;

            return;
        }

        logs.forEach(log => {

            table.innerHTML += `
                <tr>

                    <td>${log.id}</td>

                    <td>${log.action}</td>

                    <td>${log.module}</td>

                    <td>${log.username ?? "-"}</td>

                    <td>

                        <span class="badge bg-${log.status === "SUCCESS" ? "success" : "danger"}">

                            ${log.status}

                        </span>

                    </td>

                    <td>

                        ${new Date(log.created_at).toLocaleString()}

                    </td>

                    <td>

                        <button
                            class="btn btn-sm btn-outline-primary"
                            onclick="showAuditLog(${log.id})">

                            Details

                        </button>

                    </td>

                </tr>
            `;

        });

    }

    catch (error) {

        console.error(error);

    }

}


function filterAuditLogs() {

    const value = document
        .getElementById("auditSearch")
        .value
        .toLowerCase();

    const rows = document.querySelectorAll("#auditLogsTable tr");

    rows.forEach(row => {

        row.style.display = row.innerText
            .toLowerCase()
            .includes(value)

            ? ""

            : "none";

    });

}


document.addEventListener(

    "DOMContentLoaded",

    loadAuditLogs

);