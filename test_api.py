import google.generativeai as genai

API_KEY = "AIzaSyDcORUn6o7itz76cLNgTiUT8NqYs1EnOHI"
genai.configure(api_key=API_KEY)

MODEL_NAMES = [
    "gemini-flash-latest",
    "gemini-pro-latest",
    "gemini-2.0-flash",
    "gemini-2.5-flash"
]

def test_chat(model_id):
    print(f"Testing model: {model_id}")
    try:
        model = genai.GenerativeModel(model_name=model_id)
        response = model.generate_content("Hello")
        print(f"Success: {response.text}")
        return True
    except Exception as e:
        print(f"Failed with {model_id}: {e}")
        return False

for name in MODEL_NAMES:
    if test_chat(name):
        print(f"Winner: {name}")
        break
else:
    print("No models worked.")
