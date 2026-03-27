import google.generativeai as genai
import sys

API_KEY = "AIzaSyD9nbGSud_IDedH_XHGIIl4ZNlL4fdsEMA"
genai.configure(api_key=API_KEY)

print("Starting test for gemini-pro...")
try:
    model = genai.GenerativeModel(model_name="gemini-pro")
    response = model.generate_content("Hello")
    print(f"RESULT: SUCCESS - {response.text[:20]}...")
except Exception as e:
    print(f"RESULT: FAILED - {e}")
