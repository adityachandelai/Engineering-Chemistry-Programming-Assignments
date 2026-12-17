
print("POLYMER IDENTIFICATION SYSTEM")

polymers = {
    "pvc": ["Thermoplastic", "Vinyl chloride",
            "Strong and chemical resistant", "Pipes and cables"],
    "pmma": ["Thermoplastic", "Methyl methacrylate",
             "Transparent and lightweight", "Lenses and windows"],
    "teflon": ["Thermoplastic", "Tetrafluoroethylene",
               "Non-stick and heat resistant", "Cookware and insulation"],
    "nylon-6": ["Thermoplastic", "Caprolactam",
                "Strong and abrasion resistant", "Textiles and gears"],
    "nylon-6,6": ["Thermoplastic",
                  "Hexamethylene diamine and adipic acid",
                  "Strong and durable", "Tyres and fabrics"],
    "polyester": ["Thermoplastic", "Ester-forming monomers",
                  "Durable and wrinkle resistant", "Clothing and bottles"],
    "phenol-formaldehyde resin": [
        "Thermosetting", "Phenol and formaldehyde",
        "Hard and heat resistant", "Electrical switches"],
    "urea-formaldehyde resin": [
        "Thermosetting", "Urea and formaldehyde",
        "Hard and rigid", "Adhesives and furniture"],
    "buna-n": ["Elastomer", "Butadiene and acrylonitrile",
               "Oil resistant", "Oil seals and hoses"],
    "buna-s": ["Elastomer", "Butadiene and styrene",
               "Wear resistant", "Tyres"]
}

name = input("Enter polymer name: ").strip().lower()

if name in polymers:
    data = polymers[name]

    print("\nPolymer:", name.upper())
    print("Classification:", data[0])
    print("Monomer:", data[1])
    print("Properties:", data[2])
    print("Applications:", data[3])

    if name in ["buna-n", "buna-s"]:
        print("Biodegradability: Generally non-biodegradable")
        print("Note: These are elastomers and may be cross-linked.")
    else:
        print("Biodegradability: Generally non-biodegradable")

else:
    print("Polymer not found in database.")

print("\nPolymer identification completed.")
