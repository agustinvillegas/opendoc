from openpyxl import Workbook, load_workbook
from documents.base import FileManager
import json

class XlsxManager(FileManager):
    def load(self, file_path):
        wb = load_workbook(file_path)
        self.wb = wb
        ws = wb.active
        self.ws = ws
        return wb
    def to_json(self):
        rows = list(self.ws.iter_rows(values_only=True))
        headers = list(rows[0])
        data = [list(row) for row in rows[1:]]
        return json.dumps({"headers": headers, "rows": data})
    
    def from_json(self, data):
        if isinstance(data, str):
            data = json.loads(data)
        wb = Workbook()
        ws =wb.active
        self.wb = wb
        self.ws = ws
        for col, header in enumerate(data["headers"], start=1):
            self.ws.cell(row=1, column=col).value = header

        for row_idx, row in enumerate(data["rows"], start=2):
            for col_idx, value in enumerate(row, start=1):
                self.ws.cell(row=row_idx, column=col_idx).value = value
        
    def save(self, file_path):
        try:
            self.wb.save(file_path)
        except Exception:
            print("failed to save file")