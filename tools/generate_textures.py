from PIL import Image, ImageDraw
from pathlib import Path

def icon(path, kind):
    im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if kind == "wind":
        d.ellipse((9, 9, 55, 55), fill=(25, 102, 130, 255), outline=(5, 35, 56, 255), width=3)
        d.ellipse((15, 13, 49, 47), fill=(76, 204, 205, 255), outline=(204, 255, 247, 255), width=2)
        d.arc((17, 15, 47, 46), 205, 35, fill=(255, 255, 255, 255), width=4)
        d.rectangle((3, 27, 11, 32), fill=(111, 239, 230, 255))
        d.rectangle((53, 34, 61, 39), fill=(111, 239, 230, 255))
    elif kind == "snow":
        d.ellipse((8, 8, 56, 56), fill=(235, 247, 255, 255), outline=(88, 125, 153, 255), width=3)
        d.ellipse((15, 12, 43, 39), fill=(255, 255, 255, 255))
        d.rectangle((17, 31, 23, 38), fill=(208, 230, 245, 255))
        d.rectangle((36, 41, 44, 46), fill=(208, 230, 245, 255))
    elif kind == "arrow":
        d.line((12, 52, 49, 15), fill=(170, 125, 65, 255), width=6)
        d.polygon([(42, 13), (58, 6), (51, 22)], fill=(185, 190, 198, 255))
        d.polygon([(12, 52), (7, 42), (21, 47)], fill=(80, 150, 210, 255))
    elif kind == "bow":
        d.arc((9, 7, 55, 57), 65, 295, fill=(151, 91, 42, 255), width=7)
        d.line((23, 11, 23, 53), fill=(220, 220, 220, 255), width=2)
        d.line((23, 32, 54, 32), fill=(175, 175, 175, 255), width=3)
        d.polygon([(54, 32), (46, 26), (46, 38)], fill=(190, 195, 205, 255))
    im.save(path)

Path("Resource_Pack/textures/items").mkdir(parents=True, exist_ok=True)
Path("Behavior_Pack").mkdir(parents=True, exist_ok=True)
icon("Resource_Pack/textures/items/rapid_wind_charge.png", "wind")
icon("Resource_Pack/textures/items/rapid_snowball.png", "snow")
icon("Resource_Pack/textures/items/rapid_bow.png", "bow")
icon("Resource_Pack/textures/items/rapid_arrow.png", "arrow")
icon("Resource_Pack/pack_icon.png", "snow")
icon("Behavior_Pack/pack_icon.png", "wind")
