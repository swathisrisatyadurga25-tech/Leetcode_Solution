
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = None

    def get(self, index: int) -> int:
        if index < 0:
            return -1

        temp = self.head
        for i in range(index):
            if temp is None:
                return -1
            temp = temp.next

        if temp is None:
            return -1
        return temp.data

    def addAtHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node

    def addAtTail(self, val: int) -> None:
        new_node = Node(val)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0:
            return

        if index == 0:
            self.addAtHead(val)
            return

        temp = self.head

        for i in range(index - 1):
            if temp is None:
                return
            temp = temp.next

        if temp is None:
            return

        new_node = Node(val)
        new_node.next = temp.next
        temp.next = new_node

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or self.head is None:
            return

        if index == 0:
            self.head = self.head.next
            return

        temp = self.head

        for i in range(index - 1):
            if temp is None:
                return
            temp = temp.next

        if temp is None or temp.next is None:
            return

        temp.next = temp.next.next
