async function loadSessions() {

    const response = await fetch("/api/sessions");

    const data = await response.json();

    const tbody = document.querySelector("#sessions-table tbody");

    tbody.innerHTML = "";

    data.forEach(session => {

        tbody.innerHTML += `
        <tr>

            <td>${session.username}</td>
            <td>${session.device}</td>
            <td>${session.ip_address}</td>
            <td>${session.login_time}</td>

            <td>

                <button onclick="terminate(${session.id})">
                    End
                </button>

            </td>

        </tr>
        `;

    });

}

async function terminate(id) {

    await fetch(`/api/sessions/${id}`, {
        method: "DELETE"
    });

    loadSessions();

}

loadSessions();