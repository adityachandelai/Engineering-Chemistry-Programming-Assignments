
print("WATER HARDNESS CALCULATION")

V = float(input("Enter volume of EDTA (ml): "))
M = float(input("Enter molarity of EDTA: "))
S = float(input("Enter volume of water sample (ml): "))

if V < 0 or M < 0 or S <= 0:
    print("Invalid input")
else:
    hardness = (V * M * 100000) / S

    print("\nTotal Hardness =", hardness, "mg/L as CaCO3")

    if hardness <= 60:
        print("Water Category: Soft")
    elif hardness <= 120:
        print("Water Category: Moderately Hard")
    elif hardness <= 180:
        print("Water Category: Hard")
    else:
        print("Water Category: Very Hard")

    print("\nADDITIONAL TASK")

    temporary = float(input("Enter temporary hardness: "))
    permanent = float(input("Enter permanent hardness: "))

    if temporary < 0 or permanent < 0:
        print("Invalid hardness values")
    elif temporary + permanent == 0:
        print("No hardness contribution")
    else:
        total = temporary + permanent

        t = temporary / total * 100
        p = permanent / total * 100

        print("Temporary Hardness =", t, "%")
        print("Permanent Hardness =", p, "%")
