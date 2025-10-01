class LinkedList:
    def __init__(self):
        self.head = None
        self.lastNode = None

    def showList(self):
        currNode = self.head
        while currNode:
            print(currNode.data, end="->")
            currNode = currNode.link
        print("None")