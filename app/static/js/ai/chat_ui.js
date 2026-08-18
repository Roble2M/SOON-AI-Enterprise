// ========================================
// SOON AI Enterprise
// Chat UI
// ========================================


// ----------------------------------------
// DOM
// ----------------------------------------

const messagesContainer =
    document.getElementById("messagesContainer");

const chatList =
    document.getElementById("chatList");

const chatTitle =
    document.getElementById("chatTitle");

const messageInput =
    document.getElementById("messageInput");

const sendButton =
    document.getElementById("sendButton");

const typingIndicator =
    document.getElementById("typingIndicator");

const welcomeContainer =
    document.getElementById("welcomeContainer");


// ----------------------------------------
// Escape HTML
// ----------------------------------------

function escapeHtml(value) {

    const div =
        document.createElement("div");

    div.textContent =
        value ?? "";

    return div.innerHTML;
}


// ----------------------------------------
// Format Date
// ----------------------------------------

function formatDate(value) {

    if (!value)
        return "";

    const date =
        new Date(value);

    if (Number.isNaN(date.getTime()))
        return "";

    return date.toLocaleString();

}


// ----------------------------------------
// Render Chat List
// ----------------------------------------

export function renderChats(
    chats,
    activeChatId
) {

    if (!chatList)
        return;

    if (!chats || chats.length === 0) {

        chatList.innerHTML = `

            <div class="empty-chat">

                <i class="bi bi-chat-left-text fs-3"></i>

                <div class="mt-2">
                    No chats yet
                </div>

            </div>

        `;

        return;

    }


    chatList.innerHTML = "";


    chats.forEach(chat => {

        const item =
            document.createElement("div");

        item.className =
            "chat-item" +
            (
                Number(chat.id) ===
                Number(activeChatId)
                    ? " active"
                    : ""
            );


        item.dataset.id =
            chat.id;


        item.innerHTML = `

            <div class="chat-item-title">

                <i class="bi bi-chat-left me-1"></i>

                ${escapeHtml(chat.title)}

            </div>

            <div class="chat-item-date">

                ${formatDate(chat.updated_at)}

            </div>

        `;


        chatList.appendChild(item);

    });

}


// ----------------------------------------
// Render History
// ----------------------------------------

export function renderMessages(messages) {

    if (!messagesContainer)
        return;


    messagesContainer.innerHTML = "";


    if (!messages || messages.length === 0) {

        messagesContainer.appendChild(
            createWelcome()
        );

        return;

    }


    messages.forEach(message => {

        appendMessage(
            message.role,
            message.content,
            message.created_at
        );

    });


    scrollToBottom();

}


// ----------------------------------------
// Append Message
// ----------------------------------------

export function appendMessage(
    role,
    content,
    createdAt = null
) {

    const row =
        document.createElement("div");

    row.className =
        `message-row ${role}`;


    const wrapper =
        document.createElement("div");


    const bubble =
        document.createElement("div");

    bubble.className =
        "message-bubble";


    bubble.innerHTML =
        escapeHtml(content)
            .replace(/\n/g, "<br>");


    wrapper.appendChild(bubble);


    if (createdAt) {

        const meta =
            document.createElement("div");

        meta.className =
            "message-meta";

        meta.textContent =
            formatDate(createdAt);

        wrapper.appendChild(meta);

    }


    row.appendChild(wrapper);

    messagesContainer.appendChild(row);


    if (welcomeContainer) {

        welcomeContainer.remove();

    }


    scrollToBottom();


    return row;

}


// ----------------------------------------
// Append AI Response
// ----------------------------------------

export function appendAssistantResponse(
    result
) {

    const row =
        appendMessage(
            "assistant",
            result.answer
        );


    if (
        result.sources &&
        result.sources.length
    ) {

        renderSources(
            row,
            result.sources
        );

    }

}


// ----------------------------------------
// Sources
// ----------------------------------------

function renderSources(
    messageRow,
    sources
) {

    const wrapper =
        messageRow.firstElementChild;

    if (!wrapper)
        return;


    const container =
        document.createElement("div");

    container.className =
        "sources-container";


    const title =
        document.createElement("div");

    title.className =
        "fw-semibold small mb-1";

    title.innerHTML =
        `<i class="bi bi-book"></i> Sources`;

    container.appendChild(title);


    sources.forEach((source, index) => {

        const item =
            document.createElement("div");

        item.className =
            "source-item";

        const name =
            source.filename ||
            source.original_name ||
            source.name ||
            `Source ${index + 1}`;


        item.innerHTML = `

            <i class="bi bi-file-earmark-text"></i>

            ${escapeHtml(name)}

        `;


        container.appendChild(item);

    });


    wrapper.appendChild(container);

}


// ----------------------------------------
// Chat Title
// ----------------------------------------

export function setChatTitle(title) {

    if (!chatTitle)
        return;

    chatTitle.textContent =
        title || "New Chat";

}


// ----------------------------------------
// Typing Indicator
// ----------------------------------------

export function showTyping() {

    if (!typingIndicator)
        return;

    typingIndicator.style.display =
        "block";

    scrollToBottom();

}


export function hideTyping() {

    if (!typingIndicator)
        return;

    typingIndicator.style.display =
        "none";

}


// ----------------------------------------
// Sending State
// ----------------------------------------

export function setSending(
    sending
) {

    if (sendButton) {

        sendButton.disabled =
            sending;

    }

    if (messageInput) {

        messageInput.disabled =
            sending;

    }

}


// ----------------------------------------
// Clear Input
// ----------------------------------------

export function clearInput() {

    if (!messageInput)
        return;

    messageInput.value = "";

    messageInput.style.height =
        "auto";

}


// ----------------------------------------
// Get Input
// ----------------------------------------

export function getInputValue() {

    if (!messageInput)
        return "";

    return messageInput.value.trim();

}


// ----------------------------------------
// Focus Input
// ----------------------------------------

export function focusInput() {

    if (!messageInput)
        return;

    messageInput.focus();

}


// ----------------------------------------
// Scroll
// ----------------------------------------

export function scrollToBottom() {

    if (!messagesContainer)
        return;

    setTimeout(() => {

        messagesContainer.scrollTop =
            messagesContainer.scrollHeight;

    }, 50);

}


// ----------------------------------------
// Welcome
// ----------------------------------------

function createWelcome() {

    const container =
        document.createElement("div");

    container.className =
        "welcome-container";

    container.innerHTML = `

        <div>

            <div class="welcome-icon">

                <i class="bi bi-stars"></i>

            </div>

            <h3>
                How can I help you?
            </h3>

            <p class="text-muted">

                Ask SOON AI anything about your
                documents, network infrastructure,
                or other topics.

            </p>

        </div>

    `;

    return container;

}


// ----------------------------------------
// Error
// ----------------------------------------

export function showError(message) {

    appendMessage(
        "assistant",
        `⚠️ ${message}`
    );

}


// ----------------------------------------
// Auto Resize
// ----------------------------------------

export function initializeInputResize() {

    if (!messageInput)
        return;


    messageInput.addEventListener(
        "input",
        () => {

            messageInput.style.height =
                "auto";

            messageInput.style.height =
                Math.min(
                    messageInput.scrollHeight,
                    150
                ) + "px";

        }
    );

}


// ----------------------------------------
// Search Chat List
// ----------------------------------------

export function filterChats(
    keyword
) {

    if (!chatList)
        return;


    const search =
        keyword
            .trim()
            .toLowerCase();


    const items =
        chatList.querySelectorAll(
            ".chat-item"
        );


    items.forEach(item => {

        const text =
            item.textContent
                .toLowerCase();


        item.style.display =
            !search ||
            text.includes(search)
                ? ""
                : "none";

    });

}