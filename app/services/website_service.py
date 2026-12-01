from urllib.parse import urlparse
import os
import uuid
import qrcode
from flask import current_app


def normalize_url(raw):

    raw = raw.strip()

    if not raw.startswith(("http://", "https://")):
        raw = "https://" + raw

    parsed = urlparse(raw)

    if not parsed.hostname:
        raise ValueError("Invalid website URL")

    if parsed.scheme not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs are allowed")

    return raw


def site_label(url):

    hostname = urlparse(url).hostname or ""

    return hostname.removeprefix("www.").split(".")[0].capitalize()


def extract_logo(url):

    hostname = urlparse(url).hostname

    return f"https://www.google.com/s2/favicons" f"?domain={hostname}&sz=128"


def generate_qr_image(data):

    qr_dir = os.path.join(current_app.static_folder, "image")

    os.makedirs(qr_dir, exist_ok=True)

    filename = f"qr_{uuid.uuid4().hex}.png"

    filepath = os.path.join(qr_dir, filename)

    image = qrcode.make(data)
    image.save(filepath)

    return f"image/{filename}"
