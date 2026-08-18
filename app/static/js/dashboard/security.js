async function loadSecurityOverview() {

    const response = await fetch("/api/security/overview");

    const data = await response.json();

    document.getElementById("event-count").textContent =
        data.events;

    document.getElementById("threat-level").textContent =
        data.status.threat_level;
}

async function loadSecurityEvents() {

    const response =
        await fetch("/api/security/events");

    const events =
        await response.json();

    const tbody =
        document.querySelector(
            "#security-events tbody"
        );

    tbody.innerHTML = "";

    events.forEach(event => {

        tbody.innerHTML += `
            <tr>
                <td>${event.event_type}</td>
                <td>${event.severity}</td>
                <td>${event.username ?? "-"}</td>
                <td>${event.status}</td>
                <td>${event.created_at}</td>
            </tr>
        `;

    });

}

loadSecurityOverview();
loadSecurityEvents();