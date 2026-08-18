async function loadDashboard() {

    try {

        const response = await fetch("/api/dashboard/home");

        const data = await response.json();

        // ----------------------------------
        // Statistics
        // ----------------------------------

        document.getElementById("users-count").textContent =
            data.statistics.users;

        document.getElementById("notifications-count").textContent =
            data.statistics.notifications;

        document.getElementById("apikey-count").textContent =
            data.statistics.api_keys;

        document.getElementById("audit-count").textContent =
            data.statistics.audit_logs;

        document.getElementById("security-count").textContent =
            data.statistics.security_events;

        document.getElementById("session-count").textContent =
            data.statistics.active_sessions;

        // ----------------------------------
        // Notifications
        // ----------------------------------

        const notificationList =
            document.getElementById("notification-list");

        notificationList.innerHTML = "";

        data.notifications.forEach(item => {

            notificationList.innerHTML += `
                <li class="list-group-item">

                    <strong>${item.title}</strong>

                    <br>

                    <small>${item.message ?? ""}</small>

                </li>
            `;

        });

        // ----------------------------------
        // Audit Logs
        // ----------------------------------

        const auditList =
            document.getElementById("audit-list");

        auditList.innerHTML = "";

        data.audit_logs.forEach(item => {

            auditList.innerHTML += `
                <li class="list-group-item">

                    <strong>${item.action}</strong>

                    <br>

                    <small>${item.created_at}</small>

                </li>
            `;

        });

        // ----------------------------------
        // Security Events
        // ----------------------------------

        const securityList =
            document.getElementById("security-list");

        securityList.innerHTML = "";

        data.security_events.forEach(item => {

            securityList.innerHTML += `
                <li class="list-group-item">

                    <strong>${item.event_type}</strong>

                    <br>

                    <small>${item.created_at}</small>

                </li>
            `;

        });

        // ----------------------------------
        // Active Sessions
        // ----------------------------------

        const sessionList =
            document.getElementById("session-list");

        sessionList.innerHTML = "";

        data.sessions.forEach(item => {

            sessionList.innerHTML += `
                <li class="list-group-item">

                    <strong>User ID: ${item.user_id}</strong>

                    <br>

                    <small>${item.ip_address ?? ""}</small>

                </li>
            `;

        });

    }

    catch (error) {

        console.error("Dashboard loading failed.", error);

    }

}

// ----------------------------------
// Initial Load
// ----------------------------------

document.addEventListener(
    "DOMContentLoaded",
    loadDashboard
);

// ----------------------------------
// Auto Refresh Every 30 Seconds
// ----------------------------------

setInterval(
    loadDashboard,
    30000
);