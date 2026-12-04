from collections import Counter


def most_frequent(items):
    """Return the most frequent element (first one wins on a tie), or None."""
    if not items:
        return None
    counts = Counter(items)
    return max(items, key=lambda x: counts[x])


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    print(most_frequent(nums))
