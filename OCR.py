from pathlib import Path
import shutil
from typing import Optional
import cv2
import pytesseract


def configure_tesseract(tesseract_cmd: Optional[str] = None) -> None:
    """Configure the Tesseract executable path if provided or found on PATH."""
    if tesseract_cmd:
        cmd_path = Path(tesseract_cmd)
        if not cmd_path.exists():
            raise FileNotFoundError(
                f"Tesseract executable not found at '{cmd_path}'. "
                "Update 'TESSERACT_CMD' with your tesseract.exe path or set it to None if on PATH."
            )
        pytesseract.pytesseract.tesseract_cmd = str(cmd_path)
        return

    found_in_path = shutil.which("tesseract")
    if found_in_path:
        pytesseract.pytesseract.tesseract_cmd = found_in_path
    else:
        print(
            "Warning: 'tesseract' was not found in PATH. "
            "Set 'TESSERACT_CMD' to your tesseract.exe path if OCR fails "
            "(e.g., r'C:\\Program Files\\Tesseract-OCR\\tesseract.exe')."
        )


def extract_text(
    image_path: str,
    tesseract_cmd: Optional[str] = None,
    show_preview: bool = True,
    lang: str = "eng",
) -> str:
    """Load an image, show a preview window, and extract text via Tesseract OCR."""
    configure_tesseract(tesseract_cmd)

    source_file = Path(image_path)
    if not source_file.exists():
        raise FileNotFoundError(
            f"Image file '{source_file}' was not found. "
            "Please update 'IMAGE_PATH' with your image file path."
        )

    img = cv2.imread(str(source_file))
    if img is None:
        raise ValueError(
            f"Could not read image '{source_file}'. "
            "Use a valid image file such as .jpg, .jpeg, or .png."
        )

    if show_preview:
        cv2.imshow("Image", img)
        print("Preview opened. Press any key in the image window to close it.")
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return pytesseract.image_to_string(rgb_img, lang=lang)


if __name__ == "__main__":
    # Replace "your_image.jpg" with the name or path of your target image.
    IMAGE_PATH = "your_image.jpg"

    # Set to None if 'tesseract' is on system PATH, or set full path to tesseract.exe.
    TESSERACT_CMD: Optional[str] = None

    extracted_text = extract_text(
        image_path=IMAGE_PATH,
        tesseract_cmd=TESSERACT_CMD,
        show_preview=True,
        lang="eng",
    )
    print("--- Extracted Text ---")
    print(extracted_text.strip() if extracted_text.strip() else "[No text detected]")
