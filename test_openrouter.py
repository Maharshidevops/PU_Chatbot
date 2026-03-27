import requests
import json

api_key = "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"

def test_openrouter():
    print(f"Testing OpenRouter key: {api_key[:10]}...")
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "google/gemini-2.0-flash-001", # Common model on OpenRouter
        "messages": [
            {"role": "user", "content": "Hello"}
        ]
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data))
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    test_openrouter()
