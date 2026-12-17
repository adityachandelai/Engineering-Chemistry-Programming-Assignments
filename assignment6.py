
print("WAVELENGTH TO FREQUENCY CONVERSION")

wavelength = float(input("Enter wavelength in micrometres: "))

if wavelength <= 0:
    print("Invalid wavelength")
else:
    c = 3 * 10**8

    wavelength_m = wavelength * 10**-6

    frequency = c / wavelength_m
    wavenumber = 10000 / wavelength

    print("\nFrequency =", frequency, "Hz")
    print("Wavenumber =", wavenumber, "cm^-1")
