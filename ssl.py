class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node

    def insert_after_node(self, prev_node, data):
        if not prev_node:
            print("Node sebelumnya tidak ada.")
            return

        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def insert_before_node(self, next_node, data):
        if not next_node:
            print("Node sesudahnya tidak ada.")
            return
        
        new_node = Node(data)

        if next_node == self.head:
            new_node.next = self.head
            self.head = new_node
            return
        
        current = self.head
        while current.next != next_node:
            current = current.next
            if current is None:
                print("Node sebelumnya tidak ditemukan")
                return
        
        new_node.next = next_node
        current.next = new_node

    def delete_node(self, key):
        current_node = self.head
        previous_node = None

        while current_node and current_node.data != key:
            previous_node = current_node
            current_node = current_node.next

        if current_node is None:
            return

        if previous_node is None:
            self.head = current_node.next
            return

        previous_node.next = current_node.next

    def print_list(self):
        node = self.head
        while node:
            print(node.data, "->", end=" ")
            node = node.next
        print("None")

# Contoh Penggunaan SLL
sll = SinglyLinkedList()
sll.insert_at_end(1)
sll.insert_at_beginning(2)
sll.insert_at_end(3)
sll.insert_after_node(sll.head.next, 4) # Sisipkan 4 setelah 1
sll.insert_before_node(sll.head.next, 5) # Sisipkan 5 sebelum 1
sll.print_list() # Output: 2 -> 5 -> 1 -> 4 -> 3 -> None
sll.delete_node(1)
sll.print_list() # Output: 2 -> 5 -> 4 -> 3 -> None