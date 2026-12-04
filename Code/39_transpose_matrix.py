def transpose(matrix):
    """Return the transpose of a matrix (list of lists)."""
    if not matrix:
        return []
    return [list(row) for row in zip(*matrix)]


if __name__ == "__main__":
    rows = int(input("Rows: "))
    m = [list(map(int, input().split())) for _ in range(rows)]
    for row in transpose(m):
        print(*row)
