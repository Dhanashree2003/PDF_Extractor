from extract import extract_tables_from_pdf
from convert_to_json import convert_tables_to_json

PDF_PATH = "data/sample1.pdf"
HTML_OUTPUT = "extracted/sample.html"
JSON_OUTPUT = "json/sample.json"

if __name__ == "__main__":
    tables = extract_tables_from_pdf(PDF_PATH, HTML_OUTPUT)
    convert_tables_to_json(tables, JSON_OUTPUT)
    print("✅ Extraction and conversion completed.")
