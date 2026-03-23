import PyPDF2
from pdf2image import convert_from_path
import pytesseract
import re
import json
from datetime import datetime

pdf_path = "Jack Moore Letter 13.02.25.pdf"

print("Converting PDF to images for OCR...")
try:
    # Convert PDF to images
    images = convert_from_path(pdf_path, dpi=300)
    
    print(f"Extracted {len(images)} page(s). Running OCR...")
    
    full_text = ""
    for i, image in enumerate(images):
        print(f"Processing page {i+1}...")
        text = pytesseract.image_to_string(image)
        full_text += f"\n--- Page {i+1} ---\n{text}"
    
    print("\n=== EXTRACTED TEXT ===")
    print(full_text)
    
    # Parse email headers
    print("\n\n=== THREAD ANALYSIS ===")
    
    analysis = {
        "file": pdf_path,
        "extraction_date": datetime.now().isoformat(),
        "sha256": "4e95f8e693ef46e93edd22d3204d50ddae6389ac14a6b0f0b6ae58c33a04fc31",
        "headers": {},
        "thread_info": {}
    }
    
    # Extract common email headers
    headers_to_find = [
        "From:", "To:", "Cc:", "Bcc:", "Subject:", "Date:",
        "Thread-Index:", "Thread-Topic:", "References:", "In-Reply-To:",
        "Message-ID:", "X-Mailer:", "Return-Path:", "Received:"
    ]
    
    for header in headers_to_find:
        pattern = rf"{re.escape(header)}\s*(.+?)(?=\n[A-Z][a-z-]+:|$)"
        matches = re.findall(pattern, full_text, re.IGNORECASE | re.DOTALL)
        if matches:
            analysis["headers"][header.replace(":", "")] = matches[0].strip()
    
    # Thread analysis
    if "Thread-Topic" in analysis["headers"]:
        topic = analysis["headers"]["Thread-Topic"]
        analysis["thread_info"]["is_forward"] = "FW:" in topic or "Fwd:" in topic
        analysis["thread_info"]["is_reply"] = "RE:" in topic or "Re:" in topic
        analysis["thread_info"]["base_subject"] = re.sub(r'^(RE:|FW:|Fwd:|Re:)\s*', '', topic, flags=re.IGNORECASE).strip()
    
    if "Thread-Index" in analysis["headers"]:
        analysis["thread_info"]["has_thread_index"] = True
        analysis["thread_info"]["thread_index_value"] = analysis["headers"]["Thread-Index"]
    
    if "References" in analysis["headers"]:
        refs = analysis["headers"]["References"]
        message_ids = re.findall(r'<[^>]+>', refs)
        analysis["thread_info"]["reference_count"] = len(message_ids)
        analysis["thread_info"]["message_ids"] = message_ids
    
    if "In-Reply-To" in analysis["headers"]:
        analysis["thread_info"]["parent_message_id"] = analysis["headers"]["In-Reply-To"]
    
    # Save results
    print(json.dumps(analysis, indent=2))
    
    with open("thread_analysis.json", "w", encoding="utf-8") as f:
        json.dump(analysis, f, indent=2)
    
    with open("thread_analysis.txt", "w", encoding="utf-8") as f:
        f.write("=== EMAIL THREAD ANALYSIS ===\n\n")
        f.write(f"File: {pdf_path}\n")
        f.write(f"SHA-256: {analysis['sha256']}\n")
        f.write(f"Analysis Date: {analysis['extraction_date']}\n\n")
        
        f.write("=== EMAIL HEADERS ===\n")
        for key, value in analysis["headers"].items():
            f.write(f"{key}: {value}\n")
        
        f.write("\n=== THREAD INFORMATION ===\n")
        for key, value in analysis["thread_info"].items():
            f.write(f"{key}: {value}\n")
        
        f.write("\n\n=== FULL EXTRACTED TEXT ===\n")
        f.write(full_text)
    
    print("\n\nAnalysis saved to thread_analysis.json and thread_analysis.txt")
    
except Exception as e:
    print(f"OCR Error: {e}")
    print("\nNote: This requires Tesseract OCR to be installed.")
    print("Download from: https://github.com/UB-Mannheim/tesseract/wiki")
