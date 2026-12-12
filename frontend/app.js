
console.log("CampusIQ: JavaScript loaded successfully.");

const chatForm = document.getElementById("chatForm");
const questionInput = document.getElementById("questionInput");
const chatMessages = document.getElementById("chatMessages");
const sendBtn = document.getElementById("sendBtn");
const newChatBtn = document.getElementById("newChatBtn");

if (!chatForm || !questionInput || !chatMessages || !sendBtn || !newChatBtn) {
    console.error("CampusIQ: Required HTML elements are missing.");
} else {

    console.log("CampusIQ: All HTML elements found.");

    function showWelcome() {
        chatMessages.replaceChildren();

        const welcome = document.createElement("div");
        welcome.className = "welcome-message";

        const icon = document.createElement("div");
        icon.className = "welcome-icon";
        icon.textContent = "🎓";

        const heading = document.createElement("h1");
        heading.textContent = "Welcome to CampusIQ";

        const description = document.createElement("p");
        description.textContent =
            "Ask me about university policies, attendance, examinations, admissions, and academic information.";

        welcome.append(icon, heading, description);
        chatMessages.appendChild(welcome);
    }

    // Display messages without showing retrieved sources.
    function addMessage(text, sender) {
        const message = document.createElement("div");
        message.className = `message ${sender}`;

        const bubble = document.createElement("div");
        bubble.className = "message-bubble";
        bubble.textContent = String(text ?? "");

        message.appendChild(bubble);
        chatMessages.appendChild(message);

        chatMessages.scrollTop = chatMessages.scrollHeight;

        return message;
    }

    // Handle chatbot questions.
    chatForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        console.log("CampusIQ: Send button clicked.");

        const question = questionInput.value.trim();

        if (!question) return;

        addMessage(question, "user");

        questionInput.value = "";
        sendBtn.disabled = true;
        sendBtn.textContent = "Thinking...";

        const loadingMessage = addMessage(
            "Searching university documents and preparing your answer...",
            "assistant"
        );

        try {
            console.log("CampusIQ: Sending request to backend.");

            const response = await fetch("/api/v1/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ question })
            });

            console.log("CampusIQ: HTTP status:", response.status);

            const responseText = await response.text();
            console.log("CampusIQ: Backend response:", responseText);

            let data;

            try {
                data = JSON.parse(responseText);
            } catch {
                throw new Error("Backend returned an invalid JSON response.");
            }

            if (!response.ok) {
                throw new Error(
                    data.detail || `Request failed (${response.status})`
                );
            }

            if (!data.answer) {
                throw new Error("No answer was returned by the backend.");
            }

            loadingMessage.remove();

            // Display only the answer, not the sources.
            addMessage(data.answer, "assistant");

            console.log("CampusIQ: Answer displayed successfully.");

        } catch (error) {
            console.error("CampusIQ error:", error);

            loadingMessage.remove();

            addMessage(
                `Unable to get an answer: ${error.message}`,
                "assistant"
            );

        } finally {
            sendBtn.disabled = false;
            sendBtn.textContent = "Send";
            questionInput.focus();
        }
    });

    // Start a new chat.
    newChatBtn.addEventListener("click", showWelcome);

    showWelcome();

    console.log("CampusIQ: Ready.");
}
