import os
import json
from datetime import datetime


def ensure_directories():
    """Ensure required folders exist"""
    folders = [
        "data/conversation_logs",
        "web_app/templates",
        "web_app/static/css",
        "web_app/static/js"
    ]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)


def log_message(role, message, log_dir="data/conversation_logs"):
    """Save messages to a timestamped log file"""
    os.makedirs(log_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(log_dir, f"conversation_{timestamp}.json")

    log_data = {"timestamp": timestamp, "role": role, "message": message}

    with open(log_file, "a", encoding="utf-8") as f:
        json.dump(log_data, f)
        f.write("\n")


def clean_message(text):
    """Basic text sanitizer"""
    return text.strip().replace("\n", " ").replace("\r", "")
