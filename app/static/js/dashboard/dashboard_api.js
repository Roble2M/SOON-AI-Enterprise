async function loadDashboard() {
    const response = await fetch("/api/dashboard/overview");

    if (!response.ok) {
        throw new Error("Unable to load dashboard.");
    }

    return await response.json();
}