
print("IR FUNCTIONAL GROUP IDENTIFICATION")

peak = float(input("Enter IR peak value in cm^-1: "))

if peak <= 0:
    print("Invalid wavenumber")

elif 1680 <= peak <= 1750:
    print("Functional Group: C=O")
    print("Carbonyl Group")

elif 3200 <= peak <= 3600:
    print("Functional Group: O-H")
    print("Hydroxyl Group")

elif 2850 <= peak <= 3000:
    print("Functional Group: C-H")
    print("C-H Stretching")

else:
    print("No matching functional group found")
    print("Refer to the given sample data.")

print("IR identification completed.")
