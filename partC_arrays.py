class SimpleArray:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.length = 0
        self.shift_count = 0

    def read(self, i):
        return self.items[i]

    def write(self, i, value):
        self.items[i] = value
        if i >= self.length:
            self.length = i + 1

    def insert_at(self, i, value):
        if self.length >= self.capacity:
            raise IndexError("Array is already full")
        if i < 0 or i > self.length:
            raise IndexError("Invalid index")
        for j in range(self.length, i, -1):
            self.items[j] = self.items[j - 1]
            self.shift_count += 1
        self.items[i] = value
        self.length += 1

    def delete_at(self, i):
        if self.length == 0:
            raise IndexError("Array is empty")
        if i < 0 or i >= self.length:
            raise IndexError("Invalid index")
        for j in range(i, self.length - 1):
            self.items[j] = self.items[j + 1]
            self.shift_count += 1
        self.items[self.length - 1] = None
        self.length -= 1

    def __str__(self):
        return str(self.items[:self.length])


if __name__ == "__main__":
    arr = SimpleArray(8)

    arr.write(0, 10)
    arr.write(1, 20)
    arr.write(2, 30)
    arr.write(3, 40)
    arr.write(4, 50)
    print("After writing 10,20,30,40,50:", arr, "shifts =", arr.shift_count)

    arr.insert_at(2, 99)
    print("After insert_at(2, 99):", arr, "shifts =", arr.shift_count)

    arr.delete_at(0)
    print("After delete_at(0):", arr, "shifts =", arr.shift_count)

    arr.insert_at(0, 7)
    print("After insert_at(0, 7):", arr, "shifts =", arr.shift_count)

    arr.delete_at(4)
    print("After delete_at(4):", arr, "shifts =", arr.shift_count)

    print("\nFinal array:", arr)
    print("Final total shift count:", arr.shift_count)