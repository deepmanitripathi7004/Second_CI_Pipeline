from collections import Counter


def first_non_repeating(text):
    """Return the first non-repeating character, or None if there is none."""
    counts = Counter(text)
    for ch in text:
        if counts[ch] == 1:
            return ch
    return None


if __name__ == "__main__":
    print(first_non_repeating(input("Enter a string: ")))
