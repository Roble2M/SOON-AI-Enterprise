async function loadRoles() {

    const response = await fetch("/api/roles/");

    const roles = await response.json();

    const tbody = document.getElementById("rolesTable");

    tbody.innerHTML = "";

    roles.forEach(role => {

        tbody.innerHTML += `

        <tr>

            <td>${role.id}</td>

            <td>

                <strong>${role.name}</strong>

            </td>

            <td>

                ${role.description || "-"}

            </td>

            <td>

                ${
                    role.is_system
                        ? '<span class="badge bg-danger">System</span>'
                        : '<span class="badge bg-success">Custom</span>'
                }

            </td>

            <td>

                ${new Date(role.created_at).toLocaleDateString()}

            </td>

            <td>

                <button
                    class="btn btn-sm btn-warning"
                    onclick="editRole(${role.id})">

                    Edit

                </button>

                <button
                    class="btn btn-sm btn-danger"
                    onclick="deleteRole(${role.id})">

                    Delete

                </button>

            </td>

        </tr>

        `;

    });

}

function createRole() {

    location.href = "/dashboard/roles/create";

}

function editRole(id) {

    location.href =
        `/dashboard/roles/edit?id=${id}`;

}

async function deleteRole(id) {

    if (!confirm("Delete this role?"))
        return;

    await fetch(`/api/roles/${id}`, {

        method: "DELETE"

    });

    loadRoles();

}

window.onload = loadRoles;