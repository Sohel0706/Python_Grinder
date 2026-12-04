class Node:
    """A single node of a singly Linked List."""
    def __init__(self, data=None, next_node=None):
        self.data = data
        self.next = next_node

class LinkedList:
    """A Linked List class with a single head node."""
    def __init__(self):
        self.head = None

    def insert(self, data):
        """Insert a new node at the beginning of the list."""
        new_node = Node(data, self.head)
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data, None)
        current = self.head
        while current.next != None:
            current = current.next
        current.next = new_node

    def display(self):
        """Traverse the list and print the data of each node."""
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def reverse(self):
        prev = None
        current = self.head
        while current != None:
            next = current.next
            current.next = prev
            prev = current
            current = next
        self.head = prev
            

l = LinkedList()
l.insert(5)
l.insert(4)
l.insert(3)
l.insert(2)
l.insert(1)
l.insert_at_end(6)
l.insert_at_end(7)

l.display()

l.reverse()
l.display()