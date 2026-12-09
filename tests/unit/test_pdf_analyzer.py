from pathlib import Path

from app.document_processing.pdf.analyzer import analyze_pdf


def test_demo_pdf_can_be_analyzed() -> None:
    project_root = Path(__file__).resolve().parents[2]
    pdf_path = project_root / "Python Kiosk Demo Price Analyzer" / "uploads" / "Appendix.pdf"
    if not pdf_path.is_file():
        return

    results = analyze_pdf(pdf_path)
    assert results
