class DocumentLine:
    def __init__(self, content):
        self.original_index = None
        self.current_index = None
        self.content = content

    def __str__(self):
        # original_index = "NULL" if self.original_index is None else f"{self.original_index: 4d}"
        # current_index = "NULL" if self.current_index is None else f"{self.current_index:4d}"
        # return f"{original_index} : {current_index} : {self.content}"
        return f"{self.content}"


    def __repr__(self):
        return f"DocumentLine(original_index={self.original_index}, current_index={self.current_index}, content='{self.content}')"
