def celsius_to_fahrenheit(celsius):
    return (celsius *9/5) +32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit-32)*5/9

def celsius_to_kelvin(celsius):
    return (celsius+273.15)

celsius_temp=float(input())

print(f"Temperature in fahrenheit: {celsius_to_fahrenheit(celsius_temp)}")
print(f"Temperature in kelvin: {celsius_to_kelvin(celsius_temp)}")
