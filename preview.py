"""Lokale 16:9 TV-preview server voor de Google TV screensaver-infographics.

Start met: python preview.py
Opent automatisch je webbrowser op http://127.0.0.1:8765/shell.html?preview=1
"""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import webbrowser

PORT = 8765
INFOGRAPHICS_DIR = Path(__file__).resolve().parent / "infographics"


def main() -> None:
    handler = partial(SimpleHTTPRequestHandler, directory=str(INFOGRAPHICS_DIR))
    server = ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    url = f"http://127.0.0.1:{PORT}/shell.html?preview=1"
    print(f"Infographic TV-preview draait op: {url}")
    print("Toetsen: Links/Rechts = navigeren | Spatie/Enter = pauze | R = opnieuw | H = balk verbergen")
    print("Druk op Ctrl+C om te stoppen.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPreview gestopt.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
