from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path("assets/flags")
OUT.mkdir(parents=True, exist_ok=True)

W, H = 18, 12

def save(abbr, draw_fn):
    img = Image.new("RGB", (W, H), "black")
    d = ImageDraw.Draw(img)
    draw_fn(d)
    img.save(OUT / f"{abbr}.png")

def stripes_h(colors):
    def draw(d):
        stripe_h = H // len(colors)
        y = 0
        for i, c in enumerate(colors):
            y2 = H if i == len(colors) - 1 else y + stripe_h
            d.rectangle([0, y, W, y2], fill=c)
            y = y2
    return draw

def stripes_v(colors):
    def draw(d):
        stripe_w = W // len(colors)
        x = 0
        for i, c in enumerate(colors):
            x2 = W if i == len(colors) - 1 else x + stripe_w
            d.rectangle([x, 0, x2, H], fill=c)
            x = x2
    return draw

# Core World Cup flags
save("IRQ", stripes_h([(206,17,38), (255,255,255), (0,0,0)]))
save("NOR", lambda d: (
    d.rectangle([0,0,W,H], fill=(186,12,47)),
    d.rectangle([5,0,8,H], fill=(255,255,255)),
    d.rectangle([0,4,W,7], fill=(255,255,255)),
    d.rectangle([6,0,7,H], fill=(0,32,91)),
    d.rectangle([0,5,W,6], fill=(0,32,91))
))
save("FRA", stripes_v([(0,35,149), (255,255,255), (237,41,57)]))
save("SEN", stripes_v([(0,133,63), (253,239,66), (227,27,35)]))
save("ARG", stripes_h([(116,172,223), (255,255,255), (116,172,223)]))
save("DZA", lambda d: (
    d.rectangle([0,0,W//2,H], fill=(0,98,51)),
    d.rectangle([W//2,0,W,H], fill=(255,255,255)),
    d.ellipse([7,3,12,8], outline=(210,16,52)),
    d.polygon([(10,3),(11,5),(13,5),(11,6),(12,8),(10,7),(8,8),(9,6),(7,5),(9,5)], fill=(210,16,52))
))
save("USA", lambda d: (
    [d.rectangle([0,y,W,y], fill=(191,10,48)) for y in range(0,H,2)],
    d.rectangle([0,0,7,6], fill=(0,40,104))
))
save("MEX", stripes_v([(0,104,71), (255,255,255), (206,17,38)]))
save("BRA", lambda d: (
    d.rectangle([0,0,W,H], fill=(0,156,59)),
    d.polygon([(W//2,1),(W-2,H//2),(W//2,H-2),(2,H//2)], fill=(255,223,0)),
    d.ellipse([6,3,12,9], fill=(0,39,118))
))
save("JPN", lambda d: (
    d.rectangle([0,0,W,H], fill=(255,255,255)),
    d.ellipse([6,3,12,9], fill=(188,0,45))
))
save("ENG", lambda d: (
    d.rectangle([0,0,W,H], fill=(255,255,255)),
    d.rectangle([7,0,10,H], fill=(200,16,46)),
    d.rectangle([0,4,W,7], fill=(200,16,46))
))
save("ESP", lambda d: (
    d.rectangle([0,0,W,3], fill=(198,11,30)),
    d.rectangle([0,4,W,8], fill=(255,196,0)),
    d.rectangle([0,9,W,H], fill=(198,11,30))
))
save("BEL", stripes_v([(0,0,0), (253,218,37), (239,51,64)]))
save("EGY", stripes_h([(206,17,38), (255,255,255), (0,0,0)]))
save("URU", lambda d: (
    [d.rectangle([0,y,W,y], fill=(255,255,255) if y%2==0 else (0,56,168)) for y in range(H)],
    d.rectangle([0,0,6,5], fill=(255,255,255)),
    d.ellipse([2,1,4,3], fill=(255,205,0))
))
save("KSA", lambda d: d.rectangle([0,0,W,H], fill=(0,108,53)))
save("GER", stripes_h([(0,0,0), (221,0,0), (255,206,0)]))

print(f"Generated flags in {OUT.resolve()}")
