import pdfplumber
import os
from matcher import identify_table_type
from fallback import extract_with_camelot

def extract_tables_from_pdf(pdf_path, html_output_path):
    all_tables = []
    found_any_table = False  # <-- Add this flag to decide if fallback is needed

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            print(f"📄 Processing Page {page_num + 1}")

            # Try default method
            tables = page.extract_tables()

            # Try with custom strategies if nothing found
            if not tables:
                print("⚠️ No tables found with default. Trying layout-based extraction...")
                tables = page.extract_tables({
                    "vertical_strategy": "lines",
                    "horizontal_strategy": "lines",
                    "intersection_tolerance": 5,
                })

            if tables:
                found_any_table = True  # Mark that we found something

            for table_num, table in enumerate(tables):
                table_type = identify_table_type(table)
                print(f"🔹 Found Table {table_num + 1} ({table_type}) with {len(table)} rows")
                all_tables.append({
                    "page": page_num + 1,
                    "table": table,
                    "type": table_type
                })

    # 🛠️ Use fallback if no tables were found at all
    if not found_any_table:
        print("⚠️ No tables found with pdfplumber. Falling back to Camelot...")
        all_tables = extract_with_camelot(pdf_path)

    # ✅ Save one table as HTML for visual verification
    html = "<html><body>"
    for tbl in all_tables:
        html += "<h3>Page {}</h3><table border='1'>".format(tbl['page'])
        for row in tbl['table']:
            html += "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"
        html += "</table><br><br>"
    html += "</body></html>"

    os.makedirs(os.path.dirname(html_output_path), exist_ok=True)
    with open(html_output_path, "w", encoding="utf-8") as f:
        f.write(html)

    return all_tables
