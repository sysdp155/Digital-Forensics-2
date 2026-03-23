import sys
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io

def extract_text_with_ocr(pdf_path):
    try:
        # Open PDF
        doc = fitz.open(pdf_path)
        print(f"Found {len(doc)} page(s)")
        
        full_text = ""
        for page_num in range(len(doc)):
            print(f"\nProcessing page {page_num + 1}...")
            page = doc[page_num]
            
            # First try to extract text directly
            text = page.get_text()
            if text.strip():
                print(f"  Found embedded text")
                full_text += f"\n--- Page {page_num + 1} (Embedded Text) ---\n{text}\n"
            else:
                # If no text, use OCR
                print(f"  No embedded text, using OCR...")
                # Render page to image
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x zoom for better OCR
                img_data = pix.tobytes("png")
                img = Image.open(io.BytesIO(img_data))
                
                # OCR the image
                text = pytesseract.image_to_string(img)
                full_text += f"\n--- Page {page_num + 1} (OCR) ---\n{text}\n"
        
        doc.close()
        return full_text
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_pdf_ocr_fitz.py <pdf_file>")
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
