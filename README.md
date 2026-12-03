# OpenCV Tesseract OCR

A Python script that loads an image with **OpenCV**, previews it in a window, and extracts text using **Tesseract OCR** (`pytesseract`).

## Features
- **Configurable Paths:** Set `IMAGE_PATH` for your input image and `TESSERACT_CMD` if Tesseract is not on your system `PATH`.
- **Error Checks:** Verifies file existence, image decoding, and Tesseract availability before running OCR.
- **RGB Conversion:** Converts BGR frames from OpenCV to RGB for Tesseract.
- **Window Cleanup:** Waits for a key press in the preview window and closes OpenCV windows cleanly.

## Prerequisites
1. **Python 3.8+**
2. **Tesseract OCR Engine** installed on your system (Windows installer, `sudo apt install tesseract-ocr`, or `brew install tesseract`).
3. **Python Libraries:**
   ```bash
   pip install opencv-python pytesseract
