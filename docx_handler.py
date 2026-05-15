import json
from docx import Document
from documents.base import FileManager

class DocxManager(FileManager):
    
    def load(self, file_path):
        self.file_path = file_path
        self.document = Document(file_path)
        return self.document

    def to_json(self):
        paragraphs = [p.text for p in self.document.paragraphs]
        tables = [[cell.text for cell in row.cells] for table in self.document.tables for row in table.rows]
        return json.dumps({"paragraphs": paragraphs, "tables": tables})
        
        
    def from_json(self, data):
        if isinstance(data, str):
            data = json.loads(data)
        self.document = Document()
        for paragraph_text in data["paragraphs"]:
            self.document.add_paragraph(paragraph_text)
        for table_data in data["tables"]:
            table=self.document.add_table(rows=len(table_data["rows"])+1, cols=len(table_data["headers"]))
            for j, header in enumerate(table_data["headers"]):
                table.cell(0, j).text = header
            for i, row_data in enumerate(table_data["rows"]):
                for j, cell_data in enumerate(row_data):
                    table.cell(i+1, j).text = cell_data

    def save(self, file_path):
        self.file_path = file_path
        try:
            self.document.save(self.file_path)
        except Exception:
            print("failed to save file")