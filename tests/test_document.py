import unittest

from model.document import Document


class TestDocumentLoadFromFile(unittest.TestCase):

    def setUp(self):
        self.document = Document()

    def test_load_from_file_valid_file(self):
        self.document.load_from_file("data/test.sql")
        # block_uuid = self.document.add_block_view(1, 5)
        # block = self.document.get_block_by_uuid(block_uuid)
        # print(block)
        # print("-" * 80)
        # self.document.remove_block_by_uuid(block_uuid)
        #self.document.add_block(5, ["TEST","Test 2"])
        self.document.replace_block(2, 3, ["REPLACED", "LINE"])

        doc_str = str(self.document)
        print(doc_str)


if __name__ == "__main__":
    unittest.main()
