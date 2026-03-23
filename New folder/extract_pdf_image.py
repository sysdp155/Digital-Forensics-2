import sys
import fitz  # PyMuPDF

def extract_images_from_pdf(pdf_path):
    try:
        doc = fitz.open(pdf_path)
        print(f"Found {len(doc)} page(s)")
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            
            # Render page as image
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # 2x zoom
            output_file = f"page_{page_num + 1}.png"
            pix.save(output_file)
            print(f"Saved page {page_num + 1} as {output_file}")
        
        doc.close()
        print("\nAll pages extracted as images")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_pdf_image.py <pdf_file>")
        sys.exit(1)
    
    pdf_file = sys.argv[1]
    extract_images_from_pdf(pdf_file)
