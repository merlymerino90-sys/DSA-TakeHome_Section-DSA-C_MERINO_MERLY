patients = ["Abad", "Bautista", "Cruz", "Dela Peña", "Dizon",
            "Garcia", "Lim", "Mendoza", "Reyes", "Santos",
            "Tan", "Villanueva"]

def linear_search(items, target):
    comparisons = 0
    for i in range(len(items)):
        comparisons += 1
        if items[i] == target:
            return (i, comparisons)
    return (-1, comparisons)

def binary_search(items, target):
    comparisons = 0
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if items[mid] == target:
            return (mid, comparisons)
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return (-1, comparisons)

def is_sorted(items):
    for i in range(len(items) - 1):
        if items[i] > items[i + 1]:
            return False
    return True

if __name__ == "__main__":
    targets = ["Abad", "Mendoza", "Villanueva", "Aquino"]
    print("=" * 60)
    print("PATIENT LIST:", patients)
    print("IS SORTED:", is_sorted(patients))
    print("=" * 60)
    print(f"{'Target':<15} | {'Linear':<10} | {'Binary':<10} | {'Index':<6}")
    print("-" * 60)
    for t in targets:
        lin_idx, lin_cmp = linear_search(patients, t)
        bin_idx, bin_cmp = binary_search(patients, t)
        print(f"{t:<15} | {lin_cmp:<10} | {bin_cmp:<10} | {lin_idx}")
    print("=" * 60)