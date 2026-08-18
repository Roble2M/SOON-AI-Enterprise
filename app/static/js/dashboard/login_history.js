async function loadLoginHistory() {

    const response = await fetch("/api/login-history");

    const data = await response.json();

    const tbody = document.querySelector("#login-history-table tbody");

    tbody.innerHTML = "";

    data.forEach(item => {

        tbody.innerHTML += `
        <tr>
            <td>${item.username}</td>
            <td>${item.ip_address}</td>
            <td>${item.status}</td>
            <td>${item.created_at}</td>
        </tr>
        `;

    });

}

loadLoginHistory();