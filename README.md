# AI Text Extractor OCR: Image to Text, Honest Limits

A small Python sketch: preprocess one image or a top-level folder of images, read text locally with Tesseract, then optionally send the extracted text to a hosted language model to structure receipt, invoice or generic fields. A raw flag skips the model and uploads nothing. Read the limits before trusting it with real receipts.

Write-up with honest limits: https://muhammadrauf.com/ai-text-extractor-ocr-image-to-text/

## Honest scope

- Credit: local OCR first, raw mode avoids the model and the upload, verified. Context choices are validated, temperature is 0.1, and a missing Tesseract binary prints operating system install guidance, verified.
- Preprocessing is grayscale plus fixed contrast 2.0 only. No resizing, sharpening, deskew, threshold, denoise or OpenCV, despite earlier claims. A 4000 by 3000 image kept its size, verified.
- Transparent pixels darken instead of flattening onto white, verified. EXIF orientation is ignored, verified. Multi-page TIFF reads page one only, verified. PDF input fails to open as an image, verified.
- OCR runs with engine defaults only: no language, page segmentation mode, DPI hint or confidence data. OCR errors return empty exactly like a blank page, verified.
- Structuring is a prompt sentence, not a schema. No JSON mode or validation, an invented total was printed verbatim, verified. Empty reply content passes silently, missing content crashes, truncation is unchecked, all verified.
- OCR text is unfenced prompt input, an instruction-bearing line reached the prompt verbatim, verified. A 200,000 character result was sent whole, verified.
- Batch mode is top-level, sequential and console-only: no output files, summary, resume or failure count. Provider failure propagates and ends the batch, verified. Missing key and missing binary exit the whole process, verified.
- Receipt and invoice text uploads to a third-party model with no warning, preview or redaction. Use raw mode for private documents.
- The documented file command fails on relative imports, verified, use the module form below. Licence was empty, now MIT, holder Muhammad Rauf.

## Installation

Tesseract OCR must be installed on the system and on PATH, with language data for your documents.

```bash
git clone https://github.com/muhammadrauf786/AI-Text-Extractor-OCR.git
cd AI-Text-Extractor-OCR
pip install -r requirements.txt
python -m src.extractor_cli receipt.jpg --context receipt
python -m src.extractor_cli ./receipts --context invoice
python -m src.extractor_cli receipt.jpg --raw
```

Test on invented documents only. Structuring uploads the extracted text to the model provider.

## Testing

Checked 28 December 2026. All five Python files compile. Behaviour was exercised with invented images through real Pillow preprocessing and with the OCR, model and environment libraries stubbed: grayscale and contrast values, transparent pixel darkening, EXIF orientation ignored, multi-page TIFF first page only, corrupt and PDF inputs, OCR defaults, OCR error returning empty, missing binary guidance and exit, missing key exit, invented and fenced replies verbatim, empty and missing reply content, instruction-bearing OCR text in the prompt, a 200,000 character prompt, provider failure propagating, raw mode, and the documented file command failing on relative imports. Existing test suite not run, pytest, pytesseract, the model library and the environment library are not installed. No live OCR run, no live model call, no real document.

## Build order

1. Flatten transparency, apply EXIF orientation, read every page, upscale, deskew and threshold properly.
2. Expose OCR language and segmentation options, keep word confidence, separate blank from failed.
3. Structure with JSON mode and a schema, validate fields, sum line items against totals, show raw beside structured.
4. Warn before uploading document text, offer redaction, fence OCR text, cap long documents.
5. Batch outputs, summary, resume, failure records and honest exit codes.
6. Fix docs and licence, add tests for preprocessing, validation and batch failures.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
