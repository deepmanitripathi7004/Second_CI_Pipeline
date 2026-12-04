import string


def is_pangram(text):
    """Return True if text contains every letter a-z at least once."""
    return set(string.ascii_lowercase) <= set(text.lower())


if __name__ == "__main__":
    print(is_pangram(input("Enter a string: ")))
