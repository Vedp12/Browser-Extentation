import os
import random
from pathlib import Path


# WALLPAPER_DIR = os.path.join("CODE/static/allwallpaper")
# def wallpaper():
#     file = [f for f in os.listdir(WALLPAPER_DIR) if f.lower().endswith(("jpg","jpeg","png","webp"))]
#     if not file:
#         return "No wallpaper found",404
#     chosen = random.choice(file)
#     print(WALLPAPER_DIR+'/'+chosen)
#     # WALLPAPER_url = url_for("static",filename=f"allwallpaper/chosen")
# wallpaper()

WALLPAPER_DIR = r"/home/ved/Documents/Browser-Extentation/CODE/static/allwallpaper"
# @app.route("/")
def wallpaper():
    file = [f for f in os.listdir(WALLPAPER_DIR) if f.lower().endswith(("jpg","jpeg","png","webp"))]
    if not file:
        return "No wallpaper found",404
    chosen = random.choice(file)
    WALLPAPER_url = f"url_for('static', filename='allwallpaper/12.jpg')"
    return WALLPAPER_url
    # return render_template("index.html",wallpaper=WALLPAPER_url) 

print(wallpaper())
