class DoubleLinkedListNode:
    def __init__(self, data=None):
        self.data = data
        self.prev = None
        self.next = None

    def __str__(self):
        return str(self.data)

    def __repr__(self):
        return f"DoubleLinkedListNode(data={self.data!r})"


class DoubleLinkedListIterator:
    def __init__(self, head, tail):
        self.current = head.next
        self.tail = tail

    def __iter__(self):
        return self

    def __next__(self):
        if self.current == self.tail:
            raise StopIteration
        data = self.current.data
        self.current = self.current.next
        return data


class DoubleLinkedList:
    def __init__(self, node_factory, index_provider):
        self.__node_factory = node_factory
        self.__index_provider = index_provider
        self.__size = 0
        self.__head = DoubleLinkedListNode()  # Sentinel head
        self.__tail = DoubleLinkedListNode()  # Sentinel tail
        self.__head.next = self.__tail
        self.__tail.prev = self.__head

    def is_empty(self):
        return self.__size == 0

    def get_size(self):
        return self.__size

    def push_back(self, content):
        data = self.__node_factory.new(content)
        new_node = DoubleLinkedListNode(data)
        new_node.prev = self.__tail.prev
        new_node.next = self.__tail
        self.__tail.prev.next = new_node
        self.__tail.prev = new_node
        self.__size += 1

    def push_front(self, content):
        data = self.__node_factory.new(content)
        new_node = DoubleLinkedListNode(data)
        new_node.next = self.__head.next
        new_node.prev = self.__head
        self.__head.next.prev = new_node
        self.__head.next = new_node
        self.__size += 1

    def get_first(self):
        if self.is_empty():
            return None
        return self.__head.next.data

    def get_last(self):
        if self.is_empty():
            return None
        return self.__tail.prev.data

    def traverse(self, func):
        current_node = self.__head.next
        index = 1
        while current_node != self.__tail:
            func(index, current_node)
            current_node = current_node.next
            index += 1

    def remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        self.__size -= 1
        return node.prev.next

    def get_by_index(self, index, start_node=None):
        current_node = self.__head.next
        if start_node is not None:
            current_node = start_node
        while current_node != self.__tail:
            if self.__index_provider.get_index(current_node.data) == index:
                return current_node
            current_node = current_node.next
        return None

    def add_node_at(self, index, content):
        current_node = self.get_by_index(index)
        new_node = self.add_node_before(current_node, content)
        return new_node

    def add_node_before(self, node, content):
        data = self.__node_factory.new(content)
        new_node = DoubleLinkedListNode(data)
        current_node = node
        current_node.prev.next = new_node
        new_node.prev = current_node.prev
        new_node.next = current_node
        current_node.prev = new_node
        self.__size += 1
        return new_node

    def add_range(self, start, content):
        start_node = self.get_by_index(start)
        current_node = start_node
        for line in content:
            current_node = self.add_node_before(current_node, line)
            current_node = current_node.next

    def get_range(self, start, end):
        result = []
        current_node = self.get_by_index(start)
        end_node = self.get_by_index(end, current_node)
        while current_node != end_node:
            result.append(current_node.data)
            current_node = current_node.next
        return result

    def delete_range(self, start, end):
        start_node = self.get_by_index(start)
        end_node = self.get_by_index(end, start_node)
        current_node = start_node
        while current_node != end_node:
            current_node = self.remove_node(current_node)

    def __iter__(self):
        return DoubleLinkedListIterator(self.__head, self.__tail)

    def __str__(self):
        if self.is_empty():
            return ""
        result = []
        for line in self:
            result.append(str(line))
        return "\n".join(result)

    def __repr__(self):
        if self.is_empty():
            return "DoubleLinkedList([])"
        result = []
        current = self.__head.next
        while current != self.__tail:
            result.append(repr(current.data))
            current = current.next
        return "DoubleLinkedList([" + " <-> ".join(result) + "])"
