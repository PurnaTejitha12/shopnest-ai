const input = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const chatMessages = document.getElementById("chatMessages");


sendButton.addEventListener("click", sendMessage);


input.addEventListener("keypress", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});


function useExample(message) {

    input.value = message;

    input.focus();

}


function addMessage(message, type, intent = null, confidence = null) {

    const messageDiv = document.createElement("div");

    messageDiv.className = `message ${type}`;


    const content = document.createElement("div");

    content.className = "message-content";

    content.innerText = message;


    messageDiv.appendChild(content);

    chatMessages.appendChild(messageDiv);


    if (intent) {

        const info = document.createElement("div");

        info.className = "intent-info";

        info.innerText =
            `Intent: ${intent} • Confidence: ${(confidence * 100).toFixed(1)}%`;

        content.appendChild(info);

    }


    chatMessages.scrollTop = chatMessages.scrollHeight;

}


async function sendMessage() {

    const message = input.value.trim();


    if (!message) {
        return;
    }


    // Display user message

    addMessage(message, "user");


    input.value = "";

    sendButton.disabled = true;

    sendButton.innerText = "...";


    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });


        if (!response.ok) {

            throw new Error("API request failed");

        }


        const data = await response.json();


        // Display bot response

        addMessage(
            data.response,
            "bot",
            data.intent,
            data.confidence
        );


    } catch (error) {

        console.error(error);


        addMessage(
            "Sorry, something went wrong. Please try again.",
            "bot"
        );

    }


    sendButton.disabled = false;

    sendButton.innerText = "Send";

    input.focus();

}