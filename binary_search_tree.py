class Tree:

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def insert(self, value):
        if value < self.value:
            if self.left == None:
                self.left = Tree(value)
            else:
                self.left.insert(value)
        elif value > self.value:
            if self.right == None:
                self.right = Tree(value)
            else:
                self.right.insert(value)

    def in_order_traversal(self, node):
        if node == None:
            return
        else:
            self.in_order_traversal(node.left)
            print(node.value, end = " ")
            self.in_order_traversal(node.right)

tree = Tree(10)
tree.insert(5)
tree.insert(4)
tree.insert(2)
tree.insert(1)
tree.insert(3)
tree.insert(22)
tree.insert(11)
tree.insert(12)

tree.in_order_traversal(tree)
