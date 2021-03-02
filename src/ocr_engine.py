"""
Day 009 - AI Text Extractor (OCR)
src/ocr_engine.py

Wrappers for pytesseract to extract text, and OpenAI to structure it.
"""

import os
import sys

import pytesseract
from pytesseract import TesseractNotFoundError
from PIL import Image
import openai
from dotenv import load_dotenv

load_dotenv()

def extract_raw_text(image: Image.Image) -> str:
    """Uses pytesseract to extract raw text from a PIL Image."""
    try:
        text = pytesseract.image_to_string(image)
        return text.strip()
    except TesseractNotFoundError:
        print("\n❌ Tesseract is not installed or not in your PATH.")
        print("Please install Tesseract OCR for your operating system:")
        print("  - Windows: https://github.com/UB-Mannheim/tesseract/wiki")
        print("  - macOS: brew install tesseract")
        print("  - Linux: sudo apt install tesseract-ocr")
        sys.exit(1)
    except Exception as e:
        print(f"\n⚠️ OCR Error: {e}")
        return ""

def structure_text_with_ai(raw_text: str, context: str = "generic") -> str:
    """Passes raw OCR output to OpenAI to fix typos and structure as JSON/Markdown."""
    if not raw_text:
        return ""
        
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert data entry AI. You will receive messy, raw OCR text. "
        "Your task is to fix obvious OCR typos and extract the key information into a clean, structured format."
    )
    
    if context == "receipt":
        system_prompt += " The document is a receipt. Extract 'Store Name', 'Date', 'Total Amount', and 'Line Items'."
    elif context == "invoice":
        system_prompt += " The document is an invoice. Extract 'Vendor', 'Invoice Number', 'Date', and 'Total Due'."
    else:
        system_prompt += " Present the cleaned text clearly with sensible headings."
        
    prompt = f"Please structure the following raw OCR text:\n\n{raw_text}"
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,
        max_tokens=1000,
    )
    
    return response.choices[0].message.content.strip()
