# import os
# from groq import Groq
# from datetime import datetime
# import json
# import matplotlib.pyplot as plt
# import pandas as pd
# from textblob import TextBlob
# import numpy as np

# class MentalHealthAnalytics:
#     """Track and visualize mental health metrics"""
    
#     def __init__(self):
#         self.sessions = []
#         self.sentiment_history = []
#         self.emotion_keywords = {
#             'anxiety': ['anxious', 'worried', 'nervous', 'panic', 'stress', 'overwhelmed'],
#             'depression': ['sad', 'depressed', 'hopeless', 'empty', 'worthless', 'lonely'],
#             'happiness': ['happy', 'joy', 'excited', 'good', 'great', 'wonderful'],
#             'anger': ['angry', 'furious', 'frustrated', 'annoyed', 'irritated'],
#             'fear': ['scared', 'afraid', 'terrified', 'frightened']
#         }
    
#     def analyze_sentiment(self, text):
#         """Analyze sentiment using TextBlob"""
#         blob = TextBlob(text)
#         polarity = blob.sentiment.polarity  # -1 to 1
#         subjectivity = blob.sentiment.subjectivity  # 0 to 1
#         return polarity, subjectivity
    
#     def detect_emotions(self, text):
#         """Detect emotions from text"""
#         text_lower = text.lower()
#         detected_emotions = {}
        
#         for emotion, keywords in self.emotion_keywords.items():
#             count = sum(1 for keyword in keywords if keyword in text_lower)
#             if count > 0:
#                 detected_emotions[emotion] = count
        
#         return detected_emotions
    
#     def add_session_data(self, user_message, sentiment_score):
#         """Record session data"""
#         self.sessions.append({
#             'timestamp': datetime.now(),
#             'message': user_message,
#             'sentiment': sentiment_score,
#             'emotions': self.detect_emotions(user_message)
#         })
#         self.sentiment_history.append(sentiment_score)
    
#     def plot_sentiment_trend(self):
#         """Plot sentiment trend over conversation"""
#         if len(self.sentiment_history) < 2:
#             print("\n⚠️  Need at least 2 messages to show trend")
#             return
        
#         fig, ax = plt.subplots(figsize=(10, 6))
        
#         x = range(1, len(self.sentiment_history) + 1)
#         y = self.sentiment_history
        
#         # Plot line
#         ax.plot(x, y, marker='o', linewidth=2, markersize=8, 
#                 color='#667eea', label='Sentiment Score')
        
#         # Add horizontal reference line at 0
#         ax.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
        
#         # Color zones
#         ax.axhspan(-1, -0.3, alpha=0.1, color='red', label='Negative')
#         ax.axhspan(-0.3, 0.3, alpha=0.1, color='yellow', label='Neutral')
#         ax.axhspan(0.3, 1, alpha=0.1, color='green', label='Positive')
        
#         ax.set_xlabel('Message Number', fontsize=12, fontweight='bold')
#         ax.set_ylabel('Sentiment Score', fontsize=12, fontweight='bold')
#         ax.set_title('Your Emotional Journey During This Conversation', 
#                      fontsize=14, fontweight='bold', pad=20)
#         ax.set_ylim(-1, 1)
#         ax.grid(True, alpha=0.3)
#         ax.legend()
        
#         plt.tight_layout()
#         filename = f'sentiment_trend_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
#         plt.savefig(filename, dpi=300, bbox_inches='tight')
#         print(f"\n✅ Sentiment trend saved as: {filename}")
#         plt.show()
    
#     def plot_emotion_distribution(self):
#         """Plot emotion distribution pie chart"""
#         all_emotions = {}
        
#         for session in self.sessions:
#             for emotion, count in session['emotions'].items():
#                 all_emotions[emotion] = all_emotions.get(emotion, 0) + count
        
#         if not all_emotions:
#             print("\n⚠️  No specific emotions detected yet")
#             return
        
#         fig, ax = plt.subplots(figsize=(10, 8))
        
#         colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#f7b731', '#5f27cd']
#         explode = [0.05] * len(all_emotions)
        
#         wedges, texts, autotexts = ax.pie(
#             all_emotions.values(), 
#             labels=all_emotions.keys(),
#             autopct='%1.1f%%',
#             startangle=90,
#             colors=colors[:len(all_emotions)],
#             explode=explode,
#             textprops={'fontsize': 12, 'fontweight': 'bold'}
#         )
        
#         ax.set_title('Emotion Distribution in Your Conversation', 
#                      fontsize=14, fontweight='bold', pad=20)
        
#         plt.tight_layout()
#         filename = f'emotion_distribution_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
#         plt.savefig(filename, dpi=300, bbox_inches='tight')
#         print(f"✅ Emotion distribution saved as: {filename}")
#         plt.show()
    
#     def plot_session_summary(self):
#         """Create comprehensive dashboard"""
#         if len(self.sessions) < 3:
#             print("\n⚠️  Need at least 3 messages for summary dashboard")
#             return
        
#         fig = plt.figure(figsize=(15, 10))
        
#         # 1. Sentiment Trend
#         ax1 = plt.subplot(2, 2, 1)
#         ax1.plot(range(1, len(self.sentiment_history) + 1), 
#                 self.sentiment_history, marker='o', linewidth=2, 
#                 color='#667eea')
#         ax1.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
#         ax1.set_title('Sentiment Trend', fontweight='bold')
#         ax1.set_xlabel('Message Number')
#         ax1.set_ylabel('Sentiment Score')
#         ax1.grid(True, alpha=0.3)
        
#         # 2. Emotion Distribution
#         all_emotions = {}
#         for session in self.sessions:
#             for emotion, count in session['emotions'].items():
#                 all_emotions[emotion] = all_emotions.get(emotion, 0) + count
        
#         if all_emotions:
#             ax2 = plt.subplot(2, 2, 2)
#             colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#f7b731', '#5f27cd']
#             ax2.pie(all_emotions.values(), labels=all_emotions.keys(),
#                    autopct='%1.1f%%', colors=colors[:len(all_emotions)])
#             ax2.set_title('Emotion Distribution', fontweight='bold')
        
#         # 3. Sentiment Statistics
#         ax3 = plt.subplot(2, 2, 3)
#         stats = {
#             'Average': np.mean(self.sentiment_history),
#             'Max': np.max(self.sentiment_history),
#             'Min': np.min(self.sentiment_history),
#             'Latest': self.sentiment_history[-1]
#         }
#         bars = ax3.bar(stats.keys(), stats.values(), 
#                       color=['#667eea', '#45b7d1', '#ff6b6b', '#4ecdc4'])
#         ax3.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
#         ax3.set_title('Sentiment Statistics', fontweight='bold')
#         ax3.set_ylabel('Sentiment Score')
#         ax3.set_ylim(-1, 1)
        
#         # Add value labels on bars
#         for bar in bars:
#             height = bar.get_height()
#             ax3.text(bar.get_x() + bar.get_width()/2., height,
#                     f'{height:.2f}', ha='center', va='bottom')
        
#         # 4. Message Timeline
#         ax4 = plt.subplot(2, 2, 4)
#         timestamps = [s['timestamp'] for s in self.sessions]
#         sentiments = [s['sentiment'] for s in self.sessions]
        
#         scatter = ax4.scatter(range(len(timestamps)), sentiments,
#                             c=sentiments, cmap='RdYlGn', s=100, 
#                             alpha=0.6, edgecolors='black')
#         ax4.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
#         ax4.set_title('Message Sentiment Timeline', fontweight='bold')
#         ax4.set_xlabel('Message Number')
#         ax4.set_ylabel('Sentiment')
#         plt.colorbar(scatter, ax=ax4, label='Sentiment')
        
#         plt.suptitle('Mental Health Conversation Analytics Dashboard', 
#                     fontsize=16, fontweight='bold', y=0.995)
#         plt.tight_layout()
        
#         filename = f'session_summary_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
#         plt.savefig(filename, dpi=300, bbox_inches='tight')
#         print(f"\n✅ Session summary dashboard saved as: {filename}")
#         plt.show()
    
#     def get_text_summary(self):
#         """Get text-based summary of analytics"""
#         if not self.sessions:
#             return "No data available yet."
        
#         avg_sentiment = np.mean(self.sentiment_history)
        
#         # Emotion counts
#         all_emotions = {}
#         for session in self.sessions:
#             for emotion, count in session['emotions'].items():
#                 all_emotions[emotion] = all_emotions.get(emotion, 0) + count
        
#         # Sentiment interpretation
#         if avg_sentiment > 0.3:
#             mood = "generally positive 😊"
#         elif avg_sentiment < -0.3:
#             mood = "challenging 💙"
#         else:
#             mood = "neutral 😌"
        
#         summary = f"""
# ╔══════════════════════════════════════════════════════════╗
# ║          CONVERSATION ANALYTICS SUMMARY                  ║
# ╚══════════════════════════════════════════════════════════╝

# 📊 Overall Statistics:
#    • Total Messages: {len(self.sessions)}
#    • Average Sentiment: {avg_sentiment:.2f} ({mood})
#    • Sentiment Range: {min(self.sentiment_history):.2f} to {max(self.sentiment_history):.2f}

# 😊 Emotional Patterns Detected:
# """
#         if all_emotions:
#             for emotion, count in sorted(all_emotions.items(), 
#                                         key=lambda x: x[1], reverse=True):
#                 summary += f"   • {emotion.capitalize()}: {count} mentions\n"
#         else:
#             summary += "   • No specific emotion keywords detected\n"
        
#         summary += f"""
# 📈 Trend Analysis:
#    • Starting sentiment: {self.sentiment_history[0]:.2f}
#    • Current sentiment: {self.sentiment_history[-1]:.2f}
#    • Change: {self.sentiment_history[-1] - self.sentiment_history[0]:+.2f}

# 💡 Insight: """
        
#         if self.sentiment_history[-1] > self.sentiment_history[0]:
#             summary += "Your mood has improved during our conversation! 🌟"
#         elif self.sentiment_history[-1] < self.sentiment_history[0]:
#             summary += "It seems things feel heavier now. I'm here for you. 💙"
#         else:
#             summary += "Your emotional state has remained stable. 😌"
        
#         return summary


# class MentalHealthChatbot:
#     def __init__(self):
#         self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
#         self.conversation_history = []
#         # self.model = "llama-3.1-70b-versatile"

#         self.model = "llama-3.3-70b-versatile"

#         self.analytics = MentalHealthAnalytics()
        
#         self.system_prompt = """You are a compassionate and empathetic mental health support chatbot. Your role is to:

# 1. Listen actively and validate the user's feelings
# 2. Provide emotional support and encouragement
# 3. Suggest healthy coping strategies and self-care techniques
# 4. Ask thoughtful questions to understand their situation better
# 5. Never diagnose mental health conditions
# 6. Encourage professional help when needed
# 7. Be warm, non-judgmental, and supportive

# IMPORTANT DISCLAIMERS:
# - You are NOT a replacement for professional mental health care
# - In case of emergency or suicidal thoughts, always urge them to contact emergency services (988 in US, local crisis hotline)
# - Maintain confidentiality and create a safe space

# Always respond with empathy, understanding, and hope."""

#     def add_message(self, role, content):
#         self.conversation_history.append({"role": role, "content": content})

#     def detect_crisis(self, message):
#         crisis_keywords = [
#             "suicide", "kill myself", "end my life", "want to die", 
#             "no reason to live", "better off dead", "self harm"
#         ]
#         return any(keyword in message.lower() for keyword in crisis_keywords)

#     def get_crisis_response(self):
#         return """I'm really concerned about what you're sharing. Your life matters, and there are people who want to help you right now.

# **IMMEDIATE CRISIS RESOURCES:**
# 🆘 National Suicide Prevention Lifeline: 988 (US)
# 🆘 Crisis Text Line: Text HOME to 741741
# 🆘 International: findahelpline.com

# Please reach out to one of these services immediately. They have trained counselors available 24/7 who can provide the support you need right now.

# Would you like to talk about what's making you feel this way, or would you prefer help finding local resources?"""

#     def chat(self, user_message):
#         # Analyze sentiment
#         sentiment, subjectivity = self.analytics.analyze_sentiment(user_message)
#         self.analytics.add_session_data(user_message, sentiment)
        
#         if self.detect_crisis(user_message):
#             crisis_response = self.get_crisis_response()
#             self.add_message("user", user_message)
#             self.add_message("assistant", crisis_response)
#             return crisis_response

#         self.add_message("user", user_message)
#         messages = [{"role": "system", "content": self.system_prompt}]
#         messages.extend(self.conversation_history)

#         try:
#             response = self.client.chat.completions.create(
#                 model=self.model,
#                 messages=messages,
#                 temperature=0.7,
#                 max_tokens=1024,
#                 top_p=0.9
#             )

#             assistant_message = response.choices[0].message.content
#             self.add_message("assistant", assistant_message)
#             return assistant_message

#         except Exception as e:
#             return f"I apologize, but I encountered an error: {str(e)}"


# def main():
#     print("=" * 70)
#     print("Mental Health Support Chatbot with Analytics".center(70))
#     print("=" * 70)
#     print("\nWelcome! I'm here to listen and support you.")
#     print("\nCommands:")
#     print("  'quit'     - Exit the chatbot")
#     print("  'graph'    - Show sentiment trend graph")
#     print("  'emotions' - Show emotion distribution")
#     print("  'summary'  - Show text analytics summary")
#     print("  'dashboard'- Show complete analytics dashboard")
#     print("  'clear'    - Start a new conversation\n")
#     print("-" * 70)

#     if not os.environ.get("GROQ_API_KEY"):
#         print("\n⚠️  ERROR: GROQ_API_KEY not found in environment variables")
#         print("Please set your API key: export GROQ_API_KEY='your-api-key'")
#         return

#     chatbot = MentalHealthChatbot()

#     greeting = """Hello! I'm here to provide a listening ear and emotional support. 

# How are you feeling today? Feel free to share what's on your mind."""
    
#     print(f"\n🤖 Chatbot: {greeting}\n")

#     while True:
#         try:
#             user_input = input("You: ").strip()

#             if not user_input:
#                 continue

#             if user_input.lower() == 'quit':
#                 print("\n" + chatbot.analytics.get_text_summary())
#                 print("\n💙 Take care of yourself. Remember, you're not alone.")
#                 break

#             if user_input.lower() == 'graph':
#                 chatbot.analytics.plot_sentiment_trend()
#                 continue

#             if user_input.lower() == 'emotions':
#                 chatbot.analytics.plot_emotion_distribution()
#                 continue

#             if user_input.lower() == 'summary':
#                 print(chatbot.analytics.get_text_summary())
#                 continue
            
#             if user_input.lower() == 'dashboard':
#                 chatbot.analytics.plot_session_summary()
#                 continue

#             if user_input.lower() == 'clear':
#                 chatbot.conversation_history = []
#                 chatbot.analytics = MentalHealthAnalytics()
#                 print("\n✓ Conversation cleared. Starting fresh!\n")
#                 continue

#             response = chatbot.chat(user_input)
#             print(f"\n🤖 Chatbot: {response}\n")

#         except KeyboardInterrupt:
#             print("\n\n" + chatbot.analytics.get_text_summary())
#             print("\n💙 Take care! Goodbye.")
#             break
#         except Exception as e:
#             print(f"\n❌ Error: {str(e)}\n")


# if __name__ == "__main__":
#     main()











# ---------------------code that predict diseases based on keyword




# import os
# from datetime import datetime
# import json
# import numpy as np
# import matplotlib.pyplot as plt
# from textblob import TextBlob

# class MentalHealthAnalytics:
#     def __init__(self):
#         self.session_data = []
#         self.emotion_counts = {}

#     def analyze_sentiment(self, text):
#         blob = TextBlob(text)
#         polarity = blob.sentiment.polarity

#         # Boost extreme negative detection for critical phrases
#         critical_words = ["suicide", "kill myself", "die", "end my life", "worthless", "hopeless"]
#         if any(word in text.lower() for word in critical_words):
#             polarity = -1.0

#         if polarity > 0.2:
#             sentiment = "positive"
#         elif polarity < -0.2:
#             sentiment = "negative"
#         else:
#             sentiment = "neutral"

#         return sentiment, polarity

#     def detect_emotion(self, text):
#         emotion_keywords = {
#             # sadness
#             "sad": "sadness", "depressed": "sadness", "cry": "sadness", "hopeless": "sadness",
#             "tear": "sadness", "worthless": "sadness", "empty": "sadness",
#             # anger
#             "angry": "anger", "mad": "anger", "furious": "anger", "irritated": "anger", "rage": "anger",
#             # fear
#             "nervous": "fear", "scared": "fear", "afraid": "fear", "anxious": "fear", "terrified": "fear",
#             "panic": "fear", "worried": "fear",
#             # joy
#             "happy": "joy", "glad": "joy", "excited": "joy", "smile": "joy", "grateful": "joy",
#             # loneliness
#             "lonely": "loneliness", "isolated": "loneliness", "ignored": "loneliness", "abandoned": "loneliness",
#             # despair / extreme distress
#             "suicide": "despair", "kill myself": "despair", "die": "despair",
#             "end my life": "despair", "helpless": "despair", "hopeless": "despair",
#             "worthless": "despair", "give up": "despair", "tired of life": "despair",


#             "happiness": ["happy", "joy", "glad", "smile", "excited", "grateful", "relieved", "delight", "cheerful"],
#             "sadness": ["sad", "unhappy", "down", "cry", "hopeless", "depressed", "tearful", "lonely", "miserable"],
#             "anger": ["angry", "mad", "furious", "rage", "irritated", "annoyed", "hate", "frustrated", "resentful"],
#             "fear": ["afraid", "scared", "fear", "terrified", "nervous", "anxious", "worried", "panic", "dread"],
#             "disgust": ["disgusted", "gross", "nauseated", "revolted", "sick of it", "hate it"],
#             "surprise": ["shocked", "surprised", "astonished", "wow", "unexpected", "can't believe"],
#             "guilt": ["guilty", "regret", "ashamed", "sorry", "blame myself", "remorse"],
#             "shame": ["embarrassed", "humiliated", "ashamed", "worthless", "inferior"],
#             "loneliness": ["lonely", "alone", "no one", "isolated", "abandoned"],
#             "confusion": ["confused", "don't know", "mixed up", "lost", "uncertain"],
#             "despair": ["hopeless", "can't go on", "want to die", "empty", "meaningless"],
#             "hope": ["hope", "optimistic", "faith", "believe", "looking forward"],
#             "love": ["love", "care", "affection", "attached", "fond", "miss you"],
#             "calm": ["peaceful", "calm", "relaxed", "content", "serene"],
#             "frustration": ["fed up", "tired of", "frustrated", "can't stand", "annoyed"],
#             "jealousy": ["jealous", "envious", "want what they have"],
#             "relief": ["relieved", "finally", "thank god", "over", "phew"],
#             "boredom": ["bored", "nothing to do", "tired of this", "monotonous"],
#             "pride": ["proud", "accomplished", "achieved", "confident", "good about myself"],
#             "gratitude": ["thankful", "grateful", "appreciate", "blessed"]
#         }

#         detected = []
#         text_lower = text.lower()
#         for word, emotion in emotion_keywords.items():
#             if word in text_lower:
#                 detected.append(emotion)
#                 self.emotion_counts[emotion] = self.emotion_counts.get(emotion, 0) + 1

#         # Default neutral if none matched
#         if not detected:
#             self.emotion_counts["neutral"] = self.emotion_counts.get("neutral", 0) + 1

#         return detected

#     def add_session_data(self, user_message, sentiment):
#         self.session_data.append((user_message, sentiment))

#     def plot_sentiment_trend(self):
#         if not self.session_data:
#             print("⚠️ No sentiment data available.")
#             return
#         x = list(range(len(self.session_data)))
#         y = []
#         for msg, _ in self.session_data:
#             s = TextBlob(msg).sentiment.polarity
#             # boost for suicidal/self-harm language
#             if any(w in msg.lower() for w in ["suicide", "kill myself", "die", "end my life"]):
#                 s = -1.0
#             y.append(s)
#         plt.figure(figsize=(8, 4))
#         plt.plot(x, y, marker='o', linestyle='-', color='blue')
#         plt.title("Sentiment Trend Over Time")
#         plt.xlabel("Message Index")
#         plt.ylabel("Sentiment Polarity")
#         plt.grid(True, alpha=0.3)
#         plt.show()

#     def plot_emotion_distribution(self):
#         if not self.emotion_counts:
#             print("⚠️ No emotions detected yet")
#             return
#         plt.figure(figsize=(6, 4))
#         plt.bar(self.emotion_counts.keys(), self.emotion_counts.values(), color='purple', alpha=0.7)
#         plt.title("Emotion Distribution")
#         plt.xlabel("Emotion")
#         plt.ylabel("Count")
#         plt.show()

#     # def plot_session_summary(self):
#     #     if not self.session_data:
#     #         print("⚠️ No session data yet")
#     #         return
#     #     sentiments = [s for _, s in self.session_data]
#     #     plt.figure(figsize=(6, 3))
#     #     plt.hist(sentiments, bins=5, color='skyblue', edgecolor='black')
#     #     plt.title("Session Sentiment Summary")
#     #     plt.xlabel("Sentiment Type")
#     #     plt.ylabel("Frequency")
#     #     plt.show()


#     def plot_session_summary(self):
#         if not self.session_data:
#             print("⚠️ No session data yet")
#             return

#         # Collect data
#         sentiments = [TextBlob(msg).sentiment.polarity for msg, _ in self.session_data]
#         # Boost negative polarity for suicidal/self-harm messages
#         for i, (msg, _) in enumerate(self.session_data):
#             if any(w in msg.lower() for w in ["suicide", "kill myself", "die", "end my life", "worthless", "hopeless"]):
#                 sentiments[i] = -1.0

#         emotions = self.emotion_counts if self.emotion_counts else {"neutral": 1}

#         # Create dashboard layout
#         fig, axs = plt.subplots(2, 2, figsize=(14, 8))
#         fig.suptitle("Mental Health Conversation Analytics Dashboard", fontsize=14, fontweight='bold')

#         # 1️⃣ Sentiment Trend (top-left)
#         axs[0, 0].plot(range(1, len(sentiments) + 1), sentiments, marker='o', color='cornflowerblue', linewidth=2)
#         axs[0, 0].axhline(0, color='gray', linestyle='--', alpha=0.5)
#         axs[0, 0].set_title("Sentiment Trend", fontsize=11, fontweight='bold')
#         axs[0, 0].set_xlabel("Message Number")
#         axs[0, 0].set_ylabel("Sentiment Score")
#         axs[0, 0].grid(alpha=0.3)

#         # 2️⃣ Emotion Distribution (top-right)
#         labels, values = zip(*emotions.items())
#         axs[0, 1].pie(values, labels=labels, autopct='%1.1f%%', startangle=90,
#                       colors=plt.cm.RdPu(np.linspace(0.4, 1, len(values))))
#         axs[0, 1].set_title("Emotion Distribution", fontsize=11, fontweight='bold')

#         # 3️⃣ Sentiment Statistics (bottom-left)
#         avg_sent = np.mean(sentiments)
#         max_sent = np.max(sentiments)
#         min_sent = np.min(sentiments)
#         latest_sent = sentiments[-1]
#         bars = axs[1, 0].bar(
#             ["Average", "Max", "Min", "Latest"],
#             [avg_sent, max_sent, min_sent, latest_sent],
#             color=["royalblue", "turquoise", "salmon", "mediumseagreen"]
#         )
#         for bar, val in zip(bars, [avg_sent, max_sent, min_sent, latest_sent]):
#             axs[1, 0].text(bar.get_x() + bar.get_width()/2, val + 0.02, f"{val:.2f}", ha='center')
#         axs[1, 0].set_ylim(-1, 1)
#         axs[1, 0].axhline(0, color='gray', linestyle='--', alpha=0.5)
#         axs[1, 0].set_title("Sentiment Statistics", fontsize=11, fontweight='bold')

#         # 4️⃣ Message Sentiment Timeline (bottom-right)
#         scatter = axs[1, 1].scatter(
#             range(len(sentiments)), sentiments, c=sentiments,
#             cmap='RdYlGn', s=100, alpha=0.8, edgecolors='k'
#         )
#         axs[1, 1].set_title("Message Sentiment Timeline", fontsize=11, fontweight='bold')
#         axs[1, 1].set_xlabel("Message Number")
#         axs[1, 1].set_ylabel("Sentiment")
#         axs[1, 1].axhline(0, color='gray', linestyle='--', alpha=0.5)
#         fig.colorbar(scatter, ax=axs[1, 1], label="Sentiment")

#         plt.tight_layout(rect=[0, 0, 1, 0.95])
#         plt.show()


#     def get_text_summary(self):
#         total = len(self.session_data)
#         avg_sent = round(sum(TextBlob(msg).sentiment.polarity for msg, _ in self.session_data) / total, 2) if total else 0
#         summary = "\n╔════════════════════════════════════════╗\n"
#         summary += "║      Conversation Analytics Summary    ║\n"
#         summary += "╚════════════════════════════════════════╝\n\n"
#         summary += f"Total Messages: {total}\n"
#         summary += f"Average Sentiment: {avg_sent} ({'positive 😄' if avg_sent>0.2 else 'negative 😞' if avg_sent<-0.2 else 'neutral 😌'})\n"

#         if self.emotion_counts:
#             summary += "\nEmotions Detected:\n"
#             for e, c in self.emotion_counts.items():
#                 summary += f"  • {e} ({c})\n"
#         else:
#             summary += "\nEmotions Detected:\n  • None\n"

#         return summary


# class MentalHealthChatbot:
#     def __init__(self):
#         self.conversation_history = []
#         self.analytics = MentalHealthAnalytics()
#         self.disease_keywords = {
#             "Anxiety": ["anxious", "nervous", "worried", "panic"],
#             "Social Anxiety": ["crowd", "eye contact", "public speaking"],
#             "Depression": ["sad", "hopeless", "worthless", "empty"],
#             "Insomnia": ["can't sleep", "awake", "sleep problem", "mid night"],
#             "Sleep Disorder": ["nightmares", "sleep paralysis"],
#             "Substance Abuse": ["alcohol", "drink", "drugs", "smoke"],
#             "Addiction": ["addicted", "craving", "dependence"],
#             "Suicidal Thoughts": ["suicide", "kill myself", "want to die"],
#             "OCD": ["compulsive", "ritual", "check again", "cleaning"],
#             "PTSD": ["trauma", "flashback", "nightmare", "abuse"],
#             "Bipolar Disorder": ["mood swing", "high energy", "depressed"],
#             "Phobia": ["fear", "terrified", "phobia", "panic"],
#             "Stress Disorder": ["stress", "burnout", "pressure"],
#             "Panic Disorder": ["panic attack", "heart racing", "breathless"],
#             "Eating Disorder": ["binge", "purge", "diet", "weight"],
#             "Body Dysmorphia": ["ugly", "appearance", "mirror"],
#             "Schizophrenia": ["hallucination", "voices", "paranoid"],
#             "ADHD": ["focus", "attention", "hyper"],
#             "Autism": ["social cue", "routine", "sensory"],
#             "GAD": ["constant worry", "uneasy", "tension"],
#             "Borderline Personality Disorder": ["unstable", "fear of abandonment"],
#             "Dementia": ["forget", "memory loss"],
#             "Alzheimer’s": ["confused", "forgetful"],
#             "Paranoia": ["they're watching", "trust issue"],
#             "Mania": ["hyperactive", "talkative"],
#             "Mood Disorder": ["sad", "angry", "irritable"],
#             "Self-harm": ["cut", "hurt myself"],
#             "Cognitive Disorder": ["confusion", "disoriented"],
#             "Delusional Disorder": ["believe", "not real", "imaginary"],
#             "Adjustment Disorder": ["difficult to cope", "stressful change"],

#              "Adjustment Disorder": ["stress", "can't cope", "overwhelmed", "major change", "breakup", "moved", "transition"],
#             "Body Dysmorphic Disorder": ["hate my body", "ugly", "disgusted with looks", "mirror", "body image"],
#             "Dissociative Identity Disorder": ["multiple personalities", "blackout", "lost time", "not myself", "different person"],
#             "Depersonalization/Derealization Disorder": ["feel unreal", "detached from body", "dreamlike", "floating away", "numb"],
#             "Histrionic Personality Disorder": ["need attention", "dramatic", "approval", "center of attention", "overreact"],
#             "Obsessive–Compulsive Personality Disorder": ["perfectionist", "control everything", "rigid", "rules", "must be perfect"],
#             "Avoidant Personality Disorder": ["avoid people", "afraid of rejection", "feel inadequate", "social anxiety"],
#             "Schizotypal Personality Disorder": ["odd beliefs", "magical thinking", "paranoia", "talk to self", "strange behavior"],
#             "Cyclothymic Disorder": ["mood swings", "emotional ups and downs", "unstable mood"],
#             "Persistent Depressive Disorder (Dysthymia)": ["chronic sadness", "no energy for years", "low mood", "hopeless"],
#             "Somatic Symptom Disorder": ["unexplained pain", "medical worry", "physical symptoms", "health anxiety"],
#             "Illness Anxiety Disorder": ["think I'm sick", "disease fear", "hypochondria", "check symptoms", "Google symptoms"],
#             "Nightmare Disorder": ["recurring nightmares", "terrifying dreams", "wake up scared", "bad dreams"],
#             "Sleep Paralysis": ["can't move while waking", "see shadow", "sleep terror", "paralyzed during sleep"],
#             "Substance-Induced Mood Disorder": ["feel down after drinking", "drug withdrawal", "mood after drugs", "hangover sadness"],
#             "Gambling Addiction": ["betting", "casino", "can't stop gambling", "losing money", "slot machine"],
#             "Internet/Gaming Addiction": ["can't stop gaming", "online all night", "internet addiction", "screen time", "feel empty offline"],
#             "ARFID (Avoidant Restrictive Food Intake Disorder)": ["avoid food", "fear choking", "restricted eating", "not body image"],
#             "Delusional Disorder": ["believe watched", "special powers", "conspiracy", "implanted chip", "being followed"],
#             "Factitious Disorder (Munchausen Syndrome)": ["fake illness", "attention seeking", "pretend sick", "lie about symptoms"],


#             "Acute Stress Reaction": ["shock", "trauma", "sudden stress", "after accident", "panic reaction"],
#             "Bipolar I Disorder": ["manic episode", "can't sleep for days", "too much energy", "grand ideas", "spending spree"],
#             "Bipolar II Disorder": ["hypomania", "mild mania", "depressive episodes", "mood swings"],
#             "Borderline Personality Disorder": ["unstable emotions", "fear of abandonment", "self harm", "empty inside", "relationship issues"],
#             "Paranoid Personality Disorder": ["distrust", "people against me", "suspicious", "doubt everyone"],
#             "Postpartum Depression": ["after childbirth", "new baby sadness", "mother guilt", "can't bond with baby"],
#             "Seasonal Affective Disorder": ["winter depression", "no sunlight", "sad every winter", "dark mood"],
#             "Social Phobia (Social Anxiety Disorder)": ["public speaking fear", "shy", "avoid people", "nervous in crowd"],
#             "Specific Phobia": ["fear of heights", "spider phobia", "claustrophobic", "fear flying"],
#             "Anorexia Nervosa": ["don’t eat", "lose weight", "fear gaining weight", "too fat", "skip meals"],
#             "Bulimia Nervosa": ["vomit after eating", "binge", "purge", "overeat then guilty"],
#             "Binge Eating Disorder": ["can't stop eating", "overeating", "comfort food", "eat too much"],
#             "Hoarding Disorder": ["keep everything", "can't throw away", "messy room", "collect things"],
#             "Intermittent Explosive Disorder": ["anger bursts", "rage", "throw things", "hit someone", "scream uncontrollably"],
#             "Trichotillomania (Hair Pulling Disorder)": ["pull hair", "bald patches", "can't stop pulling", "hair loss"],
#             "Excoriation Disorder (Skin Picking)": ["pick skin", "scabs", "wounds", "can't stop picking"],
#             "Pica": ["eat nonfood", "eat chalk", "eat paper", "eat dirt"],
#             "Rumination Disorder": ["regurgitate food", "chew again", "digestive issue"],
#             "Conduct Disorder": ["steal", "lie", "skip school", "bully", "aggressive behavior"],
#             "Oppositional Defiant Disorder": ["argue", "defy rules", "talk back", "angry child", "refuse authority"]
#         }

#     def add_message(self, role, content):
#         self.conversation_history.append({"role": role, "content": content})

#     def predict_diseases(self, text):
#         detected = []
#         text_lower = text.lower()
#         for disease, keywords in self.disease_keywords.items():
#             if any(k.lower() in text_lower for k in keywords):
#                 detected.append(disease)
#         return detected

#     def chat(self, user_message):
#         sentiment, polarity = self.analytics.analyze_sentiment(user_message)
#         emotions = self.analytics.detect_emotion(user_message)
#         self.analytics.add_session_data(user_message, sentiment)
#         self.add_message("user", user_message)

#         response = "It can be challenging to feel this way. I'm here to listen and support you."
#         if emotions and emotions != ["neutral"]:
#             response += f" I sense feelings of {', '.join(set(emotions))}."
#         detected_diseases = self.predict_diseases(user_message)
#         if detected_diseases:
#             response += "\nBased on what you shared, possible conditions may include: " + ", ".join(detected_diseases)
#             response += "\nRemember, this is NOT a diagnosis. Please consult a professional if needed."
#         self.add_message("assistant", response)
#         return response


# def main():
#     print("="*70)
#     print("Mental Health Chatbot with 30-Disease Prediction".center(70))
#     print("="*70)
#     print("Commands inside chatbot: graph, emotions, summary, dashboard, diseases, clear, quit\n")
#     bot = MentalHealthChatbot()

#     while True:
#         user_input = input("You: ").strip()
#         if not user_input:
#             continue
#         if user_input.lower() == "quit":
#             print(bot.analytics.get_text_summary())
#             print("\n💙 Take care! Goodbye.")
#             break
#         elif user_input.lower() == "clear":
#             bot.conversation_history = []
#             bot.analytics = MentalHealthAnalytics()
#             print("\n✓ Conversation cleared.\n")
#             continue
#         elif user_input.lower() == "graph":
#             bot.analytics.plot_sentiment_trend()
#             continue
#         elif user_input.lower() == "emotions":
#             bot.analytics.plot_emotion_distribution()
#             continue
#         elif user_input.lower() == "summary":
#             print(bot.analytics.get_text_summary())
#             continue
#         elif user_input.lower() == "dashboard":
#             bot.analytics.plot_session_summary()
#             continue
#         elif user_input.lower() == "diseases":
#             all_user_messages = [msg["content"] for msg in bot.conversation_history if msg["role"] == "user"]
#             detected_set = set()
#             for msg in all_user_messages:
#                 detected_set.update(bot.predict_diseases(msg))
#             print("⚠️ Possible Psychological Conditions Detected:")
#             if detected_set:
#                 for d in detected_set:
#                     print(f"  • {d}")
#             else:
#                 print("  • None")
#             print("💡 Note: Not a diagnosis. Consult a professional.\n")
#             continue

#         response = bot.chat(user_input)
#         print(f"\n🤖 Chatbot: {response}\n")


# if __name__ == "__main__":
#     main()






# ----------------------   code that predict the disease and severiety

# import os
# from groq import Groq
# from datetime import datetime
# import json
# from dotenv import load_dotenv
# from textblob import TextBlob
# import numpy as np
# import matplotlib.pyplot as plt
# import matplotlib.patches as mpatches

# load_dotenv()

# class MentalHealthAnalytics:
#     """Advanced analytics with disease prediction and severity assessment"""
    
#     def __init__(self):
#         self.sessions = []
#         self.sentiment_history = []
#         self.disease_scores = {}
#         self.severity_history = []
        
#         # Comprehensive disease keywords
#         self.disease_keywords = {
#             "Depression": {
#                 "keywords": ["sad", "hopeless", "worthless", "empty", "depressed", "no energy", 
#                            "tired", "exhausted", "meaningless", "can't enjoy", "numb"],
#                 "severity_weight": 0.8
#             },
#             "Anxiety": {
#                 "keywords": ["anxious", "nervous", "worried", "panic", "tense", "restless",
#                            "overwhelmed", "racing thoughts", "can't relax", "on edge"],
#                 "severity_weight": 0.7
#             },
#             "PTSD": {
#                 "keywords": ["trauma", "flashback", "nightmare", "abuse", "triggered",
#                            "reliving", "avoid", "numb", "hypervigilant"],
#                 "severity_weight": 0.9
#             },
#             "Bipolar Disorder": {
#                 "keywords": ["mood swing", "high energy", "can't sleep", "manic", "depressed",
#                            "racing thoughts", "impulsive", "grandiose"],
#                 "severity_weight": 0.85
#             },
#             "OCD": {
#                 "keywords": ["compulsive", "ritual", "check again", "cleaning", "obsessive",
#                            "intrusive thoughts", "contamination", "repeat"],
#                 "severity_weight": 0.75
#             },
#             "Social Anxiety": {
#                 "keywords": ["crowd", "eye contact", "public speaking", "judged", "embarrassed",
#                            "shy", "avoid people", "nervous around others"],
#                 "severity_weight": 0.6
#             },
#             "Panic Disorder": {
#                 "keywords": ["panic attack", "heart racing", "breathless", "dizzy", "chest pain",
#                            "fear dying", "losing control", "sudden fear"],
#                 "severity_weight": 0.8
#             },
#             "Insomnia": {
#                 "keywords": ["can't sleep", "awake", "sleep problem", "midnight", "toss and turn",
#                            "tired but can't sleep", "insomnia"],
#                 "severity_weight": 0.5
#             },
#             "Eating Disorder": {
#                 "keywords": ["binge", "purge", "diet", "weight", "fat", "thin", "food guilt",
#                            "body image", "skip meals", "overeat"],
#                 "severity_weight": 0.85
#             },
#             "Substance Abuse": {
#                 "keywords": ["alcohol", "drink", "drugs", "smoke", "addicted", "craving",
#                            "withdrawal", "high", "drunk", "substance"],
#                 "severity_weight": 0.9
#             },
#             "Self-harm": {
#                 "keywords": ["cut", "hurt myself", "self-harm", "harm", "injure", "pain",
#                            "deserve pain", "cutting"],
#                 "severity_weight": 1.0
#             },
#             "Suicidal Ideation": {
#                 "keywords": ["suicide", "kill myself", "want to die", "end my life", 
#                            "better off dead", "no reason to live", "worthless"],
#                 "severity_weight": 1.0
#             },
#             "ADHD": {
#                 "keywords": ["focus", "attention", "hyper", "distracted", "procrastinate",
#                            "can't concentrate", "fidget", "impulsive"],
#                 "severity_weight": 0.5
#             },
#             "Borderline Personality": {
#                 "keywords": ["unstable", "fear of abandonment", "empty inside", "mood swings",
#                            "relationship issues", "impulsive", "identity crisis"],
#                 "severity_weight": 0.8
#             },
#             "Stress": {
#                 "keywords": ["stress", "burnout", "pressure", "overwhelmed", "too much",
#                            "can't cope", "stretched thin"],
#                 "severity_weight": 0.4
#             }
#         }
        
#         self.emotion_keywords = {
#             'sadness': ['sad', 'depressed', 'hopeless', 'empty', 'worthless', 'lonely', 'down'],
#             'anxiety': ['anxious', 'worried', 'nervous', 'panic', 'stress', 'overwhelmed', 'tense'],
#             'anger': ['angry', 'furious', 'frustrated', 'annoyed', 'irritated', 'mad'],
#             'fear': ['scared', 'afraid', 'terrified', 'frightened', 'fearful'],
#             'despair': ['hopeless', 'helpless', 'giving up', 'pointless', 'meaningless']
#         }
    
#     def analyze_sentiment(self, text):
#         """Analyze sentiment using TextBlob"""
#         blob = TextBlob(text)
#         polarity = blob.sentiment.polarity
        
#         # Boost extreme negative for critical phrases
#         critical_words = ["suicide", "kill myself", "die", "end my life", "worthless", "hopeless"]
#         if any(word in text.lower() for word in critical_words):
#             polarity = min(polarity, -0.9)
        
#         return polarity, blob.sentiment.subjectivity
    
#     def detect_diseases(self, text):
#         """Detect mental health conditions from text"""
#         text_lower = text.lower()
#         detected_diseases = {}
        
#         for disease, data in self.disease_keywords.items():
#             matches = sum(1 for keyword in data["keywords"] if keyword in text_lower)
#             if matches > 0:
#                 # Calculate confidence score (0-100)
#                 confidence = min(100, (matches / len(data["keywords"])) * 100 * 2)
#                 detected_diseases[disease] = {
#                     'matches': matches,
#                     'confidence': round(confidence, 1),
#                     'severity_weight': data["severity_weight"]
#                 }
        
#         return detected_diseases
    
#     def calculate_severity(self, diseases, sentiment):
#         """Calculate overall severity: Normal, Moderate, Serious"""
#         if not diseases:
#             return "Normal", 0
        
#         # Weight by severity and confidence
#         total_score = 0
#         for disease, data in diseases.items():
#             weight = data['severity_weight']
#             confidence = data['confidence'] / 100
#             total_score += weight * confidence
        
#         # Adjust by sentiment
#         if sentiment < -0.5:
#             total_score *= 1.3
#         elif sentiment < -0.2:
#             total_score *= 1.1
        
#         # Normalize to 0-100 scale
#         severity_score = min(100, total_score * 100)
        
#         # Classify
#         if severity_score < 30:
#             severity = "Normal"
#         elif severity_score < 60:
#             severity = "Moderate"
#         else:
#             severity = "Serious"
        
#         return severity, round(severity_score, 1)
    
#     def add_session_data(self, user_message, sentiment_score, diseases, severity, severity_score):
#         """Record session data"""
#         self.sessions.append({
#             'timestamp': datetime.now().isoformat(),
#             'message': user_message,
#             'sentiment': sentiment_score,
#             'diseases': diseases,
#             'severity': severity,
#             'severity_score': severity_score
#         })
#         self.sentiment_history.append(sentiment_score)
#         self.severity_history.append(severity_score)
        
#         # Accumulate disease scores
#         for disease in diseases:
#             if disease not in self.disease_scores:
#                 self.disease_scores[disease] = 0
#             self.disease_scores[disease] += 1
    
#     def plot_disease_distribution(self):
#         """Plot disease detection pie chart with severity"""
#         if not self.disease_scores:
#             print("\n⚠️  No diseases detected yet")
#             return
        
#         fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
#         # Left: Disease Distribution
#         diseases = list(self.disease_scores.keys())
#         counts = list(self.disease_scores.values())
#         colors = plt.cm.RdYlGn_r(np.linspace(0.3, 0.9, len(diseases)))
        
#         wedges, texts, autotexts = ax1.pie(counts, labels=diseases, autopct='%1.1f%%',
#                                            colors=colors, startangle=90)
#         ax1.set_title('Mental Health Conditions Detected', fontsize=14, fontweight='bold', pad=20)
        
#         # Make text readable
#         for text in texts:
#             text.set_fontsize(10)
#         for autotext in autotexts:
#             autotext.set_color('white')
#             autotext.set_fontsize(10)
#             autotext.set_fontweight('bold')
        
#         # Right: Severity Distribution
#         if self.severity_history:
#             severity_counts = {
#                 'Normal': sum(1 for s in self.severity_history if s < 30),
#                 'Moderate': sum(1 for s in self.severity_history if 30 <= s < 60),
#                 'Serious': sum(1 for s in self.severity_history if s >= 60)
#             }
            
#             labels = [k for k, v in severity_counts.items() if v > 0]
#             values = [v for v in severity_counts.values() if v > 0]
#             colors_sev = ['#66bb6a', '#ffd54f', '#ef5350'][:len(labels)]
            
#             ax2.pie(values, labels=labels, autopct='%1.1f%%', colors=colors_sev, startangle=90)
#             ax2.set_title('Severity Distribution', fontsize=14, fontweight='bold', pad=20)
        
#         plt.tight_layout()
#         filename = f'disease_distribution_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
#         plt.savefig(filename, dpi=300, bbox_inches='tight')
#         print(f"\n✅ Disease distribution saved as: {filename}")
#         plt.show()
    
#     def plot_severity_trend(self):
#         """Plot severity trend over time"""
#         if len(self.severity_history) < 2:
#             print("\n⚠️  Need at least 2 messages to show trend")
#             return
        
#         fig, ax = plt.subplots(figsize=(10, 6))
        
#         x = range(1, len(self.severity_history) + 1)
#         y = self.severity_history
        
#         # Plot line
#         ax.plot(x, y, marker='o', linewidth=3, markersize=10, color='#764ba2')
        
#         # Color zones
#         ax.axhspan(0, 30, alpha=0.2, color='green', label='Normal')
#         ax.axhspan(30, 60, alpha=0.2, color='yellow', label='Moderate')
#         ax.axhspan(60, 100, alpha=0.2, color='red', label='Serious')
        
#         # Reference lines
#         ax.axhline(y=30, color='orange', linestyle='--', alpha=0.7)
#         ax.axhline(y=60, color='red', linestyle='--', alpha=0.7)
        
#         ax.set_xlabel('Message Number', fontsize=12, fontweight='bold')
#         ax.set_ylabel('Severity Score', fontsize=12, fontweight='bold')
#         ax.set_title('Mental Health Severity Trend', fontsize=14, fontweight='bold', pad=20)
#         ax.set_ylim(0, 100)
#         ax.grid(True, alpha=0.3)
#         ax.legend(loc='upper right')
        
#         plt.tight_layout()
#         filename = f'severity_trend_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
#         plt.savefig(filename, dpi=300, bbox_inches='tight')
#         print(f"\n✅ Severity trend saved as: {filename}")
#         plt.show()
    
#     def plot_comprehensive_dashboard(self):
#         """4-panel comprehensive dashboard"""
#         if len(self.sessions) < 2:
#             print("\n⚠️  Need at least 2 messages for dashboard")
#             return
        
#         fig = plt.figure(figsize=(16, 10))
        
#         # 1. Sentiment Trend
#         ax1 = plt.subplot(2, 2, 1)
#         ax1.plot(range(1, len(self.sentiment_history) + 1), self.sentiment_history,
#                 marker='o', linewidth=2, color='#667eea')
#         ax1.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
#         ax1.set_title('Sentiment Trend', fontweight='bold', fontsize=12)
#         ax1.set_xlabel('Message Number')
#         ax1.set_ylabel('Sentiment Score')
#         ax1.grid(True, alpha=0.3)
#         ax1.set_ylim(-1, 1)
        
#         # 2. Disease Distribution
#         if self.disease_scores:
#             ax2 = plt.subplot(2, 2, 2)
#             diseases = list(self.disease_scores.keys())
#             counts = list(self.disease_scores.values())
#             colors = plt.cm.RdYlGn_r(np.linspace(0.3, 0.9, len(diseases)))
#             ax2.pie(counts, labels=diseases, autopct='%1.1f%%', colors=colors)
#             ax2.set_title('Detected Conditions', fontweight='bold', fontsize=12)
        
#         # 3. Severity Trend
#         ax3 = plt.subplot(2, 2, 3)
#         ax3.plot(range(1, len(self.severity_history) + 1), self.severity_history,
#                 marker='s', linewidth=2, color='#764ba2')
#         ax3.axhspan(0, 30, alpha=0.2, color='green')
#         ax3.axhspan(30, 60, alpha=0.2, color='yellow')
#         ax3.axhspan(60, 100, alpha=0.2, color='red')
#         ax3.axhline(y=30, color='orange', linestyle='--', alpha=0.5)
#         ax3.axhline(y=60, color='red', linestyle='--', alpha=0.5)
#         ax3.set_title('Severity Progression', fontweight='bold', fontsize=12)
#         ax3.set_xlabel('Message Number')
#         ax3.set_ylabel('Severity Score (0-100)')
#         ax3.set_ylim(0, 100)
#         ax3.grid(True, alpha=0.3)
        
#         # 4. Statistics Summary
#         ax4 = plt.subplot(2, 2, 4)
#         ax4.axis('off')
        
#         avg_sentiment = np.mean(self.sentiment_history)
#         avg_severity = np.mean(self.severity_history)
#         current_severity = self.severity_history[-1] if self.severity_history else 0
        
#         if current_severity < 30:
#             status_color = 'green'
#             status = 'NORMAL'
#         elif current_severity < 60:
#             status_color = 'orange'
#             status = 'MODERATE'
#         else:
#             status_color = 'red'
#             status = 'SERIOUS'
        
#         summary_text = f"""
#         MENTAL HEALTH ASSESSMENT SUMMARY
#         {'='*40}
        
#         Total Messages: {len(self.sessions)}
#         Average Sentiment: {avg_sentiment:.2f}
#         Average Severity: {avg_severity:.1f}/100
        
#         Current Status: {status}
#         Current Severity: {current_severity:.1f}/100
        
#         Top Concerns:
#         """
        
#         if self.disease_scores:
#             sorted_diseases = sorted(self.disease_scores.items(), 
#                                    key=lambda x: x[1], reverse=True)[:3]
#             for disease, count in sorted_diseases:
#                 summary_text += f"\n  • {disease} ({count} mentions)"
#         else:
#             summary_text += "\n  • None detected"
        
#         ax4.text(0.1, 0.9, summary_text, fontsize=11, verticalalignment='top',
#                 family='monospace', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
#         # Add status indicator
#         status_circle = mpatches.Circle((0.85, 0.85), 0.08, color=status_color, alpha=0.7)
#         ax4.add_patch(status_circle)
#         ax4.text(0.85, 0.85, status, ha='center', va='center', 
#                 fontsize=10, fontweight='bold', color='white')
        
#         plt.suptitle('Comprehensive Mental Health Analysis Dashboard', 
#                     fontsize=16, fontweight='bold', y=0.98)
#         plt.tight_layout()
        
#         filename = f'comprehensive_dashboard_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
#         plt.savefig(filename, dpi=300, bbox_inches='tight')
#         print(f"\n✅ Comprehensive dashboard saved as: {filename}")
#         plt.show()
    
#     def get_text_summary(self):
#         """Detailed text summary with recommendations"""
#         if not self.sessions:
#             return "No data available yet."
        
#         avg_sentiment = np.mean(self.sentiment_history)
#         avg_severity = np.mean(self.severity_history)
#         current_severity = self.severity_history[-1] if self.severity_history else 0
        
#         if current_severity < 30:
#             status = "Normal ✅"
#             recommendation_level = "self-care"
#         elif current_severity < 60:
#             status = "Moderate ⚠️"
#             recommendation_level = "professional"
#         else:
#             status = "Serious 🆘"
#             recommendation_level = "urgent"
        
#         summary = f"""
# ╔══════════════════════════════════════════════════════════════════╗
# ║          MENTAL HEALTH ANALYSIS REPORT                          ║
# ╚══════════════════════════════════════════════════════════════════╝

# 📊 OVERALL STATISTICS:
#    • Total Messages: {len(self.sessions)}
#    • Average Sentiment: {avg_sentiment:.2f}
#    • Average Severity Score: {avg_severity:.1f}/100
#    • Current Severity Score: {current_severity:.1f}/100
#    • Current Status: {status}

# 🏥 DETECTED CONDITIONS:
# """
        
#         if self.disease_scores:
#             sorted_diseases = sorted(self.disease_scores.items(), 
#                                    key=lambda x: x[1], reverse=True)
#             for disease, count in sorted_diseases:
#                 summary += f"   • {disease}: {count} mention(s)\n"
#         else:
#             summary += "   • No specific conditions detected\n"
        
#         summary += f"\n💡 RECOMMENDATIONS ({recommendation_level.upper()}):\n"
        
#         if recommendation_level == "self-care":
#             summary += """
#    ✓ Practice daily meditation (10-15 minutes)
#    ✓ Regular exercise (30 minutes, 3-4 times/week)
#    ✓ Maintain sleep hygiene (7-8 hours)
#    ✓ Journaling thoughts and feelings
#    ✓ Stay connected with friends/family
#    ✓ Limit caffeine and alcohol
#    ✓ Engage in hobbies you enjoy
#    ✓ Practice gratitude daily
# """
#         elif recommendation_level == "professional":
#             summary += """
#    ⚠️  Consider scheduling a consultation with a therapist
#    ⚠️  Continue self-care practices
#    ⚠️  Monitor your symptoms regularly
#    ⚠️  Consider therapy options: CBT, mindfulness-based therapy
#    ⚠️  Reach out to support groups
#    ⚠️  Discuss with your doctor about treatment options
# """
#         else:  # urgent
#             summary += """
#    🆘 IMMEDIATE ACTION REQUIRED:
#    • Contact a mental health professional IMMEDIATELY
#    • Call National Suicide Prevention Lifeline: 988
#    • Crisis Text Line: Text HOME to 741741
#    • Visit emergency room if in immediate danger
#    • Do NOT remain alone - reach out to trusted person
#    • Your life matters - professional help is available 24/7
# """
        
#         summary += "\n" + "="*70
#         return summary


# class MentalHealthChatbot:
#     def __init__(self):
#         self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
#         self.conversation_history = []
#         self.model = "llama-3.3-70b-versatile"
#         self.analytics = MentalHealthAnalytics()
        
#         self.system_prompt = """You are an advanced AI mental health support assistant with disease prediction capabilities. Your role:

# 1. Listen empathetically and validate feelings
# 2. Identify potential mental health conditions based on symptoms described
# 3. Assess severity level (Normal/Moderate/Serious)
# 4. Provide appropriate recommendations based on severity:
#    - Normal: Self-care strategies (meditation, exercise, journaling)
#    - Moderate: Suggest professional consultation + self-care
#    - Serious: Urgently recommend immediate professional help

# 5. NEVER diagnose definitively - use phrases like "symptoms suggest", "may indicate", "consistent with"
# 6. Always encourage professional evaluation for proper diagnosis
# 7. In crisis situations, immediately provide emergency resources

# Be warm, supportive, and clinically informed. Provide actionable advice."""

#     def add_message(self, role, content):
#         self.conversation_history.append({"role": role, "content": content})

#     def detect_crisis(self, message):
#         crisis_keywords = [
#             "suicide", "kill myself", "end my life", "want to die", 
#             "no reason to live", "better off dead", "self harm", "hurt myself"
#         ]
#         return any(keyword in message.lower() for keyword in crisis_keywords)

#     def get_crisis_response(self):
#         return """🆘 I'm very concerned about what you're sharing. Your life has value and meaning.

# **IMMEDIATE CRISIS RESOURCES - PLEASE REACH OUT NOW:**
# 📞 National Suicide Prevention Lifeline: 988 (US)
# 💬 Crisis Text Line: Text HOME to 741741
# 🌐 International: findahelpline.com

# These services are FREE, CONFIDENTIAL, and available 24/7.

# You don't have to face this alone. Professional counselors are ready to help you right now. Please reach out."""

#     def chat(self, user_message):
#         # Analyze message
#         sentiment, subjectivity = self.analytics.analyze_sentiment(user_message)
#         diseases = self.analytics.detect_diseases(user_message)
#         severity, severity_score = self.analytics.calculate_severity(diseases, sentiment)
        
#         # Log data
#         self.analytics.add_session_data(user_message, sentiment, diseases, severity, severity_score)
        
#         # Check for crisis
#         if self.detect_crisis(user_message):
#             crisis_response = self.get_crisis_response()
#             self.add_message("user", user_message)
#             self.add_message("assistant", crisis_response)
#             return crisis_response, diseases, severity, severity_score

#         # Build context for LLM
#         context = f"\n[ANALYSIS: Sentiment={sentiment:.2f}, Severity={severity} ({severity_score}/100)"
#         if diseases:
#             context += f", Detected conditions: {', '.join(diseases.keys())}"
#         context += "]"
        
#         self.add_message("user", user_message + context)
        
#         messages = [{"role": "system", "content": self.system_prompt}]
#         messages.extend(self.conversation_history)

#         try:
#             response = self.client.chat.completions.create(
#                 model=self.model,
#                 messages=messages,
#                 temperature=0.7,
#                 max_tokens=1024,
#                 top_p=0.9
#             )

#             assistant_message = response.choices[0].message.content
            
#             # Remove context from display
#             self.conversation_history[-1]["content"] = user_message
#             self.add_message("assistant", assistant_message)
            
#             return assistant_message, diseases, severity, severity_score

#         except Exception as e:
#             return f"Error: {str(e)}", {}, "Normal", 0


# def main():
#     print("=" * 80)
#     print("AI Mental Health Assistant with Disease Prediction & Severity Analysis".center(80))
#     print("=" * 80)
#     print("\nWelcome! I'm an advanced AI trained to help assess mental health concerns.")
#     print("\n📋 Commands:")
#     print("  'quit'        - Exit and see full report")
#     print("  'diseases'    - Show detected conditions")
#     print("  'severity'    - Show severity trend graph")
#     print("  'dashboard'   - Show comprehensive analysis")
#     print("  'report'      - View detailed text report")
#     print("  'clear'       - Start new conversation\n")
#     print("-" * 80)

#     if not os.environ.get("GROQ_API_KEY"):
#         print("\n⚠️  ERROR: GROQ_API_KEY not found!")
#         return

#     chatbot = MentalHealthChatbot()

#     print("\n🤖 AI Assistant: Hello! I'm here to listen and help. How are you feeling today?")
#     print("                 Feel free to share what's on your mind.\n")

#     while True:
#         try:
#             user_input = input("You: ").strip()

#             if not user_input:
#                 continue

#             if user_input.lower() == 'quit':
#                 print("\n" + chatbot.analytics.get_text_summary())
#                 print("\n💙 Take care of yourself. Remember, seeking help is a sign of strength.")
#                 break

#             if user_input.lower() == 'diseases':
#                 chatbot.analytics.plot_disease_distribution()
#                 continue

#             if user_input.lower() == 'severity':
#                 chatbot.analytics.plot_severity_trend()
#                 continue

#             if user_input.lower() == 'dashboard':
#                 chatbot.analytics.plot_comprehensive_dashboard()
#                 continue

#             if user_input.lower() == 'report':
#                 print(chatbot.analytics.get_text_summary())
#                 continue

#             if user_input.lower() == 'clear':
#                 chatbot.conversation_history = []
#                 chatbot.analytics = MentalHealthAnalytics()
#                 print("\n✓ Conversation cleared. Starting fresh!\n")
#                 continue

#             # Get response
#             response, diseases, severity, severity_score = chatbot.chat(user_input)
            
#             # Display response
#             print(f"\n🤖 AI Assistant: {response}")
            
#             # Show detected conditions inline
#             if diseases:
#                 print(f"\n📋 Detected Indicators: {', '.join(diseases.keys())}")
#                 print(f"⚖️  Severity Assessment: {severity} ({severity_score}/100)")
            
#             print()

#         except KeyboardInterrupt:
#             print("\n\n" + chatbot.analytics.get_text_summary())
#             print("\n💙 Take care! Goodbye.")
#             break
#         except Exception as e:
#             print(f"\n❌ Error: {str(e)}\n")


# if __name__ == "__main__":
#     main()











# -------correct code that predicts the disease----


# import os
# from groq import Groq
# from datetime import datetime
# from dotenv import load_dotenv
# from textblob import TextBlob
# import numpy as np
# import matplotlib.pyplot as plt
# import matplotlib.patches as mpatches
# import json

# load_dotenv()

# class MentalHealthAnalytics:
#     """Analytics and severity tracking based purely on LLM feedback"""
    
#     def __init__(self):
#         self.sessions = []
#         self.sentiment_history = []
#         self.severity_history = []
#         self.disease_history = []
    
#     def add_session_data(self, user_message, llm_diseases, sentiment_score, severity, severity_score):
#         """Record session data from LLM"""
#         self.sessions.append({
#             'timestamp': datetime.now().isoformat(),
#             'message': user_message,
#             'sentiment': sentiment_score,
#             'diseases': llm_diseases,
#             'severity': severity,
#             'severity_score': severity_score
#         })
#         self.sentiment_history.append(sentiment_score)
#         self.severity_history.append(severity_score)
#         self.disease_history.append(llm_diseases)
    
#     def plot_severity_trend(self):
#         """Plot severity trend over time"""
#         if len(self.severity_history) < 2:
#             print("\n⚠️  Need at least 2 messages to show trend")
#             return
        
#         fig, ax = plt.subplots(figsize=(10, 6))
#         x = range(1, len(self.severity_history) + 1)
#         y = self.severity_history
#         ax.plot(x, y, marker='o', linewidth=3, markersize=10, color='#764ba2')
#         ax.axhspan(0, 30, alpha=0.2, color='green', label='Normal')
#         ax.axhspan(30, 60, alpha=0.2, color='yellow', label='Moderate')
#         ax.axhspan(60, 100, alpha=0.2, color='red', label='Serious')
#         ax.axhline(y=30, color='orange', linestyle='--', alpha=0.7)
#         ax.axhline(y=60, color='red', linestyle='--', alpha=0.7)
#         ax.set_xlabel('Message Number', fontsize=12, fontweight='bold')
#         ax.set_ylabel('Severity Score', fontsize=12, fontweight='bold')
#         ax.set_title('Mental Health Severity Trend', fontsize=14, fontweight='bold', pad=20)
#         ax.set_ylim(0, 100)
#         ax.grid(True, alpha=0.3)
#         ax.legend(loc='upper right')
#         plt.tight_layout()
#         plt.show()
    
#     def get_text_summary(self):
#         """Summary based purely on LLM feedback"""
#         if not self.sessions:
#             return "No data available yet."
        
#         avg_sentiment = np.mean(self.sentiment_history)
#         avg_severity = np.mean(self.severity_history)
#         current_severity = self.severity_history[-1] if self.severity_history else 0
        
#         if current_severity < 30:
#             status = "Normal ✅"
#             recommendation_level = "self-care"
#         elif current_severity < 60:
#             status = "Moderate ⚠️"
#             recommendation_level = "professional"
#         else:
#             status = "Serious 🆘"
#             recommendation_level = "urgent"
        
#         summary = f"""
# ╔══════════════════════════════════════════════════════════════════╗
# ║          MENTAL HEALTH ANALYSIS REPORT                          ║
# ╚══════════════════════════════════════════════════════════════════╝

# 📊 OVERALL STATISTICS:
#    • Total Messages: {len(self.sessions)}
#    • Average Sentiment: {avg_sentiment:.2f}
#    • Average Severity Score: {avg_severity:.1f}/100
#    • Current Severity Score: {current_severity:.1f}/100
#    • Current Status: {status}

# 🏥 DETECTED CONDITIONS (from AI analysis):
# """
#         for i, diseases in enumerate(self.disease_history, 1):
#             if diseases:
#                 summary += f"   • Message {i}: {', '.join(diseases)}\n"
#             else:
#                 summary += f"   • Message {i}: None\n"
        
#         summary += f"\n💡 RECOMMENDATIONS ({recommendation_level.upper()}):\n"
#         if recommendation_level == "self-care":
#             summary += """
#    ✓ Practice meditation, exercise, and journaling
#    ✓ Maintain sleep hygiene
#    ✓ Stay connected with friends/family
# """
#         elif recommendation_level == "professional":
#             summary += """
#    ⚠️  Consider scheduling a consultation with a therapist
#    ⚠️  Continue self-care practices
#    ⚠️  Monitor symptoms regularly
# """
#         else:
#             summary += """
#    🆘 IMMEDIATE ACTION REQUIRED:
#    • Contact a mental health professional IMMEDIATELY
#    • Call National Suicide Prevention Lifeline: 988
#    • Crisis Text Line: Text HOME to 741741
# """
#         summary += "\n" + "="*70
#         return summary


# class MentalHealthChatbot:
#     def __init__(self):
#         self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
#         self.conversation_history = []
#         self.model = "llama-3.3-70b-versatile"
#         self.analytics = MentalHealthAnalytics()
        
#         self.system_prompt = """You are an advanced AI mental health assistant. For each user message:

# 1. Analyze sentiment and severity (Normal/Moderate/Serious).
# 2. Identify up to 3 possible mental health conditions consistent with the message.
# 3. Respond empathetically.
# 4. Provide the severity_score (0-100) and conditions in JSON format:
# {
#   "conditions": ["Depression", "Anxiety"],
#   "severity": "Moderate",
#   "severity_score": 55
# }
# 5. NEVER diagnose definitively.
# 6. If crisis words are detected, respond with emergency instructions."""

#     def add_message(self, role, content):
#         self.conversation_history.append({"role": role, "content": content})

#     def detect_crisis(self, message):
#         crisis_keywords = [
#             "suicide", "kill myself", "end my life", "want to die", 
#             "no reason to live", "better off dead", "self harm", "hurt myself"
#         ]
#         return any(keyword in message.lower() for keyword in crisis_keywords)

#     def get_crisis_response(self):
#         return """🆘 I'm very concerned about what you're sharing. Your life has value and meaning.

# **IMMEDIATE CRISIS RESOURCES - PLEASE REACH OUT NOW:**
# 📞 National Suicide Prevention Lifeline: 988 (US)
# 💬 Crisis Text Line: Text HOME to 741741
# 🌐 International: findahelpline.com"""

#     def chat(self, user_message):
#         # Check crisis first
#         if self.detect_crisis(user_message):
#             crisis_response = self.get_crisis_response()
#             self.add_message("user", user_message)
#             self.add_message("assistant", crisis_response)
#             self.analytics.add_session_data(user_message, ["CRISIS"], -1.0, "Serious", 100)
#             return crisis_response, ["CRISIS"], "Serious", 100

#         self.add_message("user", user_message)
#         messages = [{"role": "system", "content": self.system_prompt}]
#         messages.extend(self.conversation_history)

#         try:
#             response = self.client.chat.completions.create(
#                 model=self.model,
#                 messages=messages,
#                 temperature=0.7,
#                 max_tokens=1024,
#                 top_p=0.9
#             )

#             assistant_message = response.choices[0].message.content
#             self.add_message("assistant", assistant_message)

#             # Parse JSON from LLM
#             try:
#                 parsed = json.loads(assistant_message)
#                 detected_conditions = parsed.get("conditions", [])
#                 severity = parsed.get("severity", "Normal")
#                 severity_score = parsed.get("severity_score", 0)
#             except Exception:
#                 detected_conditions = []
#                 severity = "Normal"
#                 severity_score = 20

#             # Sentiment for tracking
#             blob = TextBlob(user_message)
#             sentiment = blob.sentiment.polarity

#             self.analytics.add_session_data(user_message, detected_conditions, sentiment, severity, severity_score)

#             return assistant_message, detected_conditions, severity, severity_score

#         except Exception as e:
#             return f"Error: {str(e)}", [], "Normal", 0


# def main():
#     print("=" * 80)
#     print("AI Mental Health Assistant (LLM-based, JSON disease prediction)".center(80))
#     print("=" * 80)

#     if not os.environ.get("GROQ_API_KEY"):
#         print("\n⚠️  ERROR: GROQ_API_KEY not found!")
#         return

#     chatbot = MentalHealthChatbot()
#     print("\n🤖 AI Assistant: Hello! I'm here to listen and help. How are you feeling today?\n")

#     while True:
#         try:
#             user_input = input("You: ").strip()
#             if not user_input:
#                 continue

#             if user_input.lower() == 'quit':
#                 print("\n" + chatbot.analytics.get_text_summary())
#                 print("\n💙 Take care of yourself. Seeking help is a sign of strength.")
#                 break
#             if user_input.lower() == 'severity':
#                 chatbot.analytics.plot_severity_trend()
#                 continue
#             if user_input.lower() == 'report':
#                 print(chatbot.analytics.get_text_summary())
#                 continue
#             if user_input.lower() == 'clear':
#                 chatbot.conversation_history = []
#                 chatbot.analytics = MentalHealthAnalytics()
#                 print("\n✓ Conversation cleared.\n")
#                 continue

#             response, conditions, severity, severity_score = chatbot.chat(user_input)
#             print(f"\n🤖 AI Assistant: {response}")
#             if conditions:
#                 print(f"\n📋 Detected Conditions: {', '.join(conditions)}")
#             print(f"⚖️  Severity Assessment: {severity} ({severity_score}/100)\n")

#         except KeyboardInterrupt:
#             print("\n\n" + chatbot.analytics.get_text_summary())
#             print("\n💙 Take care! Goodbye.")
#             break
#         except Exception as e:
#             print(f"\n❌ Error: {str(e)}\n")


# if __name__ == "__main__":
#     main()



























# --------------------------------




# import os
# from groq import Groq
# from datetime import datetime
# from dotenv import load_dotenv
# from textblob import TextBlob
# import numpy as np
# import matplotlib.pyplot as plt
# import matplotlib.patches as mpatches
# import json

# load_dotenv()

# class MentalHealthAnalytics:
#     """Analytics and severity tracking based purely on LLM feedback"""
    
#     def __init__(self):
#         self.sessions = []
#         self.sentiment_history = []
#         self.severity_history = []
#         self.disease_history = []
    
#     def add_session_data(self, user_message, llm_diseases, sentiment_score, severity, severity_score):
#         """Record session data from LLM"""
#         self.sessions.append({
#             'timestamp': datetime.now().isoformat(),
#             'message': user_message,
#             'sentiment': sentiment_score,
#             'diseases': llm_diseases,
#             'severity': severity,
#             'severity_score': severity_score
#         })
#         self.sentiment_history.append(sentiment_score)
#         self.severity_history.append(severity_score)
#         self.disease_history.append(llm_diseases)
    
#     def plot_severity_trend(self):
#         """Plot severity trend over time"""
#         if len(self.severity_history) < 2:
#             print("\n⚠️  Need at least 2 messages to show trend")
#             return
        
#         fig, ax = plt.subplots(figsize=(10, 6))
#         x = range(1, len(self.severity_history) + 1)
#         y = self.severity_history
#         ax.plot(x, y, marker='o', linewidth=3, markersize=10, color='#764ba2')
#         ax.axhspan(0, 30, alpha=0.2, color='green', label='Normal')
#         ax.axhspan(30, 60, alpha=0.2, color='yellow', label='Moderate')
#         ax.axhspan(60, 100, alpha=0.2, color='red', label='Serious')
#         ax.axhline(y=30, color='orange', linestyle='--', alpha=0.7)
#         ax.axhline(y=60, color='red', linestyle='--', alpha=0.7)
#         ax.set_xlabel('Message Number', fontsize=12, fontweight='bold')
#         ax.set_ylabel('Severity Score', fontsize=12, fontweight='bold')
#         ax.set_title('Mental Health Severity Trend', fontsize=14, fontweight='bold', pad=20)
#         ax.set_ylim(0, 100)
#         ax.grid(True, alpha=0.3)
#         ax.legend(loc='upper right')
#         plt.tight_layout()
#         plt.show()
    
#     def plot_dashboard(self):
#         """Plot comprehensive dashboard"""
#         if len(self.sessions) < 1:
#             print("\n⚠️  No session data available to show dashboard")
#             return
        
#         # Disease frequency across sessions
#         all_conditions = {}
#         for cond_list in self.disease_history:
#             for c in cond_list:
#                 all_conditions[c] = all_conditions.get(c, 0) + 1
        
#         if not all_conditions:
#             print("\n⚠️  No conditions detected yet")
#             return

#         fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14,6))
        
#         # Left: Disease distribution
#         labels = list(all_conditions.keys())
#         values = list(all_conditions.values())
#         colors = plt.cm.tab20(np.linspace(0.2,0.8,len(labels)))
#         ax1.pie(values, labels=labels, autopct='%1.1f%%', colors=colors)
#         ax1.set_title("Predicted Mental Health Conditions", fontweight='bold')
        
#         # Right: Severity distribution
#         severity_counts = {
#             'Normal': sum(1 for s in self.severity_history if s < 30),
#             'Moderate': sum(1 for s in self.severity_history if 30 <= s < 60),
#             'Serious': sum(1 for s in self.severity_history if s >= 60)
#         }
#         sev_labels = [k for k,v in severity_counts.items() if v>0]
#         sev_values = [v for v in severity_counts.values() if v>0]
#         colors_sev = ['#66bb6a', '#ffd54f', '#ef5350'][:len(sev_labels)]
#         ax2.pie(sev_values, labels=sev_labels, autopct='%1.1f%%', colors=colors_sev)
#         ax2.set_title("Severity Distribution", fontweight='bold')
        
#         plt.tight_layout()
#         plt.show()
    
#     def get_text_summary(self):
#         """Summary based purely on LLM feedback"""
#         if not self.sessions:
#             return "No data available yet."
        
#         avg_sentiment = np.mean(self.sentiment_history)
#         avg_severity = np.mean(self.severity_history)
#         current_severity = self.severity_history[-1] if self.severity_history else 0
        
#         if current_severity < 30:
#             status = "Normal ✅"
#             recommendation_level = "self-care"
#         elif current_severity < 60:
#             status = "Moderate ⚠️"
#             recommendation_level = "professional"
#         else:
#             status = "Serious 🆘"
#             recommendation_level = "urgent"
        
#         summary = f"""
# ╔══════════════════════════════════════════════════════════════════╗
# ║          MENTAL HEALTH ANALYSIS REPORT                          ║
# ╚══════════════════════════════════════════════════════════════════╝

# 📊 OVERALL STATISTICS:
#    • Total Messages: {len(self.sessions)}
#    • Average Sentiment: {avg_sentiment:.2f}
#    • Average Severity Score: {avg_severity:.1f}/100
#    • Current Severity Score: {current_severity:.1f}/100
#    • Current Status: {status}

# 🏥 DETECTED CONDITIONS (from AI analysis):
# """
#         for i, diseases in enumerate(self.disease_history, 1):
#             if diseases:
#                 summary += f"   • Message {i}: {', '.join(diseases)}\n"
#             else:
#                 summary += f"   • Message {i}: None\n"
        
#         summary += f"\n💡 RECOMMENDATIONS ({recommendation_level.upper()}):\n"
#         if recommendation_level == "self-care":
#             summary += """
#    ✓ Practice meditation, exercise, and journaling
#    ✓ Maintain sleep hygiene
#    ✓ Stay connected with friends/family
# """
#         elif recommendation_level == "professional":
#             summary += """
#    ⚠️  Consider scheduling a consultation with a therapist
#    ⚠️  Continue self-care practices
#    ⚠️  Monitor symptoms regularly
# """
#         else:
#             summary += """
#    🆘 IMMEDIATE ACTION REQUIRED:
#    • Contact a mental health professional IMMEDIATELY
#    • Call National Suicide Prevention Lifeline: 988
#    • Crisis Text Line: Text HOME to 741741
# """
#         summary += "\n" + "="*70
#         return summary

#     def get_activity_recommendations(self, activity):
#         """Provide activity suggestions based on detected conditions"""
#         if not self.disease_history:
#             return "No session data available to suggest activities."
        
#         activity = activity.lower()
#         rec_text = f"💡 Recommendations for {activity} based on your conditions:\n"
#         latest_conditions = self.disease_history[-1] if self.disease_history else []

#         if not latest_conditions:
#             rec_text += "   • No specific conditions detected. General self-care recommended.\n"
#             return rec_text

#         for cond in latest_conditions:
#             cond_lower = cond.lower()
#             if activity in ["meditation", "exercise"]:
#                 if cond_lower in ["depression", "anxiety", "stress"]:
#                     rec_text += f"   • {cond}: Daily meditation or light exercise 20-30 min\n"
#                 elif cond_lower in ["adhd", "bipolar disorder"]:
#                     rec_text += f"   • {cond}: Physical activity helps focus and mood regulation\n"
#             elif activity in ["books", "music"]:
#                 if cond_lower in ["adhd", "bipolar disorder", "ocd"]:
#                     rec_text += f"   • {cond}: Engage with music or reading to improve focus and relaxation\n"
#                 elif cond_lower in ["depression", "anxiety"]:
#                     rec_text += f"   • {cond}: Listening to calming music or reading uplifting books\n"
#         return rec_text


# class MentalHealthChatbot:
#     def __init__(self):
#         self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
#         self.conversation_history = []
#         self.model = "llama-3.3-70b-versatile"
#         self.analytics = MentalHealthAnalytics()
        
#         self.system_prompt = """You are an advanced AI mental health assistant. For each user message:

# 1. Analyze sentiment and severity (Normal/Moderate/Serious).
# 2. Identify up to 3 possible mental health conditions consistent with the message.
# 3. Respond empathetically.
# 4. Provide the severity_score (0-100) and conditions in JSON format:
# {
#   "conditions": ["Depression", "Anxiety"],
#   "severity": "Moderate",
#   "severity_score": 55
# }
# 5. NEVER diagnose definitively.
# 6. If crisis words are detected, respond with emergency instructions."""

#     def add_message(self, role, content):
#         self.conversation_history.append({"role": role, "content": content})

#     def detect_crisis(self, message):
#         crisis_keywords = [
#             "suicide", "kill myself", "end my life", "want to die", 
#             "no reason to live", "better off dead", "self harm", "hurt myself"
#         ]
#         return any(keyword in message.lower() for keyword in crisis_keywords)

#     def get_crisis_response(self):
#         return """🆘 I'm very concerned about what you're sharing. Your life has value and meaning.

# **IMMEDIATE CRISIS RESOURCES - PLEASE REACH OUT NOW:**
# 📞 National Suicide Prevention Lifeline: 988 (US)
# 💬 Crisis Text Line: Text HOME to 741741
# 🌐 International: findahelpline.com"""

#     def chat(self, user_message):
#         # Check crisis first
#         if self.detect_crisis(user_message):
#             crisis_response = self.get_crisis_response()
#             self.add_message("user", user_message)
#             self.add_message("assistant", crisis_response)
#             self.analytics.add_session_data(user_message, ["CRISIS"], -1.0, "Serious", 100)
#             return crisis_response, ["CRISIS"], "Serious", 100

#         self.add_message("user", user_message)
#         messages = [{"role": "system", "content": self.system_prompt}]
#         messages.extend(self.conversation_history)

#         try:
#             response = self.client.chat.completions.create(
#                 model=self.model,
#                 messages=messages,
#                 temperature=0.7,
#                 max_tokens=1024,
#                 top_p=0.9
#             )

#             assistant_message = response.choices[0].message.content
#             self.add_message("assistant", assistant_message)

#             # Parse JSON from LLM
#             try:
#                 parsed = json.loads(assistant_message)
#                 detected_conditions = parsed.get("conditions", [])
#                 severity = parsed.get("severity", "Normal")
#                 severity_score = parsed.get("severity_score", 0)
#             except Exception:
#                 detected_conditions = []
#                 severity = "Normal"
#                 severity_score = 20

#             # Sentiment for tracking
#             blob = TextBlob(user_message)
#             sentiment = blob.sentiment.polarity

#             self.analytics.add_session_data(user_message, detected_conditions, sentiment, severity, severity_score)

#             return assistant_message, detected_conditions, severity, severity_score

#         except Exception as e:
#             return f"Error: {str(e)}", [], "Normal", 0


# def main():
#     print("=" * 80)
#     print("AI Mental Health Assistant (LLM-based, JSON disease prediction)".center(80))
#     print("=" * 80)

#     if not os.environ.get("GROQ_API_KEY"):
#         print("\n⚠️  ERROR: GROQ_API_KEY not found!")
#         return

#     chatbot = MentalHealthChatbot()
#     print("\n🤖 AI Assistant: Hello! I'm here to listen and help. How are you feeling today?\n")

#     while True:
#         try:
#             user_input = input("You: ").strip()
#             if not user_input:
#                 continue

#             cmd = user_input.lower()
#             if cmd == 'quit':
#                 print("\n" + chatbot.analytics.get_text_summary())
#                 print("\n💙 Take care of yourself. Seeking help is a sign of strength.")
#                 break
#             elif cmd == 'severity':
#                 chatbot.analytics.plot_severity_trend()
#                 continue
#             elif cmd == 'dashboard':
#                 chatbot.analytics.plot_dashboard()
#                 continue
#             elif cmd == 'summary' or cmd == 'report':
#                 print(chatbot.analytics.get_text_summary())
#                 continue
#             elif cmd == 'clear':
#                 chatbot.conversation_history = []
#                 chatbot.analytics = MentalHealthAnalytics()
#                 print("\n✓ Conversation cleared.\n")
#                 continue
#             elif cmd in ['meditation', 'exercise', 'books', 'music']:
#                 print("\n" + chatbot.analytics.get_activity_recommendations(cmd))
#                 continue

#             response, conditions, severity, severity_score = chatbot.chat(user_input)
#             print(f"\n🤖 AI Assistant: {response}")
#             if conditions:
#                 print(f"\n📋 Detected Conditions: {', '.join(conditions)}")
#             print(f"⚖️  Severity Assessment: {severity} ({severity_score}/100)\n")

#         except KeyboardInterrupt:
#             print("\n\n" + chatbot.analytics.get_text_summary())
#             print("\n💙 Take care! Goodbye.")
#             break
#         except Exception as e:
#             print(f"\n❌ Error: {str(e)}\n")


# if __name__ == "__main__":
#     main()





import os
from groq import Groq
from datetime import datetime
from dotenv import load_dotenv
from textblob import TextBlob
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import json

load_dotenv()


class MentalHealthAnalytics:
    """Analytics and severity tracking based purely on LLM feedback"""

    def __init__(self):
        self.sessions = []
        self.sentiment_history = []
        self.severity_history = []
        self.disease_history = []

    def add_session_data(self, user_message, llm_diseases, sentiment_score, severity, severity_score):
        """Record session data from LLM"""
        self.sessions.append({
            'timestamp': datetime.now().isoformat(),
            'message': user_message,
            'sentiment': sentiment_score,
            'diseases': llm_diseases,
            'severity': severity,
            'severity_score': severity_score
        })
        self.sentiment_history.append(sentiment_score)
        self.severity_history.append(severity_score)
        self.disease_history.append(llm_diseases)

    def get_last_meaningful_conditions(self):
        """Return the last session with actual detected conditions, ignoring empty/CRISIS only"""
        for diseases in reversed(self.disease_history):
            filtered = [d for d in diseases if d != "CRISIS"]
            if filtered:
                return filtered
        return []

    def plot_severity_trend(self):
        """Plot severity trend over time"""
        if len(self.severity_history) < 2:
            print("\n⚠️  Need at least 2 messages to show trend")
            return

        fig, ax = plt.subplots(figsize=(10, 6))
        x = range(1, len(self.severity_history) + 1)
        y = self.severity_history
        ax.plot(x, y, marker='o', linewidth=3, markersize=10, color='#764ba2')
        ax.axhspan(0, 30, alpha=0.2, color='green', label='Normal')
        ax.axhspan(30, 60, alpha=0.2, color='yellow', label='Moderate')
        ax.axhspan(60, 100, alpha=0.2, color='red', label='Serious')
        ax.axhline(y=30, color='orange', linestyle='--', alpha=0.7)
        ax.axhline(y=60, color='red', linestyle='--', alpha=0.7)
        ax.set_xlabel('Message Number', fontsize=12, fontweight='bold')
        ax.set_ylabel('Severity Score', fontsize=12, fontweight='bold')
        ax.set_title('Mental Health Severity Trend', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylim(0, 100)
        ax.grid(True, alpha=0.3)
        ax.legend(loc='upper right')
        plt.tight_layout()
        plt.show()

    def plot_dashboard(self):
        """Plot comprehensive dashboard with conditions and severity percentages"""
        if not self.sessions:
            print("\n⚠️ No messages yet to show dashboard")
            return

        # Aggregate condition counts
        condition_counts = {}
        for diseases in self.disease_history:
            for d in diseases:
                if d not in condition_counts:
                    condition_counts[d] = 0
                condition_counts[d] += 1

        # Severity distribution
        severity_counts = {
            'Normal': sum(1 for s in self.severity_history if s < 30),
            'Moderate': sum(1 for s in self.severity_history if 30 <= s < 60),
            'Serious': sum(1 for s in self.severity_history if s >= 60)
        }

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        # Condition distribution
        if condition_counts:
            labels = list(condition_counts.keys())
            values = list(condition_counts.values())
            colors = plt.cm.RdYlGn_r(np.linspace(0.3, 0.9, len(labels)))
            ax1.pie(values, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
            ax1.set_title('Detected Mental Health Conditions', fontsize=14, fontweight='bold')
        else:
            ax1.text(0.5, 0.5, "No conditions detected yet", ha='center', va='center', fontsize=12)

        # Severity distribution
        sev_labels = [k for k, v in severity_counts.items() if v > 0]
        sev_values = [v for v in severity_counts.values() if v > 0]
        sev_colors = ['#66bb6a', '#ffd54f', '#ef5350'][:len(sev_labels)]
        ax2.pie(sev_values, labels=sev_labels, autopct='%1.1f%%', colors=sev_colors, startangle=90)
        ax2.set_title('Severity Distribution', fontsize=14, fontweight='bold')

        plt.tight_layout()
        plt.show()

    def get_text_summary(self):
        """Summary based on LLM feedback, uses the most severe session"""
        if not self.sessions:
            return "No data available yet."

        avg_sentiment = np.mean(self.sentiment_history)
        avg_severity = np.mean(self.severity_history)

        # Find session with max severity score
        max_index = np.argmax(self.severity_history)
        current_severity_score = self.severity_history[max_index]
        current_diseases = self.disease_history[max_index]

        # Determine severity status
        if current_severity_score >= 60:
            status = "Serious 🆘"
            recommendation_level = "urgent"
        elif current_severity_score >= 30:
            status = "Moderate ⚠️"
            recommendation_level = "professional"
        else:
            status = "Normal ✅"
            recommendation_level = "self-care"

        # Use last meaningful conditions for recommendations
        meaningful_conditions = self.get_last_meaningful_conditions()

        summary = f"""
╔══════════════════════════════════════════════════════════════════╗
║          MENTAL HEALTH ANALYSIS REPORT                          ║
╚══════════════════════════════════════════════════════════════════╝

📊 OVERALL STATISTICS:
   • Total Messages: {len(self.sessions)}
   • Average Sentiment: {avg_sentiment:.2f}
   • Average Severity Score: {avg_severity:.1f}/100
   • Current Severity Score: {current_severity_score:.1f}/100
   • Current Status: {status}

🏥 DETECTED CONDITIONS (latest meaningful message):
"""
        if meaningful_conditions:
            summary += "   • " + ", ".join(meaningful_conditions) + "\n"
        else:
            summary += "   • None\n"

        summary += f"\n💡 RECOMMENDATIONS ({recommendation_level.upper()}):\n"

        if recommendation_level == "self-care":
            if meaningful_conditions:
                summary += "   ✓ Practice meditation, exercise, and journaling\n"
                summary += "   ✓ Maintain sleep hygiene\n"
                summary += "   ✓ Stay connected with friends/family\n"
                summary += "   ✓ Engage in hobbies like reading, music, or art\n"
            else:
                summary += "   ✓ General self-care recommended.\n"
        elif recommendation_level == "professional":
            summary += """
   ⚠️  Consider scheduling a consultation with a therapist
   ⚠️  Continue self-care practices
   ⚠️  Monitor symptoms regularly
"""
        else:  # urgent
            summary += """
   🆘 IMMEDIATE ACTION REQUIRED:
   • Contact a mental health professional IMMEDIATELY
   • Call National Suicide Prevention Lifeline: 988
   • Crisis Text Line: Text HOME to 741741
   • Do not stay alone
"""
        summary += "\n" + "=" * 70
        return summary

    def get_activity_recommendation(self, activity):
        """Provide activity-based recommendations based on last meaningful conditions"""
        meaningful_conditions = self.get_last_meaningful_conditions()
        msg = f"\n💡 Recommendations for {activity} based on your conditions:\n"
        if not meaningful_conditions:
            msg += "   • General self-care recommended.\n"
            return msg

        rec_map = {
            "meditation": [
                "Helps reduce anxiety and stress",
                "Calms racing thoughts",
                "Supports emotional regulation"
            ],
            "exercise": [
                "Boosts mood and energy",
                "Improves sleep quality",
                "Reduces stress and anxiety"
            ],
            "music": [
                "Can improve mood and reduce tension",
                "Helps focus and mindfulness",
                "Supports relaxation"
            ],
            "books": [
                "Reading can reduce stress",
                "Enhances mindfulness and focus",
                "Provides distraction and learning"
            ]
        }

        recs = rec_map.get(activity.lower(), ["General self-care recommended"])
        for r in recs:
            msg += f"   • {r}\n"
        return msg


class MentalHealthChatbot:
    def __init__(self):
        self.client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
        self.conversation_history = []
        self.model = "llama-3.3-70b-versatile"
        self.analytics = MentalHealthAnalytics()

        self.system_prompt = """You are an advanced AI mental health assistant. For each user message:

1. Analyze sentiment and severity (Normal/Moderate/Serious).
2. Identify up to 3 possible mental health conditions consistent with the message.
3. Respond empathetically.
4. Provide the severity_score (0-100) and conditions in JSON format:
{
  "conditions": ["Depression", "Anxiety"],
  "severity": "Moderate",
  "severity_score": 55
}
5. NEVER diagnose definitively.
6. If crisis words are detected, respond with emergency instructions."""

    def add_message(self, role, content):
        self.conversation_history.append({"role": role, "content": content})

    def detect_crisis(self, message):
        crisis_keywords = [
            "suicide", "kill myself", "end my life", "want to die",
            "no reason to live", "better off dead", "self harm", "hurt myself"
        ]
        return any(keyword in message.lower() for keyword in crisis_keywords)

    def get_crisis_response(self):
        return """🆘 I'm very concerned about what you're sharing. Your life has value and meaning.

**IMMEDIATE CRISIS RESOURCES - PLEASE REACH OUT NOW:**
📞 National Suicide Prevention Lifeline: 988 (US)
💬 Crisis Text Line: Text HOME to 741741
🌐 International: findahelpline.com"""

    def chat(self, user_message):
        # Check crisis first
        if self.detect_crisis(user_message):
            crisis_response = self.get_crisis_response()
            self.add_message("user", user_message)
            self.add_message("assistant", crisis_response)
            self.analytics.add_session_data(user_message, ["CRISIS"], -1.0, "Serious", 100)
            return crisis_response, ["CRISIS"], "Serious", 100

        self.add_message("user", user_message)
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation_history)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
                top_p=0.9
            )

            assistant_message = response.choices[0].message.content
            self.add_message("assistant", assistant_message)

            # Parse JSON from LLM
            try:
                parsed = json.loads(assistant_message)
                detected_conditions = parsed.get("conditions", [])
                severity = parsed.get("severity", "Normal")
                severity_score = parsed.get("severity_score", 0)
            except Exception:
                detected_conditions = []
                severity = "Normal"
                severity_score = 20

            # Sentiment for tracking
            blob = TextBlob(user_message)
            sentiment = blob.sentiment.polarity

            self.analytics.add_session_data(user_message, detected_conditions, sentiment, severity, severity_score)

            return assistant_message, detected_conditions, severity, severity_score

        except Exception as e:
            return f"Error: {str(e)}", [], "Normal", 0


def main():
    print("=" * 80)
    print("AI Mental Health Assistant (LLM-based, JSON disease prediction)".center(80))
    print("=" * 80)

    if not os.environ.get("GROQ_API_KEY"):
        print("\n⚠️  ERROR: GROQ_API_KEY not found!")
        return

    chatbot = MentalHealthChatbot()
    print("\n🤖 AI Assistant: Hello! I'm here to listen and help. How are you feeling today?\n")

    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue

            cmd = user_input.lower()
            if cmd == 'quit':
                print("\n" + chatbot.analytics.get_text_summary())
                print("\n💙 Take care of yourself. Seeking help is a sign of strength.")
                break
            if cmd == 'dashboard':
                chatbot.analytics.plot_dashboard()
                continue
            if cmd == 'severity':
                chatbot.analytics.plot_severity_trend()
                continue
            if cmd == 'summary':
                print(chatbot.analytics.get_text_summary())
                continue
            if cmd == 'clear':
                chatbot.conversation_history = []
                chatbot.analytics = MentalHealthAnalytics()
                print("\n✓ Conversation cleared.\n")
                continue
            if cmd in ['meditation', 'exercise', 'music', 'books']:
                print(chatbot.analytics.get_activity_recommendation(cmd))
                continue

            response, conditions, severity, severity_score = chatbot.chat(user_input)
            print(f"\n🤖 AI Assistant: {response}")
            if conditions:
                print(f"\n📋 Detected Conditions: {', '.join(conditions)}")
            print(f"⚖️  Severity Assessment: {severity} ({severity_score}/100)\n")

        except KeyboardInterrupt:
            print("\n\n" + chatbot.analytics.get_text_summary())
            print("\n💙 Take care! Goodbye.")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    main()
