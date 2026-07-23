// ===============================
// SOON AI Enterprise
// AI Workspace
// ===============================

const chatWindow = document.getElementById("chat-window");
const promptInput = document.getElementById("prompt");
const sendBtn = document.getElementById("send-btn");

// -------------------------------
// Auto Scroll
// -------------------------------

function scrollBottom() {
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

// -------------------------------
// Create Message
// -------------------------------

function createMessage(role, text) {

    const wrapper = document.createElement("div");

    wrapper.className =
        role === "user"
            ? "user-message"
            : "assistant-message";

    wrapper.innerHTML = `
        <div class="avatar">
            ${role === "user" ? "👤" : "🤖"}
        </div>

        <div class="bubble">

            ${text}

        </div>
    `;

    chatWindow.appendChild(wrapper);

    scrollBottom();

    return wrapper;

}

// -------------------------------
// Loading Message
// -------------------------------

function createThinking() {

    return createMessage(
        "assistant",
        `<span class="thinking">
            ⏳ Thinking...
        </span>`
    );

}

// -------------------------------
// Send Message
// -------------------------------

async function sendMessage() {

    const prompt = promptInput.value.trim();

    if (!prompt) return;

    createMessage("user", prompt);

    promptInput.value = "";

    promptInput.focus();

    sendBtn.disabled = true;

    const thinking = createThinking();

    try {

        const response = await fetch("/api/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                prompt
            })

        });

        if (!response.ok) {

            throw new Error("Server Error");

        }

        const data = await response.json();

        thinking.querySelector(".bubble").innerHTML = `

            <strong>SOON AI</strong>
           
            ${data.answer}

        `;

    }

    catch (error) {

        thinking.querySelector(".bubble").innerHTML = `

            <strong style="color:red">

                Error

            </strong>

            <br>

            ${error.message}

        `;

    }

    sendBtn.disabled = false;

    scrollBottom();

}

// -------------------------------
// Events
// -------------------------------

sendBtn.addEventListener("click", sendMessage);

promptInput.addEventListener("keydown", function(e){

    if(e.key==="Enter" && !e.shiftKey){

        e.preventDefault();

        sendMessage();

    }

});

// -------------------------------
// Welcome
// -------------------------------

scrollBottom();

console.log("SOON AI Workspace Ready");