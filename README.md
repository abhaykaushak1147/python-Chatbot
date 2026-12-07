# Kaushal Bot — Python Chatbot Project

A working browser-based chatbot built with Python, Flask, HTML, CSS and JavaScript. It runs locally and does not require an API key or paid service.

## Requirements
- Python 3.9 or newer
- Internet connection only for installing Flask (not needed to chat after installation)

## Run on Windows
1. Extract the ZIP file.
2. Open the extracted `Kaushal_Chatbot_Project` folder in VS Code.
3. Open Terminal in VS Code (`Terminal` → `New Terminal`).
4. Run:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python app.py
   ```

5. Open the address printed in the terminal, usually `http://127.0.0.1:5000`.

## Try these messages
- Hi
- How are you?
- What is your name?
- Help
- What time is it?
- What is today's date?
- Explain Python
- What is machine learning?
- Thank you
- Bye

## How it works
1. The browser sends the user's message to the Flask `/chat` endpoint.
2. Flask passes the text to `get_response()` in `chatbot.py`.
3. The rule-based engine checks the message against regular-expression patterns.
4. A matching response is returned as JSON and displayed in the chat window.

## Customize responses
Open `chatbot.py`. Add another tuple inside `RULES`:

```python
(r"\b(your pattern)\b", ["Your response here."])
```

Restart `python app.py` after changing the Python code.

## Project limitations
This is a rule-based educational chatbot, not a large language model. It responds to programmed patterns and may not understand questions outside them. It is a complete local working project suitable for demonstrating Python, Flask, HTTP requests, JSON and basic frontend development.
