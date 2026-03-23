import PyPDF2
import json

pdf_path = "Jack Moore Letter 13.02.25.pdf"

with open(pdf_path, 'rb') as file:
    pdf_reader = PyPDF2.PdfReader(file)
    
    # Extract metadata
    metadata = pdf_reader.metadata
    print("=== PDF METADATA ===")
    if metadata:
        for key, value in metadata.items():
            print(f"{key}: {value}")
    else:
        print("No metadata found")
    
    print("\n=== PDF TEXT CONTENT ===")
    # Extract text from all pages
    full_text = ""
    for page_num, page in enumerate(pdf_reader.pages):
        text = page.extract_text()
        full_text += f"\n--- Page {page_num + 1} ---\n{text}"
    
    print(full_text)
    
    # Save to file
    with open("pdf_extracted_data.txt", "w", encoding="utf-8") as output:
        output.write("=== PDF METADATA ===\n")
        if metadata:
            for key, value in metadata.items():
                output.write(f"{key}: {value}\n")
        output.write("\n=== PDF TEXT CONTENT ===\n")
        output.write(full_text)
    
    print("\n\nData saved to pdf_extracted_data.txt")
