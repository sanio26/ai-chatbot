from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
import ollama

app = FastAPI(title="My Free AI Chatbot")

conversation_history = []

@app.get("/")
async def home():
    return HTMLResponse("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Free AI Chatbot</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-gray-900 text-white p-8">
        <div class="max-w-3xl mx-auto">
            <h1 class="text-3xl font-bold mb-6 text-center">🚀 My Free Local AI Chatbot</h1>
            
            <div id="chat" class="space-y-4 mb-8 min-h-[500px] border border-gray-700 p-6 rounded-2xl overflow-y-auto bg-gray-950"></div>
            
            <div class="flex gap-3">
                <input id="msg" type="text" 
                       class="flex-1 bg-gray-800 p-5 rounded-2xl text-lg" 
                       placeholder="Type your message...">
                <button onclick="sendMsg()" 
                        class="bg-green-600 hover:bg-green-700 px-10 py-5 rounded-2xl font-semibold">
                    Send
                </button>
            </div>
        </div>

        <script>
        async function sendMsg() {
            const input = document.getElementById('msg');
            const message = input.value.trim();
            if (!message) return;

            document.getElementById('chat').innerHTML += 
                `<div class="text-right mb-4"><div class="bg-blue-600 inline-block p-4 rounded-2xl">${message}</div></div>`;

            input.value = '';

            const res = await fetch('/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/x-www-form-urlencoded'},
                body: 'message=' + encodeURIComponent(message)
            });
            const data = await res.json();

            document.getElementById('chat').innerHTML += 
                `<div class="mb-4"><div class="bg-gray-700 inline-block p-4 rounded-2xl">${data.reply}</div></div>`;
            
            document.getElementById('chat').scrollTop = document.getElementById('chat').scrollHeight;
        }
        </script>
    </body>
    </html>
    """)

@app.post("/chat")
async def chat(message: str = Form(...)):
    global conversation_history
    conversation_history.append({"role": "user", "content": message})
    
    response = ollama.chat(
        model='llama3.2:3b',        # Change to 'llama3.1:8b' if you downloaded it
        messages=conversation_history
    )
    
    ai_reply = response['message']['content']
    conversation_history.append({"role": "assistant", "content": ai_reply})
    
    return {"reply": ai_reply}