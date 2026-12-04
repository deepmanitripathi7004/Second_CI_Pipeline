def is_sorted(items):
    """Return True if the list is sorted in ascending order."""
    return all(items[i] <= items[i + 1] for i in range(len(items) - 1))


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    print(is_sorted(nums))
