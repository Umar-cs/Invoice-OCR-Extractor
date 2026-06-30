# Invoice OCR Extractor

A Streamlit app focused on extracting invoice data from PDF documents.

This project is tailored for invoice parsing workflows. It reads uploaded invoice PDFs, extracts fields such as invoice date, invoice number, subtotal, tax, balance due, and also attempts to detect IBAN-style banking details from the document text.

## Why this project?

Invoice processing is one of the most common document-automation use cases. This project shows how to build a practical invoice data extractor with a simple web UI and rule-based field detection, without needing a full enterprise OCR pipeline.

## Features

- Upload invoice PDFs through Streamlit
- Extract invoice date, subtotal, tax, invoice number, and balance due
- Detect IBAN-like values from the document
- Extract tables from invoices using Tabula
- Show structured invoice data directly in the interface

## Tech Stack

- Python
- Streamlit
- PyMuPDF (`fitz`)
- Tabula
- Pandas
- Regular expressions

## How It Works

1. The user uploads an invoice PDF.
2. The app reads the first-page text and token positions with PyMuPDF.
3. It searches for known invoice labels and nearby values.
4. It runs a regular-expression pass to detect IBAN-style text.
5. It extracts tabular data from the PDF and displays it in the UI.

## Installation

### Prerequisites

- Python 3.10+
- Java installed for Tabula

### Setup

```bash
pip install -r requirements.txt
streamlit run ocr.py
```

## Example Use Cases

- Automate invoice review
- Extract payment and billing fields from supplier documents
- Prototype finance-document parsing
- Build a starting point for AP automation tools

## Project Description for GitHub

Use this as the short repository description:

**Extract invoice fields and tables from PDF files using Streamlit, PyMuPDF, regex, and Tabula.**

## Future Improvements

- Support more invoice layouts
- Add OCR for scanned image-based invoices
- Export results to JSON, CSV, or accounting systems
- Add confidence scores for extracted fields
- Improve validation for totals and banking details

## License

Add your preferred license before publishing if you want others to reuse the project.
