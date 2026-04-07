class DocumentNodeIndexProvider:
    @staticmethod
    def get_node_original_index(node):
        return node.original_index

    @staticmethod
    def get_node_current_index(node):
        return node.current_index

    @staticmethod
    def get_index(node):
        return node.original_index