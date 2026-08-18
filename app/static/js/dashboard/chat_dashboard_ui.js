// =========================================================
// SOON AI Enterprise
// Chat Dashboard UI
// =========================================================

const ChatDashboardUI = {

    // -----------------------------------------------------
    // Overview
    // -----------------------------------------------------

    renderOverview(data) {

        this.setText(
            "chatTotalChats",
            this.number(data.total_chats)
        );

        this.setText(
            "chatTotalMessages",
            this.number(data.total_messages)
        );

        this.setText(
            "chatUserMessages",
            this.number(data.user_messages)
        );

        this.setText(
            "chatAiMessages",
            this.number(data.ai_messages)
        );

        this.setText(
            "chatAverageMessages",
            data.average_messages_per_chat ?? 0
        );
    },


    // -----------------------------------------------------
    // Recent Chats
    // -----------------------------------------------------

    renderRecentChats(chats) {

        const container =
            document.getElementById("recentChatsTable");

        if (!container)
            return;

        container.innerHTML = "";

        if (!chats || chats.length === 0) {

            container.innerHTML = `
                <tr>
                    <td
                        colspan="2"
                        class="text-center text-muted py-4"
                    >
                        No chats found.
                    </td>
                </tr>
            `;

            return;
        }

        chats.forEach(chat => {

            const row =
                document.createElement("tr");

            const title =
                this.escape(
                    chat.title || "Untitled Chat"
                );

            const updated =
                this.formatDate(
                    chat.updated_at
                );

            row.innerHTML = `

                <td>

                    <div class="d-flex align-items-center">

                        <div
                            class="rounded-circle bg-primary-subtle
                                   text-primary d-flex
                                   align-items-center
                                   justify-content-center me-2"
                            style="width:38px;height:38px;"
                        >
                            <i class="bi bi-chat"></i>
                        </div>

                        <div>

                            <div class="fw-semibold">
                                ${title}
                            </div>

                            <small class="text-muted">
                                Chat #${chat.id}
                            </small>

                        </div>

                    </div>

                </td>

                <td class="text-muted">
                    ${updated}
                </td>

            `;

            container.appendChild(row);

        });

    },


    // -----------------------------------------------------
    // Recent Messages
    // -----------------------------------------------------

    renderRecentMessages(messages) {

        const container =
            document.getElementById(
                "recentMessagesList"
            );

        if (!container)
            return;

        container.innerHTML = "";

        if (!messages || messages.length === 0) {

            container.innerHTML = `
                <div class="text-center text-muted py-4">
                    No messages found.
                </div>
            `;

            return;
        }

        messages.forEach(message => {

            const role =
                message.role || "unknown";

            const isUser =
                role === "user";

            const content =
                this.escape(
                    message.content || ""
                );

            const roleLabel =
                isUser ? "User" : "AI";

            const icon =
                isUser
                    ? "bi-person-fill"
                    : "bi-robot";

            const badge =
                isUser
                    ? "bg-info-subtle text-info-emphasis"
                    : "bg-warning-subtle text-warning-emphasis";

            const item =
                document.createElement("div");

            item.className =
                "list-group-item px-0";

            item.innerHTML = `

                <div class="d-flex">

                    <div
                        class="rounded-circle ${badge}
                               d-flex align-items-center
                               justify-content-center me-3"
                        style="width:38px;height:38px;min-width:38px;"
                    >
                        <i class="bi ${icon}"></i>
                    </div>

                    <div class="flex-grow-1">

                        <div
                            class="d-flex
                                   justify-content-between
                                   align-items-center mb-1"
                        >

                            <strong>
                                ${roleLabel}
                            </strong>

                            <small class="text-muted">
                                ${this.formatDate(
                                    message.created_at
                                )}
                            </small>

                        </div>

                        <div class="text-muted small message-preview">
                            ${content}
                        </div>

                    </div>

                </div>

            `;

            container.appendChild(item);

        });

    },


    // -----------------------------------------------------
    // Top Chats
    // -----------------------------------------------------

    renderTopChats(chats) {

        const container =
            document.getElementById(
                "topChatsContainer"
            );

        if (!container)
            return;

        container.innerHTML = "";

        if (!chats || chats.length === 0) {

            container.innerHTML = `
                <div class="text-center text-muted py-4">
                    No chat activity yet.
                </div>
            `;

            return;
        }

        const maxMessages =
            Math.max(
                ...chats.map(
                    chat => Number(chat.messages || 0)
                ),
                1
            );

        chats.forEach((chat, index) => {

            const messages =
                Number(chat.messages || 0);

            const percentage =
                Math.round(
                    (messages / maxMessages) * 100
                );

            const title =
                this.escape(
                    chat.title || "Untitled Chat"
                );

            const item =
                document.createElement("div");

            item.className = "mb-4";

            item.innerHTML = `

                <div
                    class="d-flex
                           justify-content-between
                           align-items-center mb-2"
                >

                    <div>

                        <span
                            class="badge bg-primary me-2"
                        >
                            #${index + 1}
                        </span>

                        <strong>
                            ${title}
                        </strong>

                    </div>

                    <span class="text-muted">
                        ${messages} messages
                    </span>

                </div>

                <div class="progress" style="height:8px;">

                    <div
                        class="progress-bar"
                        role="progressbar"
                        style="width:${percentage}%"
                        aria-valuenow="${percentage}"
                        aria-valuemin="0"
                        aria-valuemax="100"
                    ></div>

                </div>

            `;

            container.appendChild(item);

        });

    },


    // -----------------------------------------------------
    // Messages Per Chat
    // -----------------------------------------------------

    renderMessagesPerChat(chats) {

        const container =
            document.getElementById(
                "messagesPerChatContainer"
            );

        if (!container)
            return;

        container.innerHTML = "";

        if (!chats || chats.length === 0) {

            container.innerHTML = `
                <div class="text-center text-muted py-4">
                    No data available.
                </div>
            `;

            return;
        }

        const maxMessages =
            Math.max(
                ...chats.map(
                    chat => Number(chat.messages || 0)
                ),
                1
            );

        chats.forEach(chat => {

            const messages =
                Number(chat.messages || 0);

            const percentage =
                Math.round(
                    (messages / maxMessages) * 100
                );

            const title =
                this.escape(
                    chat.title || "Untitled Chat"
                );

            const row =
                document.createElement("div");

            row.className = "mb-3";

            row.innerHTML = `

                <div
                    class="d-flex
                           justify-content-between
                           mb-1"
                >

                    <span
                        class="text-truncate"
                        style="max-width:70%;"
                        title="${title}"
                    >
                        ${title}
                    </span>

                    <strong>
                        ${messages}
                    </strong>

                </div>

                <div
                    class="progress"
                    style="height:6px;"
                >

                    <div
                        class="progress-bar bg-success"
                        style="width:${percentage}%"
                    ></div>

                </div>

            `;

            container.appendChild(row);

        });

    },


    // -----------------------------------------------------
    // Loading
    // -----------------------------------------------------

    showLoading() {

        const refresh =
            document.getElementById(
                "refreshChatDashboard"
            );

        if (!refresh)
            return;

        refresh.disabled = true;

        refresh.innerHTML = `
            <span
                class="spinner-border spinner-border-sm me-1"
            ></span>
            Loading...
        `;

    },


    // -----------------------------------------------------
    // Stop Loading
    // -----------------------------------------------------

    hideLoading() {

        const refresh =
            document.getElementById(
                "refreshChatDashboard"
            );

        if (!refresh)
            return;

        refresh.disabled = false;

        refresh.innerHTML = `
            <i class="bi bi-arrow-clockwise"></i>
            Refresh
        `;

    },


    // -----------------------------------------------------
    // Error
    // -----------------------------------------------------

    showError(message) {

        const box =
            document.getElementById(
                "chatDashboardError"
            );

        const text =
            document.getElementById(
                "chatDashboardErrorMessage"
            );

        if (!box || !text)
            return;

        text.textContent = message;

        box.classList.remove("d-none");

    },


    hideError() {

        const box =
            document.getElementById(
                "chatDashboardError"
            );

        if (!box)
            return;

        box.classList.add("d-none");

    },


    // -----------------------------------------------------
    // Helpers
    // -----------------------------------------------------

    setText(id, value) {

        const element =
            document.getElementById(id);

        if (element) {

            element.textContent =
                value ?? 0;

        }

    },


    number(value) {

        return Number(
            value || 0
        ).toLocaleString();

    },


    formatDate(value) {

        if (!value)
            return "-";

        const date =
            new Date(value);

        if (Number.isNaN(date.getTime()))
            return value;

        return date.toLocaleString();

    },


    escape(value) {

        const div =
            document.createElement("div");

        div.textContent =
            value ?? "";

        return div.innerHTML;

    }

};