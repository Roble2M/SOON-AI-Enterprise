async function loadPermissions() {
    try {
        const response = await fetch("/api/permissions/");

        if (!response.ok) {
            throw new Error(
                `Permissions API failed: ${response.status} ${response.statusText}`
            );
        }

        const permissions = await response.json();

        const table = document.getElementById("permissionsTable");

        if (!table) {
            console.warn("permissionsTable element not found.");
            return;
        }

        table.innerHTML = "";

        if (!permissions.length) {
            table.innerHTML = `
                <tr>
                    <td colspan="3" class="text-center text-muted">
                        No permissions found.
                    </td>
                </tr>
            `;
            return;
        }

        permissions.forEach(permission => {
            table.innerHTML += `
                <tr>
                    <td>${permission.id}</td>
                    <td>${permission.name}</td>
                    <td>${permission.description ?? ""}</td>
                </tr>
            `;
        });

    } catch (error) {
        console.error("Failed to load permissions:", error);
    }
}

document.addEventListener(
    "DOMContentLoaded",
    loadPermissions
);