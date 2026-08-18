async function loadUserProfile() {

    const params = new URLSearchParams(window.location.search);

    const id = params.get("id");

    if (!id)
        return;

    const response = await fetch(`/api/users/${id}`);

    const user = await response.json();

    document.getElementById("profileName").textContent =
        user.full_name;

    document.getElementById("profileEmail").textContent =
        user.email;

    document.getElementById("profileUsername").textContent =
        user.username;

    document.getElementById("profileRole").textContent =
        user.role;

    document.getElementById("profileStatus").innerHTML =
        user.is_active
            ? '<span class="badge bg-success">Active</span>'
            : '<span class="badge bg-danger">Inactive</span>';

    document.getElementById("profileCreated").textContent =
        new Date(user.created_at).toLocaleString();

}

function editCurrentUser() {

    const id =
        new URLSearchParams(window.location.search).get("id");

    window.location.href =
        `/dashboard/users/edit?id=${id}`;

}

document.addEventListener("DOMContentLoaded", () => {

    loadUserProfile();

});