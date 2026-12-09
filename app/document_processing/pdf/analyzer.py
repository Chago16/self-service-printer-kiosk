from collections.abc import Sequence
from decimal import Decimal
from pathlib import Path

import cv2
import numpy as np
import pymupdf as fitz

from app.document_processing.models import PageAnalysis
from app.modules.pricing.rules import PrintCategory, classify_color_coverage, price_for


class PDFAnalysisError(Exception):
    """Raised when a PDF cannot be opened or analyzed."""


def analyze_pdf(
    pdf_path: Path,
    render_dpi: int = 150,
    min_color_saturation: int = 25,
    min_color_value: int = 40,
) -> list[PageAnalysis]:
    try:
        document = fitz.open(str(pdf_path))
    except (fitz.FileDataError, OSError, RuntimeError, ValueError) as error:
        raise PDFAnalysisError(str(error)) from error

    with document:
        if document.needs_pass:
            raise PDFAnalysisError("Password-protected PDFs are not supported.")
        if document.page_count == 0:
            raise PDFAnalysisError("The PDF contains no pages.")

        results: list[PageAnalysis] = []
        for page_index in range(document.page_count):
            try:
                scale = render_dpi / 72
                pixmap = document[page_index].get_pixmap(
                    matrix=fitz.Matrix(scale, scale),
                    colorspace=fitz.csRGB,
                    alpha=False,
                )
                pixels = np.frombuffer(pixmap.samples, dtype=np.uint8).reshape(
                    pixmap.height, pixmap.width, pixmap.n
                )
                hsv_pixels = cv2.cvtColor(pixels, cv2.COLOR_RGB2HSV)
                colored_pixels = (
                    (hsv_pixels[:, :, 1] > min_color_saturation)
                    & (hsv_pixels[:, :, 2] > min_color_value)
                )
                coverage = float(
                    np.count_nonzero(colored_pixels) * 100 / (pixmap.width * pixmap.height)
                )
            except (RuntimeError, ValueError) as error:
                raise PDFAnalysisError(
                    f"Could not render page {page_index + 1}: {error}"
                ) from error

            category = classify_color_coverage(coverage)
            results.append(
                PageAnalysis(
                    page_number=page_index + 1,
                    color_coverage=coverage,
                    category=category.value,
                    price=price_for(coverage),
                    page_width=document[page_index].rect.width,
                    page_height=document[page_index].rect.height,
                )
            )
        return results

