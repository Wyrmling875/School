def main():

    running_total = 0.0

    for day in range(1,6):
        sales = float(input(f"Enter the sales for day {day}: "))
        running_total += sales

    print(f"\nThe total sales for the week are: ${running_total:,.2f}")
                            

main()
