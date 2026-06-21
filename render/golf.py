from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import time


def _font(size=8):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


def _theme(title):
    t = title.lower()
    if "masters" in t:
        return (0, 35, 18), (255, 220, 0)
    if "u.s." in t or "us open" in t:
        return (4, 9, 22), (245, 245, 245)
    if "open" in t:
        return (10, 18, 30), (230, 200, 120)
    return (0, 0, 0), (255, 255, 255)


def render_golf(board, settings, output_path):
    title = board.get("title", "GOLF").upper()[:12]
    players = board.get("players", [])

    bg, fg = _theme(title)
    img = Image.new("RGB", (64, 32), bg)
    d = ImageDraw.Draw(img)

    title_font = _font(8)
    row_font = _font(7)

    # title
    bbox = d.textbbox((0, 0), title, font=title_font)
    tw = bbox[2] - bbox[0]
    d.text(((64 - tw) // 2, -1), title, fill=fg, font=title_font)

    # slow page rotation, 4 rows per page, max 4 pages
    rows_per_page = 4
    max_pages = 4
    total_pages = max(1, min(max_pages, (len(players) + rows_per_page - 1) // rows_per_page))
    page = int(time.time() // 12) % total_pages
    start = page * rows_per_page
    rows = players[start:start + rows_per_page]

    row_y_positions = [7, 13, 19, 25]
    for p, y in zip(rows, row_y_positions):
        name = p.get("name", "")[:12]
        thru = str(p.get("thru", "--"))[:4]
        score = str(p.get("score", "E"))[:4]

        d.text((1, y), name, fill=fg, font=row_font)

        sb = d.textbbox((0, 0), score, font=row_font)
        sw = sb[2] - sb[0]
        d.text((64 - sw, y), score, fill=fg, font=row_font)

        

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path)
