def main():

    total = 0


    while True:
        number = float(input("Enter the numbers you want added together (enter a negative number to display your total): "))
        if number < 0:
            break
        else:
            total += number

    print("The total sum of all the numbers is: ", total)
main()
