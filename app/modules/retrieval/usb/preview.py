
import base64
import os
import shutil
import subprocess
import tempfile
from collections import OrderedDict
from pathlib import Path

import pymupdf as fitz

from app.modules.retrieval.usb.service import USBRetrievalService

PREVIEWABLE_EXTENSIONS = frozenset({".doc", ".docx", ".pdf"})
PREVIEW_DPI = 96
MAX_CACHED_PREVIEW_PAGES = 8


class DocumentPreviewError(ValueError):
    pass


class PDFPreviewSession:
    def __init__(
        self,
        pdf_path: Path,
        temporary_directory: tempfile.TemporaryDirectory[str] | None = None,
    ) -> None:
        self.pdf_path = Path(pdf_path)
        try:
            self.document = fitz.open(str(self.pdf_path))
        except (fitz.FileDataError, OSError, RuntimeError, ValueError) as error:
            raise DocumentPreviewError(f"Could not open document preview: {error}") from error

        if self.document.needs_pass:
            self.document.close()
            raise DocumentPreviewError("Password-protected documents cannot be previewed.")
        if self.document.page_count == 0:
            self.document.close()
            raise DocumentPreviewError("This document contains no pages.")

        self.temporary_directory = temporary_directory
        self._rendered_pages: OrderedDict[int, str] = OrderedDict()

    @property
    def page_count(self) -> int:
        return self.document.page_count

    def render_page(self, page_index: int) -> str:
        if not 0 <= page_index < self.page_count:
            raise IndexError("Preview page is out of range.")

        cached_image = self._rendered_pages.get(page_index)
        if cached_image is not None:
            self._rendered_pages.move_to_end(page_index)
            return cached_image

        try:
            page = self.document.load_page(page_index)
            pixmap = page.get_pixmap(
                matrix=fitz.Matrix(PREVIEW_DPI / 72, PREVIEW_DPI / 72),
                colorspace=fitz.csRGB,
                alpha=False,
            )
            image = base64.b64encode(pixmap.tobytes("png")).decode("ascii")
        except (RuntimeError, ValueError) as error:
            raise DocumentPreviewError(f"Could not render page {page_index + 1}: {error}") from error

        self._rendered_pages[page_index] = image
        if len(self._rendered_pages) > MAX_CACHED_PREVIEW_PAGES:
            self._rendered_pages.popitem(last=False)
        return image

    def close(self) -> None:
        self.document.close()
        self._rendered_pages.clear()
        if self.temporary_directory is not None:
            self.temporary_directory.cleanup()
            self.temporary_directory = None


class USBDocumentPreviewService:
    def __init__(
        self,
        usb: USBRetrievalService,
        max_document_bytes: int,
    ) -> None:
        self.usb = usb
        self.max_document_bytes = max_document_bytes

    def open(self, path: Path) -> PDFPreviewSession:
        document = self.usb.validate_document(path)
        if document.suffix.lower() not in PREVIEWABLE_EXTENSIONS:
            raise DocumentPreviewError("Preview is available for PDF, DOC, and DOCX files.")
        if document.stat().st_size > self.max_document_bytes:
            raise DocumentPreviewError("This document is too large to preview.")

        temporary_directory = None
        pdf_path = document
        if document.suffix.lower() in {".doc", ".docx"}:
            temporary_directory = tempfile.TemporaryDirectory(prefix="kiosk-preview-")
            pdf_path = Path(temporary_directory.name) / f"{document.stem}.pdf"
            try:
                self._convert_to_pdf(document, pdf_path)
            except (OSError, DocumentPreviewError) as error:
                temporary_directory.cleanup()
                raise DocumentPreviewError(str(error)) from error

        try:
            return PDFPreviewSession(pdf_path, temporary_directory)
        except DocumentPreviewError:
            if temporary_directory is not None:
                temporary_directory.cleanup()
            raise

    def open_many(self, paths: list[Path]) -> PDFPreviewSession:
        if len(paths) < 2:
            raise DocumentPreviewError(
                "Select at least two documents to combine."
            )

        temporary_directory = tempfile.TemporaryDirectory(
            prefix="kiosk-batch-"
        )

        merged_path = (
            Path(temporary_directory.name)
            / f"selected-documents-{len(paths)}.pdf"
        )

        merged_document = fitz.open()

        try:
            for path in paths:
                session = self.open(Path(path))

                try:
                    merged_document.insert_pdf(session.document)
                finally:
                    session.close()

            if merged_document.page_count == 0:
                raise DocumentPreviewError(
                    "The selected documents contain no pages."
                )

            merged_document.save(
                str(merged_path),
                garbage=4,
                deflate=True,
            )

        except Exception:
            merged_document.close()
            temporary_directory.cleanup()
            raise

        merged_document.close()

        try:
            return PDFPreviewSession(
                merged_path,
                temporary_directory,
            )
        except Exception:
            temporary_directory.cleanup()
            raise

    def _convert_to_pdf(self, source: Path, destination: Path) -> None:
        libreoffice = self._find_libreoffice()
        word = self._find_word()
        errors = []

        if libreoffice is not None:
            try:
                self._convert_with_libreoffice(libreoffice, source, destination)
                return
            except DocumentPreviewError as error:
                errors.append(str(error))

        if word is not None:
            try:
                self._convert_with_word(source, destination)
                return
            except DocumentPreviewError as error:
                errors.append(str(error))

        if errors:
            raise DocumentPreviewError("Could not convert this document: " + "; ".join(errors))
        raise DocumentPreviewError(
            "Previewing DOC and DOCX files requires LibreOffice or Microsoft Word."
        )

    def _convert_with_libreoffice(
        self,
        executable: Path,
        source: Path,
        destination: Path,
    ) -> None:
        profile = destination.parent / "libreoffice-profile"
        try:
            result = subprocess.run(
                [
                    str(executable),
                    f"-env:UserInstallation={profile.as_uri()}",
                    "--headless",
                    "--convert-to",
                    "pdf",
                    "--outdir",
                    str(destination.parent),
                    str(source),
                ],
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            raise DocumentPreviewError(f"LibreOffice conversion failed: {error}") from error
        self._check_conversion_result(result, destination, "LibreOffice")

    def _convert_with_word(self, source: Path, destination: Path) -> None:
        powershell = self._find_powershell()
        if powershell is None:
            raise DocumentPreviewError("PowerShell is required to convert DOC/DOCX with Word.")

        script = (
            "$ErrorActionPreference = 'Stop'; "
            "$word = $null; $document = $null; "
            "try { "
            "$word = New-Object -ComObject Word.Application; "
            "$word.Visible = $false; $word.DisplayAlerts = 0; "
            "$word.AutomationSecurity = 3; $word.Options.UpdateLinksAtOpen = $false; "
            "$document = $word.Documents.Open($env:KIOSK_PREVIEW_SOURCE, $false, $true); "
            "$document.ExportAsFixedFormat($env:KIOSK_PREVIEW_OUTPUT, 17); "
            "} finally { "
            "if ($null -ne $document) { $document.Close(0) }; "
            "if ($null -ne $word) { $word.Quit() }; "
            "}"
        )
        environment = os.environ.copy()
        environment["KIOSK_PREVIEW_SOURCE"] = str(source)
        environment["KIOSK_PREVIEW_OUTPUT"] = str(destination)
        try:
            result = subprocess.run(
                [str(powershell), "-NoProfile", "-NonInteractive", "-Command", script],
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
                env=environment,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            raise DocumentPreviewError(f"Microsoft Word conversion failed: {error}") from error
        self._check_conversion_result(result, destination, "Microsoft Word")

    @staticmethod
    def _check_conversion_result(
        result: subprocess.CompletedProcess[str],
        destination: Path,
        converter: str,
    ) -> None:
        if result.returncode != 0 or not destination.is_file():
            detail = result.stderr.strip() or result.stdout.strip()
            if not detail:
                detail = "The converter did not create a PDF."
            raise DocumentPreviewError(f"{converter} conversion failed: {detail}")

    @staticmethod
    def _find_libreoffice() -> Path | None:
        for command in ("soffice", "soffice.exe"):
            executable = shutil.which(command)
            if executable is not None:
                return Path(executable)

        for root in (
            os.environ.get("PROGRAMFILES"),
            os.environ.get("PROGRAMFILES(X86)"),
            os.environ.get("LOCALAPPDATA"),
        ):
            if root is None:
                continue
            candidates = (
                Path(root) / "LibreOffice" / "program" / "soffice.exe",
                Path(root) / "Programs" / "LibreOffice" / "program" / "soffice.exe",
            )
            for candidate in candidates:
                if candidate.is_file():
                    return candidate
        return None

    @staticmethod
    def _find_word() -> Path | None:
        executable = shutil.which("WINWORD.EXE") or shutil.which("winword")
        if executable is not None:
            return Path(executable)

        office_versions = ("Office16", "Office15", "Office14")
        for root in (
            os.environ.get("PROGRAMFILES"),
            os.environ.get("PROGRAMFILES(X86)"),
        ):
            if root is None:
                continue
            for version in office_versions:
                candidates = (
                    Path(root) / "Microsoft Office" / "root" / version / "WINWORD.EXE",
                    Path(root) / "Microsoft Office" / version / "WINWORD.EXE",
                )
                for candidate in candidates:
                    if candidate.is_file():
                        return candidate
        return None

    @staticmethod
    def _find_powershell() -> Path | None:
        executable = shutil.which("powershell.exe") or shutil.which("powershell")
        if executable is not None:
            return Path(executable)
        system_root = os.environ.get("SystemRoot")
        if system_root is not None:
            candidate = Path(system_root) / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"
            if candidate.is_file():
                return candidate
        return None
