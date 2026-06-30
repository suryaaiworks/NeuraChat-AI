import requests
import json
import streamlit as st

OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_CHAT_URL = f"{OLLAMA_BASE_URL}/api/chat"
OLLAMA_TAGS_URL = f"{OLLAMA_BASE_URL}/api/tags"

def check_ollama_running(timeout: float = 2.0) -> bool:
    """
    Checks if the local Ollama server is running.
    """
    try:
        response = requests.get(OLLAMA_BASE_URL, timeout=timeout)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def get_available_models() -> list[str]:
    """
    Retrieves the list of installed Ollama models from the local server.
    """
    try:
        response = requests.get(OLLAMA_TAGS_URL, timeout=3.0)
        if response.status_code == 200:
            data = response.json()
            models = data.get("models", [])
            # Return model names (e.g., 'llama3.2:latest' -> 'llama3.2')
            # Let's keep the full name as returned by Ollama to pull/run it properly
            return [model["name"] for model in models]
        return []
    except requests.exceptions.RequestException:
        return []

def stream_chat_response(
    model: str, 
    messages: list[dict], 
    temperature: float = 0.7, 
    system_prompt: str = ""
):
    """
    Streams responses from Ollama's chat endpoint.
    Yields chunks of text as they arrive.
    """
    # 1. Construct request payload
    formatted_messages = []
    if system_prompt:
        formatted_messages.append({"role": "system", "content": system_prompt})
    
    # Standardize messages to send to Ollama (filter out timestamp etc)
    for msg in messages:
        formatted_messages.append({
            "role": msg["role"],
            "content": msg["content"]
        })
        
    payload = {
        "model": model,
        "messages": formatted_messages,
        "stream": True,
        "options": {
            "temperature": temperature
        }
    }
    
    try:
        with requests.post(OLLAMA_CHAT_URL, json=payload, stream=True, timeout=120) as response:
            if response.status_code == 404:
                raise ValueError(
                    f"Model '{model}' was not found. Please run `ollama pull {model}` in your terminal."
                )
            response.raise_for_status()
            
            for line in response.iter_lines():
                if line:
                    chunk = json.loads(line.decode("utf-8"))
                    # Yield content if present
                    if "message" in chunk and "content" in chunk["message"]:
                        yield chunk["message"]["content"]
                    if chunk.get("done", False):
                        break
                        
    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            raise ValueError(
                f"Model '{model}' is not installed.\n\nRun this command to download it:\n```bash\nollama pull {model}\n```"
            )
        else:
            raise Exception(f"HTTP Error during streaming: {response.reason} ({response.status_code})")
    except requests.exceptions.ConnectionError:
        raise Exception("Failed to connect to local Ollama server. Is it running?")
    except Exception as e:
        raise Exception(f"An unexpected error occurred: {str(e)}")
