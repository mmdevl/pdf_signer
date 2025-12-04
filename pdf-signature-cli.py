#!/usr/bin/env python3
# pylint: disable=invalid-name
"""Script to add signature image to PDF document."""

import os
import argparse
from pdf_signer import signer

if __name__ == "__main__":

    # arguments
    ap = argparse.ArgumentParser(
        description="Add a signature to a PDF file",
        epilog="Report bugs to https://github.com/mmdevl/pdf_signer/issues"
    )
    ap.add_argument("input_pdf",
        help="mandatory file <input>.pdf with 1 or more PDF pages")
    ap.add_argument("signature_image", nargs="?", default=signer.DEFAULTS['signature'],
        help="optional signature image (default " + signer.DEFAULTS['signature'] + ")")
    ap.add_argument("output_pdf", nargs="?",
        help="optional output PDF (default <input>" + signer.DEFAULTS['append_signature'] + ".pdf)")
    ap.add_argument("-s", "--scale", type=float, default=signer.DEFAULTS['scale'],
        # pylint: disable=line-too-long
        help="signature width as percent of page width (default " + str(signer.DEFAULTS['scale']) + ")")
    ap.add_argument("-mb", "--margin-bottom", type=float, default=signer.DEFAULTS['margin_bottom'],
        help="margin from bottom in cm (default " + str(signer.DEFAULTS['margin_bottom']) + ")")
    ap.add_argument("-mr", "--margin-right", type=float, default=signer.DEFAULTS['margin_right'],
        help="margin from right in cm (default " + str(signer.DEFAULTS['margin_right']) + ")")
    ap.add_argument("-p", "--pages", choices=["all","last"], default=signer.DEFAULTS['pages'],
        help="apply to all pages or only last (default " + signer.DEFAULTS['pages'] + ")")
    ap.add_argument("--jpeg", action="store_true",
        help="convert signature to JPG before embedding (default no)")
    args = ap.parse_args()

    # default output: <input>-signed.pdf
    if args.output_pdf is None:
        base, ext = os.path.splitext(args.input_pdf)
        append = signer.DEFAULTS['append_signature']
        args.output_pdf = f"{base}{append}{ext}"

    # build config dictionary
    cfg = signer.DEFAULTS.copy()
    cfg['signature'] = args.signature_image
    cfg['pages'] = args.pages
    cfg['scale'] = args.scale
    cfg['margin_bottom'] = args.margin_bottom
    cfg['margin_right'] = args.margin_right
    cfg['signature_to_jpg'] = args.jpeg

    # sign
    signer.add_signature(args.input_pdf, args.output_pdf, args.signature_image, cfg)
