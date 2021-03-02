"""
Day 009 - AI Text Extractor (OCR)
src/image_utils.py

Preprocessing tools using Pillow to enhance images before passing to Tesseract.
"""

from PIL import Image, ImageEnhance

def preprocess_image(image_path: str) -> Image.Image:
    """
    Load an image and apply basic preprocessing to improve OCR accuracy.
    Converts to grayscale and enhances contrast.
    """
    try:
        img = Image.open(image_path)
    except Exception as e:
        raise ValueError(f"Failed to open image '{image_path}': {e}")

    # Convert to grayscale
    img = img.convert('L')
    
    # Enhance contrast
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(2.0)
    
    return img
