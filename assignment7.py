
print("BEER-LAMBERT LAW CALCULATOR")

A = float(input("Enter absorbance: "))
epsilon = float(input("Enter molar absorptivity: "))
l = float(input("Enter path length in cm: "))

if A < 0 or epsilon <= 0 or l <= 0:
    print("Invalid input")
else:
    concentration = A / (epsilon * l)

    print("\nBeer-Lambert Law: A = epsilon * c * l")
    print("Absorbance =", A)
    print("Molar Absorptivity =", epsilon)
    print("Path Length =", l, "cm")
    print("Concentration =", concentration, "mol/L")

    print("Calculation completed successfully.")
