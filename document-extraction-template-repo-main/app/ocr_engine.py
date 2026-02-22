import pytesseract
from pdf2image import convert_from_path
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(file_path):
    print("OCR ENGINE CALLED")

    text = ""

    if file_path.endswith(".pdf"):
        print("PDF detected. Converting to images...")
        pages = convert_from_path(file_path)
        print("PDF conversion done.")
        for page in pages:
            text += pytesseract.image_to_string(page)
    else:
        print("Image detected.")
        img = Image.open(file_path)
        text = pytesseract.image_to_string(img)

    print("Returning extracted text.")
    return text