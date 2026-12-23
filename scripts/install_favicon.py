"""Run after dependency installation in the dashboard's dedicated Render build."""

from importlib.util import find_spec
from pathlib import Path
import shutil
import sys

from PIL import Image


def main() -> None:
    # Streamlit serves these files before any browser session runs the app.
    package = find_spec("streamlit")
    if not package or not package.origin:
        raise SystemExit("Streamlit is missing from the dashboard environment.")
    static = Path(package.origin).resolve().parent / "static"
    if sys.prefix == sys.base_prefix or not static.is_relative_to(Path(sys.prefix).resolve()):
        raise SystemExit("Use the dashboard's dedicated virtual environment.")
    if not (static / "favicon.png").is_file() or "favicon.png" not in (
        static / "index.html"
    ).read_text(encoding="utf-8"):
        raise SystemExit("Streamlit's favicon location has changed. Check index.html.")

    source = Path(__file__).resolve().parents[1] / "static" / "favicon.png"
    with Image.open(source) as icon:
        icon.save(static / "favicon.ico", sizes=[(n, n) for n in (16, 32, 48, 64, 128, 256)])
    shutil.copyfile(source, static / "favicon.png")


if __name__ == "__main__":
    main()
