"""Render de HTML a PNG con Chrome headless (usado por verify.py y export_exact.py)."""
import subprocess

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def shot(html_path, png_path, w, h, transparent=False):
    args = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--screenshot={png_path}",
            f"--window-size={w},{h}", "--force-device-scale-factor=1"]
    if transparent:
        args.append("--default-background-color=00000000")
    args.append("file:///" + html_path.replace("\\", "/"))
    subprocess.run(args, capture_output=True, timeout=60)
