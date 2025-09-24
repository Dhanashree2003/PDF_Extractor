# fallback.py
import camelot

def extract_with_camelot(pdf_path):
    print("🛠️ Using Camelot fallback...")
    tables = camelot.read_pdf(pdf_path, pages='all', flavor='stream')
    extracted = []
    for i, table in enumerate(tables):
        extracted.append({
            "page": table.page,
            "table": table.data,
            "type": "fallback_camelot"
        })
    return extracted
