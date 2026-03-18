# PDFLinkExtract

A simple Python script to extract hyperlinks from PDF documents and save them into a CSV format. Built using PyMuPDF (`fitz`).

## Features
- Extracts both the visual text associated with a link and the underlying URL.
- Iterates through all pages in a given PDF document.
- Exports the result to a structured CSV file.

## Requirements
- Python 3
- PyMuPDF

## Usage
1. Install the required dependencies:
   ```bash
   pip install pymupdf
   ```
2. Update the `pdf_file` and `csv_file` variables inside `extract_links.py` with your target file paths.
3. Run the script:
   ```bash
   python extract_links.py
   ```
