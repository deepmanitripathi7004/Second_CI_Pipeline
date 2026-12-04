def rotate_string(text, k):
    """Rotate a string left by k positions."""
    if not text:
        return text
    k %= len(text)
    return text[k:] + text[:k]


if __name__ == "__main__":
    s = input("Enter a string: ")
    k = int(input("Enter k: "))
    print(rotate_string(s, k))
