async function loadApiKeyStats() {

    try {

        const response = await fetch("/api/api-keys/stats");

        const stats = await response.json();

        document.getElementById("total-keys").textContent =
            stats.total;

        document.getElementById("active-keys").textContent =
            stats.active;

        document.getElementById("inactive-keys").textContent =
            stats.inactive;

    } catch (error) {

        console.error("Unable to load API key statistics.", error);

    }

}


async function loadApiKeys() {

    try {

        const response =
            await fetch("/api/api-keys");

        const apiKeys =
            await response.json();

        const tbody =
            document.querySelector(
                "#api-key-table tbody"
            );

        tbody.innerHTML = "";

        apiKeys.forEach(key => {

            tbody.innerHTML += `
                <tr>

                    <td>${key.id}</td>

                    <td>${key.name}</td>

                    <td>${key.provider}</td>

                    <td>${key.default_model ?? "-"}</td>

                    <td>
                        ${key.is_active
                            ? '<span class="badge bg-success">Active</span>'
                            : '<span class="badge bg-danger">Inactive</span>'
                        }
                    </td>

                    <td>${key.total_requests}</td>

                    <td>

                        <button
                            class="btn btn-sm btn-primary"
                            onclick="editApiKey(${key.id})">

                            Edit

                        </button>

                        <button
                            class="btn btn-sm btn-danger"
                            onclick="deleteApiKey(${key.id})">

                            Delete

                        </button>

                    </td>

                </tr>
            `;

        });

    } catch (error) {

        console.error("Unable to load API Keys.", error);

    }

}


function editApiKey(id) {

    window.location.href =
        `/dashboard/api-keys/edit/${id}`;

}


async function deleteApiKey(id) {

    if (!confirm("Delete this API Key?")) {

        return;

    }

    try {

        await fetch(
            `/api/api-keys/${id}`,
            {
                method: "DELETE"
            }
        );

        loadApiKeys();

        loadApiKeyStats();

    } catch (error) {

        console.error(error);

    }

}


document.addEventListener(
    "DOMContentLoaded",
    () => {

        loadApiKeyStats();

        loadApiKeys();

    }
);