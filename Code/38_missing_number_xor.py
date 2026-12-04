def missing_number(nums):
    """Given n distinct numbers from 0..n, return the missing one using XOR."""
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result


if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    print(missing_number(nums))
