import sys
from pdf2image import convert_from_path
import pytesseract

def extract_text_with_ocr(pdf_path):
    try:
        # Convert PDF to images
        print(f"Converting PDF to images...")
        images = convert_from_path(pdf_path)
        
        print(f"Found {len(images)} page(s)")
        
        full_text = ""
        for i, image in enumerate(images):
            print(f"\nExtracting text from page {i+1}...")
            text = pytesseract.image_to_string(image)
            full_text += f"\n--- Page {i+1} ---\n{text}\n"
        
        return full_text
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_pdf_ocr.py <pdf_file>")
        sys.exit(1)
    
    pdf_file = sys.argv[1]
    text = extract_text_with_ocr(pdf_file)
    
    if text:
        print("\n=== EXTRACTED TEXT ===")
        print(text)
        
        # Save to file
        with open("pdf_ocr_extracted.txt", "w", encoding="utf-8") as f:
            f.write(text)
        print("\nText saved to pdf_ocr_extracted.txt")
