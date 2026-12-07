import random
import re
from datetime import datetime

# Simple rule-based chatbot. Add more patterns and responses to expand it.
RULES = [
    (r"\b(hi|hello|hey|good morning|good afternoon|good evening)\b",
     ["Hello! How can I help you today?", "Hi there! What would you like to talk about?"]),
    (r"\bhow are you\b",
     ["I'm running well. Thanks for asking!", "I'm doing fine. How can I assist you?"]),
    (r"\b(your name|who are you)\b",
     ["I'm Kaushal Bot, a Python-based chatbot project."]),
    (r"\b(help|what can you do)\b",
     ["I can answer basic questions, tell the time and date, and have a simple conversation. Try asking: 'What time is it?'"]),
    (r"\b(time|current time)\b",
     [lambda: "The current time is " + datetime.now().strftime("%I:%M %p") + "."]),
    (r"\b(date|today's date|today date)\b",
     [lambda: "Today's date is " + datetime.now().strftime("%d %B %Y") + "."]),
    (r"\b(your creator|who made you)\b",
     ["I was created as a student project using Python and Flask."]),
    (r"\b(thank you|thanks)\b",
     ["You're welcome!", "Glad I could help."]),
    (r"\b(bye|goodbye|see you)\b",
     ["Goodbye! Have a productive day.", "See you again!"]),
    (r"\b(python)\b",
     ["Python is a high-level, interpreted programming language known for its readable syntax."]),
    (r"\b(machine learning| ml )\b",
     ["Machine learning is a branch of AI in which systems learn patterns from data to make predictions or decisions."]),
]

def get_response(message: str) -> str:
    text = re.sub(r"\s+", " ", message.lower()).strip()
    for pattern, responses in RULES:
        if re.search(pattern, text):
            answer = random.choice(responses)
            return answer() if callable(answer) else answer
    return ("I'm not sure I understood that. Try asking in a different way, "
            "or type 'help' to see what I can do.")
