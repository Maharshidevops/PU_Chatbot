import requests

try:
    response = requests.post('http://127.0.0.1:5000/chat', json={"message": "Hello", "session_id": "test_session"})
    print(f"Status Code: {response.status_code}")
    import json
    print(f"Response JSON: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Test Error: {e}")
