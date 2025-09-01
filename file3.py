print("Welcome to the Power Calculator!")


try:
    n = int(input("How many powers would you like to calculate? "))
    if n <= 0:
        print("Please enter a positive number.")
    else:
        for i in range(1, n + 1):
            print(f"\nCalculation {i}:")
            
            base = float(input("Enter the base number: "))
            exponent = float(input("Enter the exponent: "))
            
            
            result = base ** exponent
            
            
            print(f"The result of {base} raised to the power of {exponent} is: {result}")
except ValueError:
    print("Invalid input! Please enter numeric values only.")


print("\nThank you for using the Power Calculator!")