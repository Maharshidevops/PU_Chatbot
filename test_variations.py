import google.generativeai as genai

# Variations based on the prompt "AIzaSyDpGRon online mode Jx7CKAtF6bAwepMvG5UIB5XIybrD0"
part1 = "AIzaSyDpGRon"
part2 = "Jx7CKAtF6bAwepMvG5UIB5XIybrD0"

variations = [
    part1 + part2,                      # Concatenated
    part1 + "_" + part2,                # Underscore
    part1 + "-" + part2,                # Hyphen
    part2,                              # Just the second part?
]

def test_key(api_key):
    print(f"Testing key: {api_key}")
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content("Hi", request_options={"timeout": 5})
        print(f"SUCCESS: {response.text[:20]}...")
        return True
    except Exception as e:
        print(f"Error: {str(e)[:50]}...")
        return False

for v in variations:
    if test_key(v):
        print(f"WINNER: {v}")
        break
else:
    print("None worked.")
