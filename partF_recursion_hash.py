def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def factorial_iter(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def sum_list(items):
    if not items:
        return 0
    return items[0] + sum_list(items[1:])


def fast_power(base, exp):
    if exp == 0:
        return 1
    if exp == 1:
        return base
    half = fast_power(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    else:
        return half * half * base


call_count = 0
def fib(n):
    global call_count
    call_count += 1
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)


class HashTableChaining:
    def __init__(self, size=8):
        self.size = size
        self.buckets = [[] for _ in range(size)]
        self.length = 0

    def _hash(self, key):
        return sum(ord(c) for c in str(key)) % self.size

    def put(self, key, value):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.buckets[idx]):
            if k == key:
                self.buckets[idx][i] = (key, value)
                return
        self.buckets[idx].append((key, value))
        self.length += 1

    def get(self, key):
        idx = self._hash(key)
        for k, v in self.buckets[idx]:
            if k == key:
                return v
        raise KeyError(key)

    def remove(self, key):
        idx = self._hash(key)
        for i, (k, v) in enumerate(self.buckets[idx]):
            if k == key:
                del self.buckets[idx][i]
                self.length -= 1
                return
        raise KeyError(key)

    def __len__(self):
        return self.length

    def __str__(self):
        result = []
        for i, bucket in enumerate(self.buckets):
            result.append(f"Slot {i}: {bucket}")
        return "\n".join(result)


class HashTableProbing:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.keys = [None] * capacity
        self.values = [None] * capacity

    def _hash(self, key):
        return sum(ord(c) for c in str(key)) % self.capacity

    def put(self, key, value):
        idx = self._hash(key)
        original = idx
        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                self.values[idx] = value
                return
            idx = (idx + 1) % self.capacity
            if idx == original:
                raise OverflowError("Hash table is full")
        self.keys[idx] = key
        self.values[idx] = value

    def get(self, key):
        idx = self._hash(key)
        original = idx
        while self.keys[idx] is not None:
            if self.keys[idx] == key:
                return self.values[idx]
            idx = (idx + 1) % self.capacity
            if idx == original:
                raise KeyError(key)
        raise KeyError(key)

    def __str__(self):
        return str(list(zip(self.keys, self.values)))


if __name__ == "__main__":
    print("=== 1a. Factorial ===")
    for n in range(7):
        print(f"n={n}: recursive={factorial(n)}, iterative={factorial_iter(n)}")

    print("\n=== 1b. Sum List ===")
    print("sum_list([1, 2, 3, 4, 5]) =", sum_list([1, 2, 3, 4, 5]))

    print("\n=== 1c. Fast Power ===")
    print("fast_power(2, 10) =", fast_power(2, 10))
    print("fast_power(3, 7) =", fast_power(3, 7))

    print("\n=== 2b. Fibonacci Call Count ===")
    call_count = 0
    result5 = fib(5)
    print(f"fib(5) = {result5}, calls = {call_count}")
    call_count = 0
    result20 = fib(20)
    print(f"fib(20) = {result20}, calls = {call_count}")

    print("\n=== 3-5. Hash Table Chaining ===")
    ht = HashTableChaining(8)
    for name, val in [("Ana", 1), ("Ben", 2), ("Carla", 3), ("Dan", 4), ("Elena", 5)]:
        ht.put(name, val)
    print("Internal Buckets:")
    print(ht)
    print("\nGet 'Carla':", ht.get("Carla"))
    ht.remove("Ben")
    try:
        ht.get("Ben")
    except KeyError:
        print("Record not found")
    print("len(table):", len(ht))

    print("\n=== 6. Hash Table Probing ===")
    hp = HashTableProbing(8)
    names = ["Ana", "Ben", "Carla", "Dan", "Elena", "Freda", "Gabe", "Hana"]
    for i, name in enumerate(names):
        hp.put(name, i + 1)
    print("Slots:", hp)