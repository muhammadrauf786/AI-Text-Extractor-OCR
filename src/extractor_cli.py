"""
Day 009 - AI Text Extractor (OCR)
src/extractor_cli.py

CLI entry point coordinating image preprocessing, OCR, and AI structuring.
"""

import sys
import argparse
from pathlib import Path

from .image_utils import preprocess_image
from .ocr_engine import extract_raw_text, structure_text_with_ai

def process_single_file(file_path: Path, context: str, skip_ai: bool = False):
    print(f"\n📄 Processing: {file_path.name}")
    
    try:
        print("  - Enhancing image...")
        img = preprocess_image(str(file_path))
        
        print("  - Extracting raw text with Tesseract...")
        raw_text = extract_raw_text(img)
        
        if not raw_text:
            print("  ⚠️ No text could be extracted.")
            return
            
        if skip_ai:
            print("\n--- RAW TEXT ---")
            print(raw_text)
            print("----------------")
            return
            
        print("  - Structuring data with OpenAI...")
        structured_data = structure_text_with_ai(raw_text, context)
        
        print("\n" + "="*40)
        print("🤖 STRUCTURED OUTPUT")
        print("="*40)
        print(structured_data)
        print("="*40)
        
    except ValueError as e:
        print(f"⚠️ {e}")

def main():
    parser = argparse.ArgumentParser(description="AI Text Extractor - OCR and structure documents.")
    parser.add_argument("path", type=Path, help="Path to an image file or directory of images.")
    parser.add_argument("--context", choices=["generic", "receipt", "invoice"], default="generic", 
                        help="Tells the AI what type of document this is to better structure the output.")
    parser.add_argument("--raw", action="store_true", help="Skip AI structuring and just output raw OCR text.")
    args = parser.parse_args()
    
    target = args.path.resolve()
    
    if not target.exists():
        print(f"Error: Path '{target}' not found.")
        sys.exit(1)
        
    if target.is_file():
        process_single_file(target, args.context, args.raw)
    elif target.is_dir():
        print(f"📂 Scanning directory {target.name} for images...")
        valid_extensions = {".png", ".jpg", ".jpeg", ".tiff", ".bmp"}
        images = [f for f in target.iterdir() if f.is_file() and f.suffix.lower() in valid_extensions]
        
        if not images:
            print("No valid images found in directory.")
            sys.exit(0)
            
        for img_path in images:
            process_single_file(img_path, args.context, args.raw)

if __name__ == "__main__":
    main()
