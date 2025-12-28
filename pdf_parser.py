import pdfplumber
import os

class PDFParser:
    def __init__(self, password):
        self.password = password

    def parse_statement(self, pdf_path):
        """
        Parses the Cathay Securities statement.
        Identifies '定期定額' (Regular Investment) and '成交紀錄' (Transaction Record).
        """
        results = {
            "regular_investment": [],
            "transactions": []
        }

        with pdfplumber.open(pdf_path, password=self.password) as pdf:
            for page in pdf.pages:
                tables = page.extract_tables()
                text = page.extract_text()
                
                # Logic to identify which table is which based on nearby text or headers
                # This is a placeholder for the actual extraction logic which depends on the PDF layout.
                # In a real scenario, we'd search for keywords like "定期定額" or column headers.
                
                for table in tables:
                    if not table:
                        continue
                    
                    # Example heuristic: check first row for typical headers
                    header = [str(cell).replace("\n", "") for cell in table[0] if cell]
                    
                    if "成交日期" in header and "股數" in header:
                        # Likely transaction records
                        results["transactions"].extend(table[1:])
                    elif "約定扣款日" in header or "定期定額" in text:
                        # Likely regular investment records
                        results["regular_investment"].extend(table[1:])

        return results
