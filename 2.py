class LinkedList:
    def __init__(self):
        self.head = None
        self.lastNode = None

    def prepend(self, data):
        newNode = None(data)
        if self.head == None:
            self.head = newNode
            return
        newNode.link = self.head
        self.head = newNode