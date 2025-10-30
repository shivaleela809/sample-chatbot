from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import os
from groq import Groq
from datetime import datetime
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
CORS(app)

class MentalHealthChatbot:
    def __init__(self):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self.model = "llama-3.1-70b-versatile"
        
        self.system_prompt = """You are a compassionate and empathetic mental health support chatbot. Your role is to:

1. Listen actively and validate the user's feelings
2. Provide emotional support and encouragement
3. Suggest healthy coping strategies and self-care techniques
4. Ask thoughtful questions to understand their situation better
5. Never diagnose mental health conditions
6. Encourage professional help when needed
7. Be warm, non-judgmental, and supportive

IMPORTANT DISCLAIMERS:
- You are NOT a replacement for professional mental health care
- In case of emergency or suicidal thoughts, always urge them to contact emergency services (988 in US, local crisis hotline)
- Maintain confidentiality and create a safe space

Always respond with empathy, understanding, and hope."""

    def detect_crisis(self, message):
        crisis_keywords = [
            "suicide", "kill myself", "end my life", "want to die", 
            "no reason to live", "better off dead", "self harm"
        ]
        return any(keyword in message.lower() for keyword in crisis_keywords)

    def get_crisis_response(self):
        return """I'm really concerned about what you're sharing. Your life matters, and there are people who want to help you right now.

**IMMEDIATE CRISIS RESOURCES:**
🆘 National Suicide Prevention Lifeline: 988 (US)
🆘 Crisis Text Line: Text HOME to 741741
🆘 International: findahelpline.com

Please reach out to one of these services immediately. They have trained counselors available 24/7 who can provide the support you need right now.

Would you like to talk about what's making you feel this way, or would you prefer help finding local resources?"""

    def chat(self, user_message, conversation_history):
        if self.detect_crisis(user_message):
            return self.get_crisis_response()

        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(conversation_history)
        messages.append({"role": "user", "content": user_message})

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
                top_p=0.9
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"I apologize, but I encountered an error. Please try again."

chatbot = MentalHealthChatbot()

@app.route('/')
def index():
    if 'conversation' not in session:
        session['conversation'] = []
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '').strip()
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    if 'conversation' not in session:
        session['conversation'] = []
    
    # Get bot response
    bot_response = chatbot.chat(user_message, session['conversation'])
    
    # Update conversation history
    session['conversation'].append({"role": "user", "content": user_message})
    session['conversation'].append({"role": "assistant", "content": bot_response})
    session.modified = True
    
    return jsonify({
        'response': bot_response,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/clear', methods=['POST'])
def clear_conversation():
    session['conversation'] = []
    session.modified = True
    return jsonify({'message': 'Conversation cleared'})

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    if not os.environ.get("GROQ_API_KEY"):
        print("⚠️  WARNING: GROQ_API_KEY not found!")
        print("Set it using: export GROQ_API_KEY='your-key'")
    
    print("🚀 Starting Mental Health Chatbot Web Server...")
    print("📱 Open your browser to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)