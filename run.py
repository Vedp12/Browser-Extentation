from flask import Flask, redirect, render_template, request, url_for, jsonify
import os
import re
import time
from urllib.parse import urljoin, urlparse,parse_qsl, urlencode, urlparse, urlunparse
from flask_moment import Moment
import qrcode
import requests
import tldextract
from bs4 import BeautifulSoup
import flask_sqlalchemy
from templates.models import db, URLmodal, NOTEmodal
from datetime import datetime
import random
from pathlib import Path
# from urllib.parse import , urlunparse

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(BASE_DIR, "data.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/debug/routes")
def debug_routes():
    return "<br>".join(str(rule) for rule in app.url_map.iter_rules())


def normalize_url(raw):
    raw = raw.strip()
    if not raw.startswith(("http://", "https://")):
        raw = "https://" + raw
    return raw


def site_label(url):
    name = tldextract.extract(url).domain
    return (name or urlparse(url).netloc)[:200]


def extract_logo(url):
    parsed = urlparse(url)
    if not parsed.netloc:
        return None

    fallback = f"https://www.google.com/s2/favicons?domain={parsed.netloc}&sz=128"
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        resp = requests.get(url, headers=headers, timeout=5)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        tag = soup.find("link", rel=re.compile(r"icon", re.I)) or soup.find(
            "meta", property="og:image"
        )
        if tag:
            href = tag.get("href") or tag.get("content")
            if href:
                return urljoin(resp.url, href)
    except Exception:
        # Network or parsing failure: fall back to the Google favicon service.
        pass
    return fallback


WALLPAPER_DIR = os.path.join(app.root_path, "static", "allwallpaper")

ALLOWED_WALLPAPER_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def get_wallpaper_files():
    if not os.path.isdir(WALLPAPER_DIR):
        return []

    return [
        filename
        for filename in os.listdir(WALLPAPER_DIR)
        if os.path.isfile(os.path.join(WALLPAPER_DIR, filename))
        and os.path.splitext(filename)[1].lower() in ALLOWED_WALLPAPER_EXTENSIONS
    ]


TRACKING_PARAMS = {
    "fbclid",
    "gclid",
    "dclid",
    "msclkid",
    "igshid",
    "si",
    "mc_cid",
    "mc_eid",
    "ref",
    "ref_src",
    "ref_url",
    "yclid",
    "_hsenc",
    "_hsmi",
}

# Prefixes for groups of tracking parameters (e.g., utm_source, utm_medium)
TRACKING_PREFIXES = ("utm_", "vero_", "wickedid", "oly_")


def clean_url(raw_url: str) -> str:
    # Ensure scheme exists so urlparse works properly
    if not raw_url.startswith(("http://", "https://")):
        raw_url = "https://" + raw_url

    parsed = urlparse(raw_url)
    query_params = parse_qsl(parsed.query, keep_blank_values=True)

    # Filter out tracking parameters while keeping functional ones (like ?v= or ?q=)
    cleaned_params = [
        (k, v)
        for k, v in query_params
        if k.lower() not in TRACKING_PARAMS
        and not k.lower().startswith(TRACKING_PREFIXES)
    ]

    # Rebuild the URL
    new_query = urlencode(cleaned_params)
    cleaned_parsed = parsed._replace(query=new_query)
    return urlunparse(cleaned_parsed)

@app.route("/", methods=["GET", "POST"])
def index():
    qr_code_url = None
    cleaned = None
    if request.method == "GET":
        form_type = request.form.get("form_type")

    elif request.method == "POST":
        form_type = request.form.get("form_type")

        # * Generate QR ----------------------------------------------------------------------- -->

        if form_type == "generate_qr":
            data = request.form.get("data", "").strip()
            if data:
                qr_dir = os.path.join(app.static_folder, "image")
                os.makedirs(qr_dir, exist_ok=True)
                qrcode.make(data).save(os.path.join(qr_dir, "qr_code.png"))
                # Timestamp busts the browser cache so a new QR shows immediately.
                qr_code_url = url_for(
                    "static", filename="image/qr_code.png", v=int(time.time())
                )

        # * ADD SITE----------------------------------------------------------------------- -->
        elif form_type == "add_site":
            raw = request.form.get("site_url", "").strip()
            if raw:
                url = normalize_url(raw)
                db.session.add(
                    URLmodal(
                        site_url=raw,
                        site_name=site_label(url),
                        logo_url=extract_logo(url),
                    )
                )
                db.session.commit()
            return redirect(url_for("index"))

        # * Notes ----------------------------------------------------------------------- -->

        elif form_type == "take_notes":
            DateTime = datetime.now()
            title = request.form.get("note_title", "").strip()
            content = request.form.get("note_content", "").strip()
            if title and content:
                db.session.add(
                    NOTEmodal(
                        note_title=title, note_content=content, created_at=DateTime
                    )
                )
                db.session.commit()
            return redirect(url_for("index"))
        
        # * Url shortner result ----------------------------------------------------------------------- -->
        elif form_type == "url_shortner":
            
            raw_url = request.form.get("tracker_Url_text", "").strip()
            if raw_url:
                    cleaned = clean_url(raw_url)
        
        # * Browser search result ----------------------------------------------------------------------- -->
        elif form_type == "browser_search_result":
            # browser_search = request.form.get("browser_search")
            provider = request.form.get("provider")
            raw_search = request.form.get("browser_search").replace(' ','+')
            if provider == "Google":
                url = f"https://www.google.com/search?q={raw_search}"
                return redirect( url)
            elif provider == "DuckDuckGo":
                url = f"https://duckduckgo.com/?q={raw_search}"
                return redirect(url)
            elif provider == "Perplexity":
                url = f"https://www.perplexity.ai?q={raw_search}"
                return redirect(url)


    return render_template(
        "index.html",
        url_reads=URLmodal.query.all(),
        notes_modals=NOTEmodal.query.all(),
        qr_code=qr_code_url,
        cleaned=cleaned, 
        edit_note=None,
        edit_site=None,
    )


@app.route("/api/wallpaper")
def random_wallpaper():
    files = get_wallpaper_files()

    if not files:
        return jsonify({"wallpaper_url": None}), 404

    chosen = random.choice(files)

    wallpaper_url = url_for("static", filename=f"allwallpaper/{chosen}")

    return jsonify({"wallpaper_url": wallpaper_url})


@app.route("/notes/<int:id>/edit", methods=["GET"])
def edit_notes(id):
    note = db.get_or_404(NOTEmodal, id)
    return render_template(
        "index.html",
        # url_reads=URLmodal.query.all(),
        notes_modals=NOTEmodal.query.all(),
        edit_note=note,
        qr_code=None,
    )


@app.route("/notes/<int:id>/update", methods=["POST"])
def update_notes(id):
    note = db.get_or_404(NOTEmodal, id)
    title = request.form.get("note_title", "").strip()
    content = request.form.get("note_content", "").strip()

    if title and content:
        note.note_title = title
        note.note_content = content
        db.session.commit()
    return redirect(url_for("index"))


@app.route("/notes/<int:id>/delete", methods=["DELETE"])
def delete_notes(id):
    note = db.get_or_404(NOTEmodal, id)
    db.session.delete(note)
    db.session.commit()
    return redirect(url_for("index"))


# ! site url CRUDS
@app.route("/site_url/<int:id>/edit", methods=["GET"])
def edit_site_url(id):
    site = db.get_or_404(URLmodal, id)
    return render_template(
        "index.html",
        url_reads=URLmodal.query.all(),
        notes_modals=NOTEmodal.query.all(),
        cleaned=cleaned,
        edit_site=site,
        edit_note=note,
        qr_code=None,
    )


@app.route("/site_url/<int:id>/update", methods=["POST"])
def update_site_url(id):
    site = db.get_or_404(URLmodal, id)
    site_url = request.form.get("site_url")
    site_name = (site_label(url),)
    logo_url = (extract_logo(url),)
    db.session.commit()
    return redirect(url_for("index"))


@app.route("/site_url/<int:id>/delete", methods=["POST"])
def delete_site_url(id):
    site = db.get_or_404(URLmodal, id)
    db.session.delete(site)
    db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=9000)
