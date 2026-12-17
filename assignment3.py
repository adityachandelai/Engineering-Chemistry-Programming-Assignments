
print("LUBRICANT PROPERTY CALCULATOR")

def lubricant():
    name = input("\nEnter lubricant name: ")

    v40 = float(input("Viscosity at 40 C: "))
    v100 = float(input("Viscosity at 100 C: "))

    L = float(input("Enter reference L value for VI: "))
    H = float(input("Enter reference H value for VI: "))

    if v40 <= 0 or v100 <= 0 or H == L:
        print("Invalid viscosity or reference values")
        return None

    ratio = v40 / v100
    VI = ((L - v40) / (L - H)) * 100

    flash = float(input("Enter flash point: "))
    fire = float(input("Enter fire point: "))

    cloud = float(input("Enter cloud point: "))
    pour = float(input("Enter pour point: "))

    print("\nLubricant:", name)
    print("Viscosity Ratio:", ratio)
    print("Viscosity Index:", VI)

    if fire > flash:
        print("Fire point is higher than flash point")
    else:
        print("Check flash and fire point values")

    print("Cloud Point:", cloud)
    print("Pour Point:", pour)

    return VI

print("Enter first lubricant details")
vi1 = lubricant()

print("\nEnter second lubricant details")
vi2 = lubricant()

if vi1 is not None and vi2 is not None:
    print("\nCOMPARISON")

    if vi1 > vi2:
        print("First lubricant has higher viscosity index")
    elif vi2 > vi1:
        print("Second lubricant has higher viscosity index")
    else:
        print("Both have equal viscosity index")