
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class MyLinkedList:
    def __init__(self):
        self.head = None

    def get(self, index):
        curr = self.head
        for _ in range(index):
            if not curr:
                return -1
            curr = curr.next
        return curr.val if curr else -1

    def addAtHead(self, val):
        n = Node(val)
        n.next = self.head
        self.head = n

    def addAtTail(self, val):
        n = Node(val)
        if not self.head:
            self.head = n
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = n

    def addAtIndex(self, index, val):
        if index == 0:
            self.addAtHead(val)
            return
        curr = self.head
        for _ in range(index - 1):
            if not curr:
                return
            curr = curr.next
        if not curr:
            return
        n = Node(val)
        n.next = curr.next
        curr.next = n

    def deleteAtIndex(self, index):
        if index == 0:
            if self.head:
                self.head = self.head.next
            return
        curr = self.head
        for _ in range(index - 1):
            if not curr:
                return
            curr = curr.next
        if curr and curr.next:
            curr.next = curr.next.next
