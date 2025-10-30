const chatContainer = document.getElementById('chatContainer');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const typingIndicator = document.getElementById('typingIndicator');

function addMessage(content, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user' : 'bot'}`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = formatMessage(content);
    
    messageDiv.appendChild(contentDiv);
    
    // Insert before typing indicator
    chatContainer.insertBefore(messageDiv, typingIndicator);
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

function formatMessage(text) {
    text = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    text = text.replace(/\n/g, '<br>');
    return text;
}

function showTyping() {
    typingIndicator.style.display = 'block';
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

function hideTyping() {
    typingIndicator.style.display = 'none';
}

async function sendMessage() {
    const message = messageInput.value.trim();
    if (!message) return;

    addMessage(message, true);
    messageInput.value = '';
    sendBtn.disabled = true;
    showTyping();

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });

        const data = await response.json();
        hideTyping();
        
        if (data.response) {
            addMessage(data.response, false);
        } else {
            addMessage('I apologize, but I encountered an error. Please try again.', false);
        }
    } catch (error) {
        hideTyping();
        addMessage('Connection error. Please check your internet and try again.', false);
    } finally {
        sendBtn.disabled = false;
        messageInput.focus();
    }
}

async function clearChat() {
    if (confirm('Are you sure you want to clear the conversation?')) {
        try {
            await fetch('/clear', { method: 'POST' });
            chatContainer.innerHTML = '<div class="typing-indicator" id="typingIndicator"><span></span><span></span><span></span></div>';
            addMessage("Hello! I'm here to provide a listening ear and emotional support. How are you feeling today?", false);
        } catch (error) {
            alert('Error clearing chat');
        }
    }
}

function showEmergencyResources() {
    const resources = `
        <strong>🆘 IMMEDIATE CRISIS RESOURCES:</strong><br><br>
        <strong>United States:</strong><br>
        • National Suicide Prevention Lifeline: 988<br>
        • Crisis Text Line: Text HOME to 741741<br>
        • SAMHSA Helpline: 1-800-662-4357<br><br>
        <strong>International:</strong><br>
        • Find a helpline: findahelpline.com<br>
        • Befrienders Worldwide: befrienders.org<br><br>
        <strong>Remember:</strong> You are not alone. Help is available 24/7.
    `;
    addMessage(resources, false);
}

function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

window.onload = () => {
    messageInput.focus();
};
