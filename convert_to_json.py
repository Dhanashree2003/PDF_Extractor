import json
import os
def convert_tables_to_json(tables, output_path):
    structured = []

    for tbl in tables:
        header = tbl['table'][0]
        rows = tbl['table'][1:]
        structured.append({
            "page": tbl["page"],
            "type": tbl.get("type", "unknown"),
            "headers": header,
            "rows": rows
        })

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(structured, f, indent=4)


