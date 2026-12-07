class ArrayStack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.top = -1

    def push(self, value):
        if self.is_full():
            raise OverflowError("Stack overflow")
        self.top += 1
        self.items[self.top] = value

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack underflow")
        value = self.items[self.top]
        self.items[self.top] = None
        self.top -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack underflow")
        return self.items[self.top]

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    def __str__(self):
        return str(self.items[:self.top + 1])


class ArrayQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.size = 0

    def enqueue(self, value):
        if self.is_full():
            raise OverflowError("Queue overflow")
        index = (self.front + self.size) % self.capacity
        self.items[index] = value
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue underflow")
        value = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return value

    def peek_front(self):
        if self.is_empty():
            raise IndexError("Queue underflow")
        return self.items[self.front]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def __str__(self):
        return str(list(self.items))


def is_balanced(expr):
    stack = ArrayStack(len(expr))
    pairs = {')': '(', ']': '[', '}': '{'}
    for char in expr:
        if char in pairs.values():
            stack.push(char)
        elif char in pairs:
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False
    return stack.is_empty()


if __name__ == "__main__":
    print("=== Question 3: Circular Queue Wrap-around ===")
    q = ArrayQueue(5)
    for ch in ['A', 'B', 'C', 'D', 'E']:
        q.enqueue(ch)
        print(f"Enqueue {ch}: {q}")
    for _ in range(2):
        val = q.dequeue()
        print(f"Dequeue {val}: {q}")
    for ch in ['F', 'G']:
        q.enqueue(ch)
        print(f"Enqueue {ch}: {q}")

    print("\n=== Question 4: Balanced Parentheses ===")
    tests = ["([]})", "([])]", "(((", "]"]
    for expr in tests:
        print(f"'{expr}' → {is_balanced(expr)}")

    print("\n=== Question 5: Jeepney Simulation ===")
    jeepney = ArrayQueue(10)
    events = [
        ("arrive", "Ana"),
        ("arrive", "Ben"),
        ("arrive", "Carla"),
        ("board", None),
        ("arrive", "Dan"),
        ("board", None),
        ("board", None),
        ("board", None),
        ("board", None)
    ]
    for action, name in events:
        try:
            if action == "arrive":
                jeepney.enqueue(name)
                print(f"Arrive {name}: internal={jeepney.items}, front={jeepney.front}, size={jeepney.size}")
            else:
                boarded = jeepney.dequeue()
                print(f"Board → {boarded}: internal={jeepney.items}, front={jeepney.front}, size={jeepney.size}")
        except Exception as e:
            print(f"Board → {e}: internal={jeepney.items}, front={jeepney.front}, size={jeepney.size}")