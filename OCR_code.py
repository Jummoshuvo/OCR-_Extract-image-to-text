from PIL import Image
import pytesseract

# Step 1: Configure path (Windows only)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Step 2: Open the image
image = Image.open("reciept2.jpg")  # Replace with your image file

# Step 3: Extract text
text = pytesseract.image_to_string(image, lang='eng')

# Step 4: Clean text
text = text.strip().replace("\n", " ")

# Step 5: Print result
print("Extracted Text:")
print(text)
