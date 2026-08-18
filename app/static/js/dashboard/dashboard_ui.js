async function refreshDashboard() {

    const data = await loadDashboard();

    document.getElementById("totalUsers").textContent =
        data.total_users;

    document.getElementById("totalChats").textContent =
        data.total_chats;

    document.getElementById("totalMessages").textContent =
        data.total_messages;

    document.getElementById("totalDocuments").textContent =
        data.total_documents;

    document.getElementById("averageMessages").textContent =
        data.average_messages;
}

refreshDashboard();