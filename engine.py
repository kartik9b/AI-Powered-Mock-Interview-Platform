import requests
import json

class InterviewEngine:
    def __init__(self):
        # Ollama's local address
        self.url = "http://localhost:11434/api/generate"
        self.model = "llama3:8b"

    def get_response(self, history, user_input, persona):
        # Combining history and persona for the local model
        full_prompt = f"System: {persona}\n"
        for msg in history:
            full_prompt += f"User: {msg.get('user', '')}\nAI: {msg.get('ai', '')}\n"
        
        full_prompt += f"User: {user_input}\nAI:"

        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": False # Set to False for a single complete response
        }

        try:
            response = requests.post(self.url, json=payload)
            response.raise_for_status()
            return response.json().get("response", "I'm thinking... but nothing came out.")
        except Exception as e:
            return f"Offline Error: Ensure Ollama is running. Details: {str(e)}"