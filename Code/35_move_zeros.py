def move_zeros(items):
    """Return a new list with all zeros moved to the end (order kept)."""
    non_zeros = [x for x in items if x != 0]
    return non_zeros + [0] * (len(items) - len(non_zeros))


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    print(move_zeros(nums))
