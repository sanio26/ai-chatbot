const chatWindow = document.getElementById('chat-window');
const messageInput = document.getElementById('message-input');
const sendBtn = document.getElementById('send-btn');
const voiceBtn = document.getElementById('voice-btn');
const attachBtn = document.getElementById('attach-btn');
const imageUpload = document.getElementById('image-upload');

let currentImage = null;

function addMessage(text, isUser, imageUrl = null) {
    const div = document.createElement('div');
    div.className = `flex ${isUser ? 'justify-end' : 'justify-start'}`;
    div.innerHTML = `
        <div class="${isUser ? 'bg-blue-600' : 'bg-gray-700'} max-w-[75%] rounded-2xl px-5 py-3">
            ${imageUrl ? `<img src="${imageUrl}" class="max-w-xs rounded-lg mb-2">` : ''}
            <p class="whitespace-pre-wrap">${text}</p>
        </div>
    `;
    chatWindow.appendChild(div);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

// Send Message
async function sendMessage() {
    const message = messageInput.value.trim();
    if (!message && !currentImage) return;

    if (currentImage) {
        addMessage("📸 Image sent", true, URL.createObjectURL(currentImage));
    } else {
        addMessage(message, true);
    }

    const formData = new FormData();
    formData.append('message', message || "Describe this image");
    if (currentImage) formData.append('image', currentImage);

    try {
        const res = await fetch('/chat', {
            method: 'POST',
            body: formData
        });
        const data = await res.json();
        addMessage(data.reply, false);
    } catch (e) {
        addMessage("Sorry, something went wrong.", false);
    }

    messageInput.value = '';
    currentImage = null;
}

// Event Listeners
sendBtn.addEventListener('click', sendMessage);
messageInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendMessage();
});

voiceBtn.addEventListener('click', () => {
    const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
    recognition.onresult = (event) => {
        messageInput.value = event.results[0][0].transcript;
        sendMessage();
    };
    recognition.start();
});

attachBtn.addEventListener('click', () => imageUpload.click());
imageUpload.addEventListener('change', (e) => {
    currentImage = e.target.files[0];
    addMessage("📸 Image ready", true);
});