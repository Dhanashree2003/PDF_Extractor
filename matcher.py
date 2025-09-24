# matcher.py
import re

FINANCIAL_KEYWORDS = {
    "profit_and_loss": ["profit and loss", "income statement", "statement of operations"],
    "balance_sheet": ["balance sheet", "statement of financial position"],
    "cash_flow": ["cash flow", "statement of cash flows"]
}

def identify_table_type(table):
    flat_table_text = ' '.join(cell for row in table for cell in row if cell)

    for table_type, keywords in FINANCIAL_KEYWORDS.items():
        for keyword in keywords:
            if re.search(rf"\b{keyword}\b", flat_table_text, re.IGNORECASE):
                return table_type
    return "unknown"
