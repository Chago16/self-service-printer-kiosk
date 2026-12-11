import os
import platform
import shutil
import struct
import subprocess
import sys
import tomllib
import zlib
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
PACKAGE_STAGE = DIST / "msix-staging"
PACKAGE_MANIFEST = ROOT / "deploy" / "windows" / "Package.appxmanifest"


def _find_makeappx() -> Path:
    tool = shutil.which("MakeAppx.exe")
    if tool:
        return Path(tool)

    program_files = Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"))
    candidates = sorted(
        (program_files / "Windows Kits" / "10" / "bin").glob("*/x64/MakeAppx.exe")
    )
    if candidates:
        return candidates[-1]
    raise RuntimeError("MakeAppx.exe was not found. Install the Windows 10/11 SDK.")


def _write_png(path: Path, size: int) -> None:
    def chunk(name: bytes, data: bytes) -> bytes:
        checksum = zlib.crc32(name + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + name + data + struct.pack(">I", checksum)

    row = b"\x00" + bytes((36, 91, 128, 255)) * size
    header = struct.pack(">2I5B", size, size, 8, 6, 0, 0, 0)
    image = b"\x89PNG\r\n\x1a\n"
    image += chunk(b"IHDR", header)
    image += chunk(b"IDAT", zlib.compress(row * size))
    image += chunk(b"IEND", b"")
    path.write_bytes(image)


def _package_version() -> str:
    with (ROOT / "pyproject.toml").open("rb") as project_file:
        version = tomllib.load(project_file)["project"]["version"]
    parts = version.split(".")
    if len(parts) != 3 or not all(part.isdigit() for part in parts):
        raise ValueError(f"MSIX requires a three-part numeric version, got {version!r}.")
    return f"{version}.0"


def _package_architecture() -> str:
    if struct.calcsize("P") == 4:
        return "x86"
    machine = platform.machine().lower()
    architectures = {
        "amd64": "x64",
        "x86_64": "x64",
        "arm64": "arm64",
        "aarch64": "arm64",
        "x86": "x86",
        "i386": "x86",
        "i686": "x86",
    }
    try:
        return architectures[machine]
    except KeyError as error:
        raise RuntimeError(f"Unsupported Windows package architecture: {machine}") from error


def _stage_package(executable_directory: Path) -> None:
    if PACKAGE_STAGE.exists():
        shutil.rmtree(PACKAGE_STAGE)
    PACKAGE_STAGE.mkdir(parents=True)

    for source in executable_directory.iterdir():
        destination = PACKAGE_STAGE / source.name
        if source.is_dir():
            shutil.copytree(source, destination)
        else:
            shutil.copy2(source, destination)

    assets = PACKAGE_STAGE / "Assets"
    assets.mkdir()
    _write_png(assets / "StoreLogo.png", 50)
    _write_png(assets / "Square44x44Logo.png", 44)
    _write_png(assets / "Square150x150Logo.png", 150)

    publisher = escape(os.environ.get("KIOSK_MSIX_PUBLISHER", "CN=Self-Service-Printer-Kiosk"))
    manifest = PACKAGE_MANIFEST.read_text(encoding="utf-8")
    manifest = manifest.replace("@@PUBLISHER@@", publisher)
    manifest = manifest.replace("@@VERSION@@", _package_version())
    manifest = manifest.replace("@@ARCHITECTURE@@", _package_architecture())
    (PACKAGE_STAGE / "AppxManifest.xml").write_text(manifest, encoding="utf-8")


def main() -> None:
    DIST.mkdir(exist_ok=True)
    executable_directory = DIST / "Kiosk"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "PyInstaller",
            "--noconfirm",
            "--clean",
            "--noconsole",
            "--onedir",
            "--name",
            "Kiosk",
            "--add-data",
            f"{ROOT / 'app' / 'ui'};app/ui",
            "--collect-submodules",
            "mpremote",
            "--collect-submodules",
            "winrt.windows.devices.bluetooth.rfcomm",
            "--collect-submodules",
            "winrt.windows.networking.sockets",
            "--collect-submodules",
            "winrt.windows.storage.streams",
            "--hidden-import",
            "serial.tools.list_ports",
            "--hidden-import",
            "serial.tools.list_ports_windows",
            "--hidden-import",
            "serial.serialwin32",
            str(ROOT / "app" / "main.py"),
        ],
        cwd=ROOT,
        check=True,
    )
    _stage_package(executable_directory)

    package_path = DIST / "Kiosk.msix"
    subprocess.run(
        [
            str(_find_makeappx()),
            "pack",
            "/d",
            str(PACKAGE_STAGE),
            "/p",
            str(package_path),
            "/o",
        ],
        cwd=ROOT,
        check=True,
    )
    print(f"Created unsigned MSIX: {package_path}")
    print("Sign it with a trusted certificate before installing it on the kiosk.")


if __name__ == "__main__":
    main()
