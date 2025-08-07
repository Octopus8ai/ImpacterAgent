from PIL import Image
import pytesseract
def read_screenshot_text(image_path):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)
    return text
