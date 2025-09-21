import pdfplumber
import os

def extract_tables_from_pdf(pdf_path, html_output_path):
    all_tables = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            print(f"📄 Processing Page {page_num + 1}")
            tables = page.extract_tables()

            for table_num, table in enumerate(tables):
                print(f"🔹 Found Table {table_num + 1} with {len(table)} rows")
                all_tables.append({
                    "page": page_num + 1,
                    "table": table
                })

    # Save one table as HTML for visual verification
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
