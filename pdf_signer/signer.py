#! /usr/bin/env python3
"""Signer module"""

import os
import tempfile
from PIL import Image
import fitz  # PyMuPDF

# settings file
SETTINGS = "settings.ini"

# default settings
DEFAULTS = {
    "signature": "signature.png",
    "dir_todo": "todo",
    "dir_done": "done",
    "dir_signed": "signed",
    "pages": "all",
    "scale": 20.0,
    "margin_bottom": 2.5,
    "margin_right": 4.0,
    "append_signature": "-signed",
    "signature_to_jpg": False
}

# convert_to_jpeg function
def convert_to_jpeg(sig_path, quality=85):
    """Convert image to JPEG."""
    im = Image.open(sig_path)
    # convert alpha to white background if needed
    if im.mode in ("RGBA", "LA"):
        bg = Image.new("RGB", im.size, (255,255,255))
        bg.paste(im, mask=im.split()[3])
        im = bg
    else:
        im = im.convert("RGB")
    fd, tmp = tempfile.mkstemp(suffix=".jpg")
    os.close(fd)
    im.save(tmp, format="JPEG", quality=quality, optimize=True)
    return tmp

# add_signature function
def add_signature(input_pdf, output_pdf, signature, config):
    """Add signature (image) to PDF document."""
    tmp_jpeg = None
    try:
        sig_for_insert = signature
        if config["signature_to_jpg"]:
            tmp_jpeg = convert_to_jpeg(signature)
            sig_for_insert = tmp_jpeg

        # open signature with PIL to get aspect ratio in pixels
        sig_img = Image.open(sig_for_insert)
        sig_w_px, sig_h_px = sig_img.size
        aspect = sig_h_px / sig_w_px

        doc = fitz.open(input_pdf)
        n = len(doc)
        page_indices = range(n) if config["pages"] == "all" else range(n-1, n)

        for i in page_indices:
            page = doc[i]
            pw = page.rect.width   # points
            ph = page.rect.height

            display_w = pw * (config["scale"]/100.0)   # width in points
            display_h = display_w * aspect

            x1 = pw - config["margin_right"]/2.54*72 # cm -> points
            x0 = x1 - display_w
            y1 = ph - config["margin_bottom"]/2.54*72 # cm -> points
            y0 = y1 - display_h

            rect = fitz.Rect(x0, y0, x1, y1)
            page.insert_image(rect, filename=sig_for_insert, overlay=True)

        # save with some compression flags
        doc.save(output_pdf, deflate=True, garbage=4)
        doc.close()

    finally:
        if tmp_jpeg and os.path.exists(tmp_jpeg):
            os.remove(tmp_jpeg)
