import pypdf

def check_pdf(pdf_path):
    with open(pdf_path, 'rb') as file:
        reader = pypdf.PdfReader(file)
        print(f"Number of pages: {len(reader.pages)}")
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            print(f"Page {i+1} text length: {len(text)}")
            if text.strip():
                print(f"Page {i+1} snippet: {text[:200]}")

if __name__ == "__main__":
    brochure_path = r"c:\Users\hp\OneDrive\Desktop\rudra ai 1\pu brochure.pdf"
    check_pdf(brochure_path)
