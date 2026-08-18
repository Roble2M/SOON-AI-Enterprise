// =========================================================
// SOON AI Enterprise
// Chat Analytics Dashboard Controller
// =========================================================

class ChatDashboard {

    constructor() {

        this.initialized = false;

        this.refreshButton =
            document.getElementById(
                "refreshChatDashboard"
            );

        this.registerEvents();

        this.init();

    }


    // =====================================================
    // Initialize
    // =====================================================

    async init() {

        if (
            !document.getElementById(
                "chatAnalyticsDashboard"
            )
        ) {

            console.log(
                "Chat Analytics Dashboard not found."
            );

            return;

        }

        this.initialized = true;

        console.log(
            "SOON AI Chat Dashboard initialized."
        );

        await this.load();

    }


    // =====================================================
    // Events
    // =====================================================

    registerEvents() {

        if (!this.refreshButton)
            return;

        this.refreshButton.addEventListener(
            "click",
            async () => {

                await this.load();

            }
        );

    }


    // =====================================================
    // Load Everything
    // =====================================================

    async load() {

        if (!this.initialized)
            return;

        console.log(
            "Loading Chat Dashboard..."
        );

        ChatDashboardUI.hideError();

        ChatDashboardUI.showLoading();

        try {

            const [
                overview,
                recentChats,
                recentMessages,
                topChats,
                messagesPerChat
            ] = await Promise.all([

                ChatDashboardAPI.overview(),

                ChatDashboardAPI.recentChats(),

                ChatDashboardAPI.recentMessages(),

                ChatDashboardAPI.topChats(),

                ChatDashboardAPI.messagesPerChat()

            ]);


            console.log(
                "Chat Dashboard Overview:",
                overview
            );


            ChatDashboardUI.renderOverview(
                overview
            );

            ChatDashboardUI.renderRecentChats(
                recentChats
            );

            ChatDashboardUI.renderRecentMessages(
                recentMessages
            );

            ChatDashboardUI.renderTopChats(
                topChats
            );

            ChatDashboardUI.renderMessagesPerChat(
                messagesPerChat
            );


            console.log(
                "Chat Dashboard loaded successfully."
            );

            return {
                overview,
                recentChats,
                recentMessages,
                topChats,
                messagesPerChat
            };

        }

        catch (error) {

            console.error(
                "Chat Dashboard Error:",
                error
            );

            ChatDashboardUI.showError(
                error.message ||
                "Unable to load Chat Analytics."
            );

            throw error;

        }

        finally {

            ChatDashboardUI.hideLoading();

        }

    }

}


// =========================================================
// Initialize
// =========================================================

function initializeChatDashboard() {

    if (
        !document.getElementById(
            "chatAnalyticsDashboard"
        )
    ) {

        return null;

    }

    const dashboard =
        new ChatDashboard();


    // -----------------------------------------
    // Global refresh function
    // -----------------------------------------

    window.refreshChatDashboard =
        async function () {

            if (
                !dashboard.initialized
            ) {

                return;

            }

            return dashboard.load();

        };


    return dashboard;

}


// =========================================================
// Global
// =========================================================

window.initializeChatDashboard =
    initializeChatDashboard;


// =========================================================
// Auto Initialize
// =========================================================

