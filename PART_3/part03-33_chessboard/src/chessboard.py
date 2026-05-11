# Write your solution here

def chessboard(length):
    row = 0
    row_start_value = 1
    while row < length:
        j = row_start_value
        column = 0
        while column < length:
            print(str(j), end = "")
            j = abs(j - 1)
            column += 1
        print()
        row_start_value = abs(row_start_value - 1)
        row += 1

# Testing the function
if __name__ == "__main__":
    chessboard(3)