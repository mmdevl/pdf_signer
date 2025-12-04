# pdf-signature

[TOC]

This is a small, fully configurable script that adds (an image of) a signature to PDF files without compromising the quality of the original files. It is very useful if you need to sign hundreds of one- or multi-page files.

There are 2 scripts, one to be used from command line (`pdf-signature-cli.py`) and one to be used with configurations files and can be executed without a terminal (`pdf-signature.py`).

## Installation

### Linux and macOS

Clone the repository or download it as archive (e.g. ZIP file) and unpack it, then execute these commands:

```bash
cd path/to/pdf-signature
python -m venv venv
./venv/bin/python -m pip install --upgrade pip
./venv/bin/pip install -r requirements.txt
```

### Windows 11

First install these prerequisites:

- [Python 3.14](https://www.python.org/downloads/)
- [Microsoft C++ Build Tools](ttps://visualstudio.microsoft.com/visual-cpp-build-tools/)
- [UPX](https://github.com/upx/upx/releases) (optional, but recommended), also extend the PATH permanently:
  
  ```bash
  setx PATH "%PATH%;C:\Tools\upx"
  ```

Then clone the repository or download it as archive (e.g. ZIP file) and unpack it. Finally execute these commands:

```bash
cd path\to\pdf-signature
python -m venv venv
.\venv\Scripts\python -m pip install --upgrade pip
.\venv\Scripts\pip install -r requirements.txt
```

## Usage

### pdf-signature-cli.py

```bash
# Linux and macOS
./venv/bin/python pdf-signature-cli.py -h
# Windows
.\venv\Scripts\python pdf-signature-cli.py -h

usage: pdf-signature-cli.py [-h] [-s SCALE] [-mb MARGIN_BOTTOM] [-mr MARGIN_RIGHT]
  [-p {all,last}] [--jpeg] input_pdf [signature_image] [output_pdf]

Add a signature to a PDF file

positional arguments:
  input_pdf             mandatory file <input>.pdf with one or more PDF pages
  signature_image       optional signature image (default signature.png)
  output_pdf            optional output PDF (default <input>-signed.pdf)

options:
  -h, --help            show this help message and exit
  -s SCALE, --scale SCALE
                        signature width as percent of page width (default 20.0)
  -mb MARGIN_BOTTOM, --margin-bottom MARGIN_BOTTOM
                        margin from bottom in cm (default 2.5)
  -mr MARGIN_RIGHT, --margin-right MARGIN_RIGHT
                        margin from right in cm (default 4.0)
  -p {all,last}, --pages {all,last}
                        apply to all pages or only last (default all)
  --jpeg                convert signature to JPG before embedding (default no)

Report bugs to https://github.com/mmdevl/pdf_signer/issues
```

### pdf-signature.py

Suppose that you have these files:

```bash
# if the script is here:
/path/to/pdf_signer/pdf-signature.py
# place setting and signarure here:
/path/to/pdf_signer/files-to-sign-with-signature-1/todo/settings.ini
/path/to/pdf_signer/files-to-sign-with-signature-1/todo/signature.png
# and PDFs to be signed here
/path/to/pdf_signer/files-to-sign-with-signature-1/todo/doc1.pdf
/path/to/pdf_signer/files-to-sign-with-signature-1/todo/doc2.pdf
# same for signature 2, 3, 4, ...
/path/to/pdf_signer/files-to-sign-with-signature-2/...
/path/to/pdf_signer/files-to-sign-with-signature-3/...
/path/to/pdf_signer/files-to-sign-with-signature-4/...
```

Then, wenn you execute the script:

```bash
/path/to/pdf_signer/pdf-signature.py
```

You'll get this result:

```bash
# the "todo" directory is empty
/path/to/pdf_signer/files-to-sign-with-signature-1/todo/
# the "signed" PDFs are here
/path/to/pdf_signer/files-to-sign-with-signature-1/signed/doc1-signed.pdf
/path/to/pdf_signer/files-to-sign-with-signature-1/signed/doc2-signed.pdf
# and the original PDFs here:
/path/to/pdf_signer/files-to-sign-with-signature-1/done/doc1.pdf
/path/to/pdf_signer/files-to-sign-with-signature-1/done/doc2.pdf
```

## Windows standalone

To create a single binary for Windows, install PyInstaller and create the executable as follow:

```bash
.\venv\Scripts\pip.exe install pyinstaller
.\venv\Scripts\pyinstaller --onefile --icon=assets\icon.ico pdf-signature.py
```
