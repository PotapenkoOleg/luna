from model.document_line import DocumentLine


class DocumentLineFactory:
    @staticmethod
    def new(content):
        return DocumentLine(content)
