# Weekly Report · Summer Crush '91 Tour Special (MAG_SC91)

Source for the 8-page tour special.

- `build.py` writes `MAG_SC91.html` (8 pages on an 8.75in x 11in canvas, New Japan colors).
- `render.py` renders it with Playwright to `MAG_SC91-canvas.pdf` (run from this folder after changing the paths at the top of each script).
- Cut with pypdf: print copy for MagCloud = odd pages [18,0,630,792], even pages [0,0,612,792]; screen copy = [18,9,612,783].
- Published files: `HTML/MAG_SC91.pdf`, `HTML/MAG_SC91-print.pdf`, `HTML/mag/MAG_SC91_<n>.webp`, `HTML/MAG_SC91.HTM`.
