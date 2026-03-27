import google.generativeai as genai

API_KEY = "AIzaSyD9nbGSud_IDedH_XHGIIl4ZNlL4fdsEMA"
genai.configure(api_key=API_KEY)

model_name = "gemini-flash-latest"
print(f"Testing model: {model_name}")
try:
    model = genai.GenerativeModel(model_name=model_name)
    response = model.generate_content("Hello")
    print(f"RESULT: SUCCESS - {response.text[:20]}...")
except Exception as e:
    print(f"RESULT: FAILED - {e}")
