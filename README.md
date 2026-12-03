# AI Text Extractor OCR

AI Text Extractor OCR extracts text from images using Tesseract OCR, enhanced with OpenAI, and returns clean, structured text ready to use.

## Features

- Extracts text from images with Tesseract OCR
- Enhances extraction accuracy with OpenAI
- Preprocesses images with grayscale, resizing, and sharpening
- Processes images in batch for faster workflows
- Provides a command-line interface for quick extraction

## Tech Stack

Python 3.9+ with pytesseract, Pillow, OpenCV, python-dotenv, and openai — see `requirements.txt`. Tesseract OCR must also be installed on the system.

## Usage

```bash
pip install -r requirements.txt
```

Set your OpenAI API key, then run the CLI:

```bash
python src/extractor_cli.py --help
```

## License

MIT — see the LICENSE file.
