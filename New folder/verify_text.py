"""
Manual text verification script.
Since OCR installation is challenging, this script will help you manually verify the text.
"""

target_text = """Hi Martin,Thank you for this! What we're ultimately trying to establish, as it may change what you look for.The core questions we need answered are these. Where was the .doc document created — specifically was it created on a personal device at home or on a company device at Pragnell's premises. When was it created — the official story says February 2025 but we believe May 2025. Who else may have seen, edited, approved, or had knowledge of it and when. And when was the metadata cleaned ideally please.We know the PDF appears to have been printed and scanned on an Epson office printer. We need to know if the EXIF data contains a device serial number or network identifier that could locate that specific printer and confirm whether it sits in Pragnell's office or elsewhere.On the DOCX specifically we need you to confirm whether it contains Google Docs artefacts in the customXml folder referencing http://customooxmlschemas.google.com/. We also need you to confirm the 1900 and 1980 timestamp anomalies and whether the September 2025 last modified timestamp is present and reliable.There is also a second PDF in the EML file — my original employment contract. Can you examine that too for any metadata, authorship information, version history, or tracking data that might show who has accessed or handled that document and when.Finally based on everything you've seen across all three files, what specific records would you recommend we formally request from Pragnell, Microsoft, Google, and the email provider to establish who created, edited, approved, and cleaned these documents.We don't need this for court today. We need it to understand what happened and to know exactly what to ask the other side for. Anything you can point us toward that answers who knew what and when would be invaluable.Thank you, Jack."""

print("=" * 80)
print("TEXT TO VERIFY IN PDF")
print("=" * 80)
print(target_text)
print("\n" + "=" * 80)
print("\nPDF FILE: Jack Moore Letter 13.02.25.pdf")
print("PDF METADATA:")
print("  Creation Date: May 14, 2025, 12:24:17 +01:00")
print("  Modified Date: May 14, 2025, 12:24:17 +01:00")
print("\nThe PDF is a scanned image (no embedded text).")
print("An image version has been saved as: page_1.png")
print("\nTo verify the text:")
print("1. Open page_1.png in an image viewer")
print("2. Manually compare the visible text with the target text above")
print("3. Or install Tesseract OCR to automate this process")
print("\nTesseract installation instructions:")
print("  Download from: https://github.com/UB-Mannheim/tesseract/wiki")
print("  Install and add to PATH, then run: python extract_pdf_ocr_fitz.py \"Jack Moore Letter 13.02.25.pdf\"")
