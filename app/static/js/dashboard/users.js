class UsersDashboard {

    constructor() {
        this.table = document.getElementById("users-table-body");
        this.total = document.getElementById("users-total");
        this.load();
    }

    async load() {

        try {

            const response = await fetch("/api/users");

            if (!response.ok) {
                throw new Error("Unable to load users.");
            }

            const users = await response.json();

            this.render(users);

        } catch (error) {

            console.error(error);

            if (this.table) {

                this.table.innerHTML = `
                    <tr>
                        <td colspan="6" class="text-center text-danger">
                            Failed to load users.
                        </td>
                    </tr>
                `;
            }
        }
    }

    render(users) {

        if (this.total) {
            this.total.textContent = users.length;
        }

        if (!this.table) return;

        if (users.length === 0) {

            this.table.innerHTML = `
                <tr>
                    <td colspan="6" class="text-center">
                        No users found.
                    </td>
                </tr>
            `;

            return;
        }

        this.table.innerHTML = "";

        users.forEach(user => {

            this.table.innerHTML += `
                <tr>

                    <td>${user.id}</td>

                    <td>${user.username ?? "-"}</td>

                    <td>${user.email ?? "-"}</td>

                    <td>${user.role ?? "User"}</td>

                    <td>
                        <span class="badge ${
                            user.is_active
                                ? "bg-success"
                                : "bg-danger"
                        }">
                            ${
                                user.is_active
                                    ? "Active"
                                    : "Inactive"
                            }
                        </span>
                    </td>

                    <td>
                        ${user.created_at ?? "-"}
                    </td>

                </tr>
            `;

        });

    }

}

document.addEventListener("DOMContentLoaded", () => {
    new UsersDashboard();
});