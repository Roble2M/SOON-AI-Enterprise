async function showAuditLog(id) {

    try {

        const response = await fetch(

            `/api/audit-logs/${id}`

        );

        const log = await response.json();

        const details = document.getElementById(

            "auditLogDetails"

        );

        details.innerHTML = `

            <table class="table table-bordered">

                <tr>

                    <th>ID</th>

                    <td>${log.id}</td>

                </tr>

                <tr>

                    <th>Action</th>

                    <td>${log.action}</td>

                </tr>

                <tr>

                    <th>Module</th>

                    <td>${log.module}</td>

                </tr>

                <tr>

                    <th>User</th>

                    <td>${log.username ?? "-"}</td>

                </tr>

                <tr>

                    <th>Status</th>

                    <td>${log.status}</td>

                </tr>

                <tr>

                    <th>Method</th>

                    <td>${log.method ?? "-"}</td>

                </tr>

                <tr>

                    <th>Endpoint</th>

                    <td>${log.endpoint ?? "-"}</td>

                </tr>

                <tr>

                    <th>IP Address</th>

                    <td>${log.ip_address ?? "-"}</td>

                </tr>

                <tr>

                    <th>Details</th>

                    <td>${log.details ?? "-"}</td>

                </tr>

                <tr>

                    <th>Created</th>

                    <td>

                        ${new Date(log.created_at).toLocaleString()}

                    </td>

                </tr>

            </table>

        `;

        new bootstrap.Modal(

            document.getElementById(

                "auditLogModal"

            )

        ).show();

    }

    catch (error) {

        console.error(error);

    }

}