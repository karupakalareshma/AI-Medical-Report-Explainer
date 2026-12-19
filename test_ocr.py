import pytesseract

# Connect Tesseract OCR
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# Check Tesseract version
try:
    version = pytesseract.get_tesseract_version()
    print("Tesseract Version:", version)
    print("OCR is working successfully!")

except Exception as e:
    print("OCR Error:", e)