
print("LIME-SODA PROCESS CALCULATOR")

volume = float(input("Enter water volume in litres: "))

ca_temp = float(input("Calcium temporary hardness (mg/L as CaCO3): "))
mg_temp = float(input("Magnesium temporary hardness (mg/L as CaCO3): "))
ca_perm = float(input("Calcium permanent hardness (mg/L as CaCO3): "))
mg_perm = float(input("Magnesium permanent hardness (mg/L as CaCO3): "))

values = [volume, ca_temp, mg_temp, ca_perm, mg_perm]

if any(x < 0 for x in values):
    print("Invalid input")
else:
    # Theoretical pure chemical requirements
    lime = (ca_temp + 2 * mg_temp + mg_perm) * volume * 74 / 100000000
    soda = (ca_perm + mg_perm) * volume * 106 / 100000000

    print("\nLime Required =", lime, "kg")
    print("Soda Required =", soda, "kg")
    print("Total Chemical Requirement =", lime + soda, "kg")

print("\nWATER SOFTENING METHODS")
print("1. Lime-Soda Process")
print("2. Zeolite Process")
print("3. Ion Exchange Process")

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Working: Lime and soda remove hardness by precipitation.")
    print("Advantages: Economical for large-scale water treatment.")

elif choice == 2:
    print("Working: Sodium zeolite exchanges sodium ions with calcium and magnesium.")
    print("Advantages: Simple operation and easy regeneration.")

elif choice == 3:
    print("Working: Ion exchange resins remove unwanted ions from water.")
    print("Advantages: Produces highly purified water.")

else:
    print("Invalid choice")
