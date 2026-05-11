def squared(str1, length):
    row = 0
    p = 0
    while row < length:
        column = 0
        while column < length:
            print(str1[p], end = "")
            p += 1
            if p == len(str1):
                p = 0
            column += 1
        print()
        row += 1


if __name__ == "__main__":
    squared("ab", 3)
    print()
    squared("aybabtu", 5)