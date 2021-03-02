# Product Requirements Document (PRD)

**Project Title:** Day 009 - AI Text Extractor (OCR)
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** Researchers, Data Entry Clerks, Students.

## 1. Executive Summary & Objective
The "AI Text Extractor" simplifies the process of converting image-based documents (scanned PDFs, JPEGs of receipts) into searchable, structured text. It combines localized OCR (Tesseract) to grab the raw text, and then uses the OpenAI API to structure the messy output into a clean JSON format or readable markdown.

## 2. Core Features & Capabilities
- **Image Preprocessing:** Uses `OpenCV` or `Pillow` to deskew, convert to grayscale, and enhance contrast before OCR.
- **Text Extraction:** Uses `pytesseract` to read the raw text.
- **AI Structuring:** Passes the raw, often misspelled Tesseract output to the LLM to fix typos and structure it (e.g., extracting "Total Amount" and "Date" from a receipt).
- **Batch Processing:** Can run on a full directory of images.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Pipeline Architecture (Input -> Preprocess -> OCR -> AI -> Output).
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pytesseract`, `Pillow`.

### 3.1 Required Directory Structure
```text
Day_009_AI_Text_Extractor_OCR/
├── Day_009_AI_Text_Extractor_OCR_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── ocr_engine.py
│   ├── image_utils.py
│   └── extractor_cli.py
└── tests/
    ├── __init__.py
    └── test_ocr.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Research Tool" style. Detailed dependencies list (especially for installing the Tesseract system binary).
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Project scaffold and PRD`.
  - **Commit 2:** Message: `Add pytesseract wrapper and Pillow image enhancement`.
  - **Commit 3:** Message: `Add LLM structuring layer for receipt parsing`.
  - **Commit 4:** Message: `Update readme with Tesseract install guide`.

## 5. Security & Edge Cases
- **Missing Binaries:** If Tesseract is not installed on the host OS, the script must catch the `TesseractNotFoundError` and provide a helpful, OS-specific installation link rather than crashing natively.
