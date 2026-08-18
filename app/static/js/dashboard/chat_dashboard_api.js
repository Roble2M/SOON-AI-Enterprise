// =========================================================
// SOON AI Enterprise
// Chat Dashboard API
// =========================================================

const ChatDashboardAPI = {

    BASE_URL: "/api/chat-analytics",

    // -----------------------------------------------------
    // Overview
    // -----------------------------------------------------

    async overview() {

        const response = await fetch(
            `${this.BASE_URL}/overview`,
            {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                }
            }
        );

        if (!response.ok) {

            throw new Error(
                `Overview request failed: ${response.status}`
            );

        }

        return await response.json();
    },


    // -----------------------------------------------------
    // Recent Chats
    // -----------------------------------------------------

    async recentChats() {

        const response = await fetch(
            `${this.BASE_URL}/recent-chats`,
            {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                }
            }
        );

        if (!response.ok) {

            throw new Error(
                `Recent chats request failed: ${response.status}`
            );

        }

        return await response.json();
    },


    // -----------------------------------------------------
    // Recent Messages
    // -----------------------------------------------------

    async recentMessages() {

        const response = await fetch(
            `${this.BASE_URL}/recent-messages`,
            {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                }
            }
        );

        if (!response.ok) {

            throw new Error(
                `Recent messages request failed: ${response.status}`
            );

        }

        return await response.json();
    },


    // -----------------------------------------------------
    // Top Chats
    // -----------------------------------------------------

    async topChats() {

        const response = await fetch(
            `${this.BASE_URL}/top-chats`,
            {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                }
            }
        );

        if (!response.ok) {

            throw new Error(
                `Top chats request failed: ${response.status}`
            );

        }

        return await response.json();
    },


    // -----------------------------------------------------
    // Messages Per Chat
    // -----------------------------------------------------

    async messagesPerChat() {

        const response = await fetch(
            `${this.BASE_URL}/messages-per-chat`,
            {
                method: "GET",
                headers: {
                    "Accept": "application/json"
                }
            }
        );

        if (!response.ok) {

            throw new Error(
                `Messages per chat request failed: ${response.status}`
            );

        }

        return await response.json();
    }

};