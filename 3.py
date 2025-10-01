class LinkedList:
    def __init__(self):
        self.head = None
        self.lastNode = None

    def append(self, data):
        newNode = None(data)
        if self.head == None:
            self.head = newNode
            return
        self.lastNode = self.head
        while self.lastNode.link:
            self.lastNode = self.lastNode.link
        self.lastNode.link = newNode