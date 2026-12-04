class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def inorder_dfs(node): # LEFT-ROOT-RIGHT
    if node == None:
        return
    inorder_dfs(node.left)
    print(node.data, end = " ")
    inorder_dfs(node.right)

def preorder_dfs(node): # ROOT-LEFT-RIGHT
    if node == None:
        return
    print(node.data, end = " ")
    preorder_dfs(node.left)
    preorder_dfs(node.right)

def postorder_dfs(node): # LEFT-RIGHT-ROOT
    if node == None:
        return
    postorder_dfs(node.left)
    postorder_dfs(node.right)
    print(node.data, end = " ")

def bfs(root):
    if root == None:
        return
    queue = [root]
    while queue:
        node = queue.pop(0)
        print(node.data, end = " ")
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

from collections import deque
def insert(root, key):
    if root == None:
        return Node(key)
    
    queue = deque([root])

    while queue:
        temp = queue.popleft()

        if temp.left == None:
            temp.left = Node(key)
            break
        else:
            queue.append(temp.left)

        if temp.right == None:
            temp.right = Node(key)
            break
        else:
            queue.append(temp.right)

    return root

first_node = Node(2)
second_node = Node(3)
third_node = Node(4)
fourth_node = Node(5)

first_node.left = second_node
first_node.right = third_node
second_node.left = fourth_node

print("----------------------\nInorder traversal----------------------")
inorder_dfs(first_node)
print("----------------------\nPreorder traversal----------------------")
preorder_dfs(first_node)
print("----------------------\nPostorder traversal----------------------")
postorder_dfs(first_node)
print("----------------------\nBreadth First Search traversal----------------------")
bfs(first_node)

insert(first_node, 6)
print("----------------------\nInorder traversal----------------------")
inorder_dfs(first_node)

first = Node(10)
second = Node(5)
third = Node(4)
fourth = Node(2)
fifth = Node(1)
sixth = Node(3)
seventh = Node(22)
eighth = Node(11)
ninth = Node(12)

first.left = second
second.left = third
third.left = fourth
fourth.left = fifth
fourth.right = sixth
first.right = seventh
seventh.left = eighth
eighth.right = ninth

print("----------------------\nInorder traversal----------------------")
inorder_dfs(first)

