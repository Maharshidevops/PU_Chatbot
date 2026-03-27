import pypdf

def extract_text(pdf_path):
    with open(pdf_path, 'rb') as file:
        reader = pypdf.PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
    return text

if __name__ == "__main__":
    brochure_path = r"c:\Users\hp\OneDrive\Desktop\rudra ai 1\pu brochure.pdf"
    content = extract_text(brochure_path)
    
    # Save a portion of the content to check if it worked and to search
    with open("brochure_text.txt", "w", encoding="utf-8") as f:
        f.write(content)
    
    print("Text extracted successfully.")
