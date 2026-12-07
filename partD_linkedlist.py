class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_head(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        if self.tail is None:
            self.tail = new_node

    def insert_tail(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def insert_at(self, index, data):
        if index < 0:
            raise IndexError("Index out of range")
        if index == 0:
            self.insert_head(data)
            return
        current = self.head
        count = 0
        while current is not None and count < index - 1:
            current = current.next
            count += 1
        if current is None:
            raise IndexError("Index out of range")
        new_node = Node(data)
        new_node.next = current.next
        current.next = new_node
        if new_node.next is None:
            self.tail = new_node

    def delete(self, data):
        if self.head is None:
            return False
        if self.head.data == data:
            if self.head == self.tail:
                self.tail = None
            self.head = self.head.next
            return True
        current = self.head
        while current.next is not None and current.next.data != data:
            current = current.next
        if current.next is None:
            return False
        if current.next == self.tail:
            self.tail = current
        current.next = current.next.next
        return True

    def search(self, data):
        current = self.head
        position = 0
        while current is not None:
            if current.data == data:
                return position
            current = current.next
            position += 1
        return -1

    def display(self):
        if self.head is None:
            print("List is empty")
            return
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def reverse(self):
        prev = None
        current = self.head
        self.tail = self.head
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def find_middle(self):
        if self.head is None:
            return None
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow.data

    def has_cycle(self):
        if self.head is None:
            return False
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False


if __name__ == "__main__":
    print("=== Question 1 ===")
    lst = SinglyLinkedList()
    for val in [10, 20, 30, 40, 50]:
        lst.insert_tail(val)
    print("search(30):", lst.search(30))
    print("search(99):", lst.search(99))
    print("delete(30):", lst.delete(30))
    lst.display()
    print("find_middle():", lst.find_middle())
    lst.reverse()
    lst.display()

    print("\n=== Question 2 ===")
    empty = SinglyLinkedList()
    print("Reverse empty list:")
    empty.reverse()
    empty.display()
    single = SinglyLinkedList()
    single.insert_tail(99)
    print("Reverse single-node list:")
    single.reverse()
    single.display()

    print("\n=== Question 3 ===")
    cycle_list = SinglyLinkedList()
    for val in [1, 2, 3, 4]:
        cycle_list.insert_tail(val)
    node2 = cycle_list.head.next
    cycle_list.tail.next = node2
    print("Cycle list has_cycle():", cycle_list.has_cycle())
    normal_list = SinglyLinkedList()
    for val in [1, 2, 3, 4]:
        normal_list.insert_tail(val)
    print("Normal list has_cycle():", normal_list.has_cycle())