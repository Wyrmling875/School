def main():
    rows = 7

    for row in range(rows, 0, -1):
        for star in range(row):
            print("*", end="")
        print()

main()
