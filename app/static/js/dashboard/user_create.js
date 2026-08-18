async function createUser(event) {

    event.preventDefault();

    const payload = {
        full_name: document.getElementById("full_name").value,
        username: document.getElementById("username").value,
        email: document.getElementById("email").value,
        password: document.getElementById("password").value,
        role: document.getElementById("role").value,
        is_active: document.getElementById("is_active").checked
    };

    try {

        const response = await fetch("/api/users/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {

            const error = await response.json();

            alert(error.detail || "Unable to create user.");

            return;
        }

        alert("User created successfully.");

        window.location.href = "/dashboard/users";

    }
    catch (err) {

        console.error(err);

        alert("Server connection failed.");

    }

}

document.addEventListener("DOMContentLoaded", () => {

    const form = document.getElementById("createUserForm");

    if (form) {

        form.addEventListener("submit", createUser);

    }

});