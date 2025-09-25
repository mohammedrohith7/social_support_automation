# src/core/services/document_processor.py (Updated)

import fitz  # PyMuPDF
import pytesseract
from PIL import Image
from fastapi import UploadFile
import io
import logging

logger = logging.getLogger(__name__)

async def _process_pdf(file_stream: bytes) -> str:
    # ... (this function remains the same)
    text = ""
    try:
        with fitz.open(stream=file_stream, filetype="pdf") as doc:
            for page in doc:
                text += page.get_text()
        logger.info("Successfully extracted text from PDF.")
        return text
    except Exception as e:
        logger.error(f"Error processing PDF: {e}")
        return ""


async def _process_image(file_stream: bytes) -> str:
    # ... (this function remains the same)
    text = ""
    try:
        image = Image.open(io.BytesIO(file_stream))
        text = pytesseract.image_to_string(image)
        logger.info("Successfully extracted text from image using OCR.")
        return text
    except Exception as e:
        logger.error(f"Error processing image with OCR: {e}")
        return ""

# New function to handle plain text
async def _process_text(file_stream: bytes) -> str:
    """Decodes and returns text from a byte stream."""
    try:
        text = file_stream.decode("utf-8")
        logger.info("Successfully processed plain text file.")
        return text
    except Exception as e:
        logger.error(f"Error processing text file: {e}")
        return ""

async def process_document(file: UploadFile) -> str:
    """
    Processes an uploaded document based on its content type
    and extracts text content.
    """
    contents = await file.read()
    file_type = file.content_type
    
    logger.info(f"Processing document: {file.filename} ({file_type})")

    if file_type == "application/pdf":
        return await _process_pdf(contents)
    elif file_type in ["image/png", "image/jpeg", "image/tiff"]:
        return await _process_image(contents)
    # Add a condition for plain text files
    elif file_type == "text/plain":
        return await _process_text(contents)
    else:
        logger.warning(f"Unsupported file type: {file_type}")
        return "Unsupported file type."