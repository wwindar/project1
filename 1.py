class LinkedList:
    def __init__(self):
        self.head = None
        self.lastNode = None

class Node:
    def __init__(self, data):
        self.data = data
        self.link = None