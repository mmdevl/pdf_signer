#! /usr/bin/env python3
# pylint: disable=invalid-name
"""Script to add signature image to PDF document."""

# imports
import os
from pathlib import Path
import argparse
from pdf_signer import utils
from pdf_signer import signer

if __name__ == "__main__":

    # arguments
    ap = argparse.ArgumentParser(
        description="Add a signature to PDF files as configured in */settings.ini",
        epilog="Report bugs to https://github.com/mmdevl/pdf_signer/issues"
    )
    ap.add_argument("-d", "--debug", action="store_true",
        help="Print debug information an do not move precessed files to 'done'")
    args=ap.parse_args()

    # loop throut all candidates
    for d in utils.get_dirs_with_settings(os.path.dirname(__file__), signer.SETTINGS):

        # debug
        if args.debug:
            print("Current directory : " + d)

        # get config
        cfg = utils.get_config(os.path.join(d, signer.SETTINGS), signer.DEFAULTS)

        # get list of PDFs
        dir_todo = Path(os.path.join(d, cfg["dir_todo"]))
        if dir_todo.is_dir():
            pdfs = [p for p in dir_todo.iterdir() if p.is_file() and p.suffix.lower() == ".pdf"]
        else:
            continue
        # debug
        if args.debug:
            print("  - todo dir      : " + cfg["dir_todo"])

        # dir for output
        pdf_out_dir = Path(os.path.join(d, cfg["dir_signed"]))
        if not pdf_out_dir.is_dir():
            os.mkdir(pdf_out_dir)
        # debug
        if args.debug:
            print("  - signed dir    : " + cfg["dir_signed"])

        # dir for done
        pdf_done_dir = Path(os.path.join(d, cfg["dir_done"]))
        if not pdf_done_dir.is_dir():
            os.mkdir(pdf_done_dir)
        # debug
        if args.debug:
            print("  - done dir      : " + cfg["dir_done"])

        # signature
        signature_filename = os.path.join(d, cfg["signature"])

        # debug
        if args.debug:
            print("  - pdf found     : " + str(len(pdfs)))

        for pdf_in in pdfs:
            pdf_in_root, pdf_in_ext = os.path.splitext(os.path.basename(pdf_in))
            pdf_out = os.path.join(pdf_out_dir, pdf_in_root)
            pdf_out += cfg["append_signature"] + pdf_in_ext
            pdf_done = os.path.join(pdf_done_dir, os.path.basename(pdf_in))

            try:
                # debug
                if args.debug:
                    print("    -> adding signature to " + str(pdf_in))
                signer.add_signature(pdf_in, pdf_out, signature_filename, cfg)
                if args.debug:
                    print("    -> result is here      " + str(pdf_out))

                if not args.debug:
                    os.rename(pdf_in, pdf_done)

            # pylint: disable=broad-exception-caught
            except Exception as e:
                print("Error:", e)

        # debug
        if args.debug:
            print()
