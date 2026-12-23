class _Node:
    def __init__(self, val: int = 0):
        self.val = val
        self.prev: _Node | None = None
        self.next: _Node | None = None


class MyLinkedList:
    def __init__(self):
        self.head = _Node()
        self.tail = _Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def _node_at(self, index: int) -> _Node:
        if index < self.size // 2:
            curr = self.head.next
            for _ in range(index):
                curr = curr.next
            return curr
        curr = self.tail.prev
        for _ in range(self.size - 1 - index):
            curr = curr.prev
        return curr

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        return self._node_at(index).val

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0:
            index = 0
        if index > self.size:
            return

        if index == self.size:
            succ = self.tail
            pred = self.tail.prev
        else:
            succ = self._node_at(index)
            pred = succ.prev

        node = _Node(val)
        node.prev = pred
        node.next = succ
        pred.next = node
        succ.prev = node
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return

        node = self._node_at(index)
        pred = node.prev
        succ = node.next
        pred.next = succ
        succ.prev = pred
        self.size -= 1