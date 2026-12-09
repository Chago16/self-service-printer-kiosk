import subprocess


subprocess.run(
    [
        "pyinstaller",
        "--noconsole",
        "--name",
        "Kiosk",
        "--add-data",
        "app/ui;app/ui",
        "app/main.py",
    ],
    check=True,
)
