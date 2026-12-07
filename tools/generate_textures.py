from PIL import Image, ImageDraw
from pathlib import Path

def icon(path, wind):
    im=Image.new("RGBA",(64,64),(0,0,0,0)); d=ImageDraw.Draw(im)
    if wind:
        d.ellipse((9,9,55,55),fill=(25,102,130,255),outline=(5,35,56,255),width=3)
        d.ellipse((15,13,49,47),fill=(76,204,205,255),outline=(204,255,247,255),width=2)
        d.arc((17,15,47,46),205,35,fill=(255,255,255,255),width=4)
        d.rectangle((3,27,11,32),fill=(111,239,230,255)); d.rectangle((53,34,61,39),fill=(111,239,230,255))
    else:
        d.ellipse((8,8,56,56),fill=(235,247,255,255),outline=(88,125,153,255),width=3)
        d.ellipse((15,12,43,39),fill=(255,255,255,255))
        d.rectangle((17,31,23,38),fill=(208,230,245,255)); d.rectangle((36,41,44,46),fill=(208,230,245,255))
    im.save(path)

for folder in ("Resource_Pack/textures/items", "Behavior_Pack"):
    Path(folder).mkdir(parents=True,exist_ok=True)
icon("Resource_Pack/textures/items/rapid_wind_charge.png", True)
icon("Resource_Pack/textures/items/rapid_snowball.png", False)
icon("Resource_Pack/pack_icon.png", False)
icon("Behavior_Pack/pack_icon.png", True)
