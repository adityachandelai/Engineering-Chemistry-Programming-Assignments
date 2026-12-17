
print("ELECTRONIC CONFIGURATION CALCULATOR")

elements = [
    ("H", "Hydrogen"), ("He", "Helium"),
    ("Li", "Lithium"), ("Be", "Beryllium"),
    ("B", "Boron"), ("C", "Carbon"),
    ("N", "Nitrogen"), ("O", "Oxygen"),
    ("F", "Fluorine"), ("Ne", "Neon"),
    ("Na", "Sodium"), ("Mg", "Magnesium"),
    ("Al", "Aluminium"), ("Si", "Silicon"),
    ("P", "Phosphorus"), ("S", "Sulphur"),
    ("Cl", "Chlorine"), ("Ar", "Argon"),
    ("K", "Potassium"), ("Ca", "Calcium")
]

orbitals = [
    ("1s", 2), ("2s", 2), ("2p", 6),
    ("3s", 2), ("3p", 6), ("4s", 2)
]

def get_config(n):
    remaining = n
    config = []

    for orbital, capacity in orbitals:
        electrons = min(remaining, capacity)

        if electrons > 0:
            config.append(orbital + str(electrons))
            remaining -= electrons

    return " ".join(config)

print("\nFIRST 20 ELEMENTS DATABASE")

for i in range(1, 21):
    symbol, name = elements[i - 1]
    print(i, symbol, name, get_config(i))

n = int(input("\nEnter atomic number (1-20): "))

if 1 <= n <= 20:
    symbol, name = elements[n - 1]

    print("\nElement:", name)
    print("Symbol:", symbol)
    print("Electronic Configuration:", get_config(n))

    if n <= 2:
        period = 1
        block = "s-block"
        valence = n

    elif n <= 10:
        period = 2
        block = "s-block" if n <= 4 else "p-block"
        valence = n if n <= 4 else n - 2

    elif n <= 18:
        period = 3
        block = "s-block" if n <= 12 else "p-block"
        valence = n - 10

    else:
        period = 4
        block = "s-block"
        valence = n - 18

    print("Period:", period)
    print("Block:", block)
    print("Valence Electrons:", valence)

    print("Classification: Representative element")

else:
    print("Please enter atomic number from 1 to 20.")