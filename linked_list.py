class Node:

    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:

    def __init__(self, value):
        node = Node(value)
        self.start = node

    def append(self, value):
        current = self.start
        while current.next != None:
            current = current.next
        current.next = Node(value)

    def print_LL(self):
        current = self.start
        while current != None:
            print(current.value, " -> ", end = "")
            current = current.next
        print()

    def insert(self, index, value):
        if index == 0:
            current = Node(value)
            current.next = self.start
            self.start = current
        else:
            position = 1
            current = self.start
            while position < index:
                current = current.next
                position += 1
            insert = Node(value)
            insert.next = current.next
            current.next = insert



ll = LinkedList(300)
ll.append(200)
ll.append(500)
ll.print_LL()
ll.insert(1, 1000)
ll.print_LL()
