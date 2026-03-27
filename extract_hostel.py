import fitz
import pytesseract
import base64
import requests
import json
from PIL import Image
import io

# Tesseract might need the path set if it's on Windows
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def find_and_extract_table(pdf_path):
    API_KEY = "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"
    URL = "https://openrouter.ai/api/v1/chat/completions"
    
    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    
    print("Scanning pages for 'Hostel' or 'Bhawans' using basic OCR...")
    target_pages = []
    
    for i in range(total_pages):
        page = doc.load_page(i)
        # Use low DPI for quick OCR scanning
        pix = page.get_pixmap(dpi=72)
        img = Image.open(io.BytesIO(pix.tobytes("png")))
        try:
            text = pytesseract.image_to_string(img).lower()
            if 'hostel' in text or 'bhawan' in text or 'ac' in text.split():
                print(f"Potential match on page {i+1}")
                target_pages.append(i)
        except Exception as e:
            # If tesseract fails (maybe not installed or not in path), let's just send some pages (like the last few normally have fees)
            print("OCR failed:", e)
            target_pages = list(range(max(0, total_pages - 5), total_pages)) 
            break
            
    print(f"Target pages identified: {target_pages}")
    
    # Send targeted pages to Gemini via OpenRouter
    for p in target_pages:
        pix = doc.load_page(p).get_pixmap(dpi=150)
        img_b64 = base64.b64encode(pix.tobytes("png")).decode('utf-8')
        
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "google/gemini-2.0-flash-001",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Please deeply inspect this page for a hostel fees table. Look for names like Atal Bhawan, AC/Non-AC, Occupancy, and exact fee prices. If a table exists, extract it exactly in Markdown format into a table. If there is NO hostel fee information, reply exactly 'NONE_FOUND'."
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{img_b64}"
                            }
                        }
                    ]
                }
            ]
        }
        print(f"Sending page {p+1} to OpenRouter...")
        response = requests.post(URL, headers=headers, json=payload, timeout=60)
        
        if response.status_code == 200:
            result = response.json()['choices'][0]['message']['content']
            if "NONE_FOUND" not in result:
                print(f"\n--- Extracted Hostel Table from Page {p+1} ---")
                # Removed print(result) to avoid UnicodeEncodeError in console
                with open("hostel_extracted.md", "a", encoding="utf-8") as f:
                    f.write(f"### Page {p+1}\n\n{result}\n\n")
        else:
            print(f"Error on page {p+1}:", response.text)

if __name__ == "__main__":
    brochure_path = r"c:\Users\hp\OneDrive\Desktop\rudra ai 1\pu brochure.pdf"
    find_and_extract_table(brochure_path)
