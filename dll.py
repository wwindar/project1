class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        if self.head:
            self.head.prev = new_node
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        new_node.prev = current

    def insert_before_node(self, next_node, data):
        if not next_node:
            print("Node sesudahnya tidak ada.")
            return

        new_node = Node(data)
        new_node.next = next_node
        new_node.prev = next_node.prev

        if next_node.prev:
            next_node.prev.next = new_node
        else:
            self.head = new_node

        next_node.prev = new_node
    
    def insert_after_node(self, prev_node, data):
        if not prev_node:
            print("Node sebelumnya tidak ada.")
            return

        new_node = Node(data)
        new_node.prev = prev_node
        new_node.next = prev_node.next

        if prev_node.next:
            prev_node.next.prev = new_node
        
        prev_node.next = new_node

    def delete_node(self, key):
        current_node = self.head

        while current_node and current_node.data != key:
            current_node = current_node.next

        if current_node is None:
            return

        if current_node.prev:
            current_node.prev.next = current_node.next
        else:
            self.head = current_node.next

        if current_node.next:
            current_node.next.prev = current_node.prev

    def print_list(self):
        node = self.head
        while node:
            print(node.data, "->", end=" ")
            node = node.next
        print("None")

# Contoh Penggunaan DLL
dll = DoublyLinkedList()
dll.insert_at_end(1)
dll.insert_at_beginning(2)
dll.insert_at_end(3)
dll.insert_after_node(dll.head.next, 4)  # Sisipkan 4 setelah 1
dll.insert_before_node(dll.head.next, 5) # Sisipkan 5 sebelum 1
dll.print_list() # Output: 2 -> 5 -> 1 -> 4 -> 3 -> None
dll.delete_node(1)
dll.print_list() # Output: 2 -> 5 -> 4 -> 3 -> None