import os
from pathlib import Path

DEFAULT_STORAGE = Path(__file__).resolve().parents[2] / "storage"

STORAGE_ROOT = Path(
    os.getenv("KIDNEYCARE_STORAGE_DIR", str(DEFAULT_STORAGE))
).expanduser().resolve()

UPLOAD_DIR = STORAGE_ROOT / "uploads" / "images"
GRADCAM_DIR = STORAGE_ROOT / "gradcam"
REPORT_DIR = STORAGE_ROOT / "reports" / "pdf"
OCR_DIR = STORAGE_ROOT / "ocr"

for directory in (UPLOAD_DIR, GRADCAM_DIR, REPORT_DIR, OCR_DIR):
    directory.mkdir(parents=True, exist_ok=True)
