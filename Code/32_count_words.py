def count_words(sentence):
    """Return the number of words in a sentence."""
    return len(sentence.split())


if __name__ == "__main__":
    print(count_words(input("Enter a sentence: ")))
