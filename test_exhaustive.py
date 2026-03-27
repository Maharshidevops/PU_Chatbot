import google.generativeai as genai
import time

API_KEY = "AIzaSyDcORUn6o7itz76cLNgTiUT8NqYs1EnOHI"
genai.configure(api_key=API_KEY)

models_to_test = [
    "gemini-1.5-flash",
    "gemini-1.5-flash-latest",
    "gemini-1.5-pro",
    "gemini-2.0-flash",
    "gemini-pro",
    "gemini-flash-latest",
    "gemini-pro-latest"
]

print("Starting exhaustive model test...")
for m_name in models_to_test:
    print(f"Testing {m_name}...", end=" ", flush=True)
    try:
        model = genai.GenerativeModel(model_name=m_name)
        response = model.generate_content("Hi", request_options={"timeout": 5})
        print(f"SUCCESS: {response.text[:20]}...")
        print(f"\nFOUND WORKING MODEL: {m_name}")
        break
    except Exception as e:
        err = str(e)
        if "404" in err:
            print("FAILED (404 Not Found)")
        elif "quota" in err.lower() or "429" in err:
            print("FAILED (Quota Exceeded)")
        else:
            print(f"FAILED ({err[:50]}...)")
    time.sleep(1)
else:
    print("\nNo working model found with this API key.")
