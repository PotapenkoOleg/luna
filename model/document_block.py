from model.document_block_view import DocumentBlockView
from model.document_line import DocumentLine


class DocumentBlock(DocumentBlockView):
    def __init__(self, start=None, end=None):
        super().__init__(start, end)
        self.__lines = []

    def add_lines(self, lines):
        self.__lines = [DocumentLine(line) for line in lines]

    def add_document_lines(self, lines):
        self.__lines = [line for line in lines]

    def __str__(self):
        return '\n'.join(str(line) for line in self.__lines)

    def __repr__(self):
        return f"DocumentBlock(start={self.start!r}, end={self.end!r}, lines={self.__lines!r})"
