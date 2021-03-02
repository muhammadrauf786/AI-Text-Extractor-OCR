import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ocr_engine import extract_raw_text
from image_utils import preprocess_image

@patch("pytesseract.image_to_string")
def test_extract_raw_text(mock_image_to_string):
    mock_image_to_string.return_value = "Mocked OCR Text\n"
    
    mock_img = MagicMock()
    result = extract_raw_text(mock_img)
    
    assert result == "Mocked OCR Text"
    mock_image_to_string.assert_called_once_with(mock_img)
