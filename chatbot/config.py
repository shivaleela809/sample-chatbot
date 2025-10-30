import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

    # Model configuration
    MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile"
)
    
    # Paths
    LOG_DIR = os.getenv("LOG_DIR", "data/conversation_logs")
