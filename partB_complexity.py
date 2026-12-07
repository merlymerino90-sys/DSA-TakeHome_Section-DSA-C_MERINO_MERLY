def f1(arr):
    total = 0
    for x in arr:
        total += x
    for x in arr:
        total -= x
    return total

def f2(arr):
    n = len(arr)
    for i in range(n):
        j = i
        while j < n:
            print(arr[i], arr[j])
            j += 1

def f3(n):
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count

def f4(arr):
    result = []
    for x in arr:
        result.append(x * 2)
    biggest = max(result)
    return biggest

if __name__ == "__main__":
    test_arr = [1, 2, 3, 4]
    print("f1 result:", f1(test_arr))
    print("f2 output:")
    f2(test_arr)
    print("f3(16) =", f3(16))
    print("f4 result:", f4(test_arr))