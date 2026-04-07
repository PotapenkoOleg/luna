from model.document_block import DocumentBlock
from model.document_block_view import DocumentBlockView
from model.document_line_factory import DocumentLineFactory
from model.document_node_index_provider import DocumentNodeIndexProvider
from model.linked_list import DoubleLinkedList


class Document:

    def __init__(self):
        self.__file_path = None
        self.__document = DoubleLinkedList(DocumentLineFactory, DocumentNodeIndexProvider)
        self.__block_views = dict()
        self.__document_changes = []

    def load_from_file(self, file_path):
        self.__file_path = file_path
        try:
            with open(self.__file_path, 'r', encoding='utf-8') as file:
                for line in file:
                    self.__document.push_back(line.rstrip('\n'))
            self.update_original_index()
            self.update_current_index()
        except FileNotFoundError:
            print(f"File not found: {self.__file_path}")
        except Exception as e:
            print(f"Error loading file: {e}")

    def update_original_index(self):
        self.__document.traverse(lambda index, node: setattr(node.data, 'original_index', index))

    def update_current_index(self):
        self.__document.traverse(lambda index, node: setattr(node.data, 'current_index', index))

    def add_block_view(self, start, end):
        block = DocumentBlockView(start, end)
        self.__block_views[block.uuid] = block
        return block.uuid

    def add_block(self, start, new_lines, update_index=True):
        block = DocumentBlock(start, start + len(new_lines))
        block.add_lines(new_lines)
        self.__block_views[block.uuid] = block
        self.__document.add_range(start, new_lines)
        if update_index:
            self.update_current_index()
        return block.uuid

    def get_block_by_uuid(self, uuid):
        if uuid not in self.__block_views:
            return None
        block_view = self.__block_views.pop(uuid)
        return self.get_block_by_range(block_view.start, block_view.end)

    def get_block_by_range(self, start, end):
        lines = self.__document.get_range(start, end)
        document_block = DocumentBlock()
        document_block.add_document_lines(lines)
        return document_block

    def remove_block_by_uuid(self, uuid):
        if uuid not in self.__block_views:
            return
        block_view = self.__block_views.pop(uuid)
        self.remove_block_by_range(block_view.start, block_view.end)

    def remove_block_by_range(self, start, end, update_index=True):
        self.__document.delete_range(start, end)
        if update_index:
            self.update_current_index()

    def replace_block_by_uuid(self, uuid, new_lines):
        if uuid not in self.__block_views:
            return
        block_view = self.__block_views.pop(uuid)
        self.replace_block(block_view.start, block_view.end, new_lines)

    def replace_block(self, start, end, new_lines):
        self.remove_block_by_range(start, end, update_index=False)
        self.add_block(end, new_lines, update_index=False)
        self.update_current_index()

    def __str__(self):
        return str(self.__document)

    def __repr__(self):
        return f"Document(file_path={self.__file_path!r}, lines={self.__document.get_size()})"
