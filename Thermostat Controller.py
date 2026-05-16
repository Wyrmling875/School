def main():

    MAX_TEMP = 102.5

    temperature = float(input("Enter the temperature of the substance: "))

    while temperature > MAX_TEMP:
        print("The temperature is too high. Turn the thermostat down and wait 5 minutes.")
        temperature = float(input("Enter the new temperature: "))

    print("The temperature is acceptable. Check it again in 15 minutes.")
    

main()
