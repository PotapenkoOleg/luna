import uuid


class DocumentBlockView:
    def __init__(self, start, end):
        self.uuid = uuid.uuid4()
        self.start = start
        self.end = end
