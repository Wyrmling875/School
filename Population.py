def main():

    startingOrganismCount = float(input("Enter how many organisms this population started with: "))
    dailyIncrease = float(input("Enter the average daily increase in population: "))
    daysCount = int(input("Enter how many days you are observing the population over: "))
    rate = dailyIncrease/100
    population = startingOrganismCount

    print("\nDays\tApproximate population")

    for day in range(1, daysCount + 1):
        print(day, "\t", round(population, 6))
        population = population + (population * rate)
    
main()
