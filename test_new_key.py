import google.generativeai as genai
import sys

# Testing the key provided by the user
# Pattern 1: Concatenated
key1 = "AIzaSyDpGRonJx7CKAtF6bAwepMvG5UIB5XIybrD0"

def test_key(api_key):
    print(f"Testing key: {api_key}")
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content("Hi")
        print(f"Result: {response.text}")
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    test_key(key1)
