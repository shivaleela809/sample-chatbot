import os
import json
from datetime import datetime
from groq import Groq


class MentalHealthChatbot:
    def __init__(self):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        # self.model = "llama-3.1-70b-versatile"
        self.model = "llama-3.3-70b-versatile"

        self.conversation_history = []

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

    def add_message(self, role, content):
        """Add a message to the conversation"""
        self.conversation_history.append({"role": role, "content": content})

    def detect_crisis(self, message):
        """Detect if the user is in crisis"""
        crisis_keywords = [
            "suicide", "kill myself", "end my life", "want to die",
            "no reason to live", "better off dead", "self harm"
        ]
        return any(keyword in message.lower() for keyword in crisis_keywords)

    def get_crisis_response(self):
        """Return immediate help information"""
        return """⚠️ It sounds like you might be in crisis. Your life matters.

**Immediate Support:**
- 🇺🇸 US: Dial **988** (Suicide & Crisis Lifeline)
- Text **HOME** to **741741** (Crisis Text Line)
- 🌍 International: [findahelpline.com](https://findahelpline.com)

Please reach out to someone right now. You deserve help and support."""

    def chat(self, user_message):
        """Generate chatbot response"""
        if self.detect_crisis(user_message):
            response = self.get_crisis_response()
            self.add_message("assistant", response)
            return response

        self.add_message("user", user_message)
        messages = [{"role": "system", "content": self.system_prompt}] + self.conversation_history

        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
                top_p=0.9
            )
            reply = completion.choices[0].message.content
            self.add_message("assistant", reply)
            return reply
        except Exception as e:
            return f"An error occurred while connecting to the chatbot service: {str(e)}"

    def save_conversation(self, path="data/conversation_logs/session.json"):
        """Save the conversation history"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump({
                "timestamp": datetime.now().isoformat(),
                "conversation": self.conversation_history
            }, f, indent=2)
