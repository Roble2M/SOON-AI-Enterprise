let currentUserId = null;

async function loadUser() {

    const params = new URLSearchParams(window.location.search);

    currentUserId = params.get("id");

    if (!currentUserId)
        return;

    const response = await fetch(`/api/users/${currentUserId}`);

    const user = await response.json();

    document.getElementById("full_name").value = user.full_name;

    document.getElementById("username").value = user.username;

    document.getElementById("email").value = user.email;

    document.getElementById("role").value = user.role;

    document.getElementById("is_active").checked =
        user.is_active;

}

async function updateUser(event) {

    event.preventDefault();

    const payload = {

        full_name: document.getElementById("full_name").value,

        username: document.getElementById("username").value,

        email: document.getElementById("email").value,

        role: document.getElementById("role").value,

        is_active: document.getElementById("is_active").checked

    };

    const response = await fetch(`/api/users/${currentUserId}`, {

        method: "PUT",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(payload)

    });

    if (response.ok) {

        alert("User updated successfully.");

        window.location.href = "/dashboard/users";

    }
    else {

        alert("Unable to update user.");

    }

}

document.addEventListener("DOMContentLoaded", () => {

    loadUser();

    const form = document.getElementById("editUserForm");

    if (form) {

        form.addEventListener("submit", updateUser);

    }

});