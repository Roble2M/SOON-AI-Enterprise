// -----------------------------------------------------
// Notifications Dashboard
// -----------------------------------------------------

const notificationList =
    document.getElementById("notifications-list");

const notificationCount =
    document.getElementById("notification-count");

const markAllButton =
    document.getElementById("mark-all-read");


// -----------------------------------------------------
// Load Notifications
// -----------------------------------------------------

async function loadNotifications() {

    try {

        const response =
            await fetch("/api/notifications");

        const data =
            await response.json();

        renderNotifications(data);

    }

    catch (error) {

        console.error(
            "Notifications Error:",
            error
        );

    }

}


// -----------------------------------------------------
// Render
// -----------------------------------------------------

function renderNotifications(items) {

    if (!notificationList)
        return;

    notificationList.innerHTML = "";

    if (!items.length) {

        notificationList.innerHTML = `

            <div class="text-center p-4 text-muted">

                No notifications found.

            </div>

        `;

        return;
    }

    items.forEach(item => {

        notificationList.innerHTML += `

            <div class="list-group-item">

                <div class="d-flex justify-content-between">

                    <strong>

                        ${item.title}

                    </strong>

                    <small>

                        ${item.notification_type}

                    </small>

                </div>

                <div class="small text-muted mt-1">

                    ${item.message}

                </div>

                <div class="mt-2">

                    <button
                        class="btn btn-sm btn-outline-success"
                        onclick="markNotificationRead(${item.id})">

                        Mark Read

                    </button>

                </div>

            </div>

        `;

    });

}


// -----------------------------------------------------
// Count
// -----------------------------------------------------

async function loadNotificationCount() {

    try {

        const response =
            await fetch("/api/notifications/count");

        const data =
            await response.json();

        if (notificationCount) {

            notificationCount.textContent =
                data.count;

        }

    }

    catch (error) {

        console.error(error);

    }

}


// -----------------------------------------------------
// Mark Read
// -----------------------------------------------------

async function markNotificationRead(id) {

    await fetch(

        `/api/notifications/${id}/read`,

        {
            method: "PUT"
        }

    );

    loadNotifications();

    loadNotificationCount();

}


// -----------------------------------------------------
// Mark All
// -----------------------------------------------------

if (markAllButton) {

    markAllButton.onclick = async () => {

        await fetch(

            "/api/notifications/read-all",

            {
                method: "PUT"
            }

        );

        loadNotifications();

        loadNotificationCount();

    };

}


// -----------------------------------------------------
// Auto Refresh
// -----------------------------------------------------

loadNotifications();

loadNotificationCount();

setInterval(() => {

    loadNotifications();

    loadNotificationCount();

}, 30000);