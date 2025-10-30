import os
from groq import Groq
from datetime import datetime
import json
from dotenv import load_dotenv
load_dotenv()

class MentalHealthChatbot:
    def __init__(self):
        # Initialize Groq client with API key
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self.conversation_history = []
        # self.model = "llama-3.1-70b-versatile"
        self.model = "llama-3.3-70b-versatile"



        # System prompt for mental health support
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
        """Add a message to conversation history"""
        self.conversation_history.append({
            "role": role,
            "content": content
        })

    def detect_crisis(self, message):
        """Detect crisis keywords in user message"""
        crisis_keywords = [
            "suicide", "kill myself", "end my life", "want to die", 
            "no reason to live", "better off dead", "self harm"
        ]
        return any(keyword in message.lower() for keyword in crisis_keywords)

    def get_crisis_response(self):
        """Return crisis support resources"""
        return """I'm really concerned about what you're sharing. Your life matters, and there are people who want to help you right now.

**IMMEDIATE CRISIS RESOURCES:**
🆘 National Suicide Prevention Lifeline: 988 (US)
🆘 Crisis Text Line: Text HOME to 741741
🆘 International: findahelpline.com

Please reach out to one of these services immediately. They have trained counselors available 24/7 who can provide the support you need right now.

Would you like to talk about what's making you feel this way, or would you prefer help finding local resources?"""

    def chat(self, user_message):
        """Process user message and generate response"""
        # Check for crisis situations
        if self.detect_crisis(user_message):
            crisis_response = self.get_crisis_response()
            self.add_message("user", user_message)
            self.add_message("assistant", crisis_response)
            return crisis_response

        # Add user message to history
        self.add_message("user", user_message)

        # Prepare messages for API call
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history)

        try:
            # Call Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
                top_p=0.9
            )

            assistant_message = response.choices[0].message.content
            self.add_message("assistant", assistant_message)
            
            return assistant_message

        except Exception as e:
            error_msg = f"I apologize, but I encountered an error: {str(e)}. Please try again."
            return error_msg

    def save_conversation(self, filename="conversation_log.json"):
        """Save conversation history to file"""
        with open(filename, 'w') as f:
            json.dump({
                "timestamp": datetime.now().isoformat(),
                "conversation": self.conversation_history
            }, f, indent=2)

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []


def main():
    """Main function to run the chatbot"""
    print("=" * 60)
    print("Mental Health Support Chatbot".center(60))
    print("=" * 60)
    print("\nWelcome! I'm here to listen and support you.")
    print("Type 'quit' to exit, 'clear' to start a new conversation")
    print("Type 'save' to save the conversation\n")
    print("-" * 60)

    # Check for API key
    if not os.environ.get("GROQ_API_KEY"):
        print("\n⚠️  ERROR: GROQ_API_KEY not found in environment variables")
        print("Please set your API key: export GROQ_API_KEY='your-api-key'")
        print("Get free API key at: https://console.groq.com/")
        return

    chatbot = MentalHealthChatbot()

    # Initial greeting
    greeting = """Hello! I'm here to provide a listening ear and emotional support. 

How are you feeling today? Feel free to share what's on your mind."""
    
    print(f"\n🤖 Chatbot: {greeting}\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() == 'quit':
                print("\n💙 Take care of yourself. Remember, you're not alone.")
                break

            if user_input.lower() == 'clear':
                chatbot.clear_history()
                print("\n✓ Conversation cleared. Starting fresh!\n")
                continue

            if user_input.lower() == 'save':
                chatbot.save_conversation()
                print("\n✓ Conversation saved to conversation_log.json\n")
                continue

            # Get response from chatbot
            response = chatbot.chat(user_input)
            print(f"\n🤖 Chatbot: {response}\n")

        except KeyboardInterrupt:
            print("\n\n💙 Take care! Goodbye.")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    main()