def celsius_to_Fahrenhit(Celsius):
    return (Celsius*9/5)+32

def fahrenhit_to_celsius (Fahrenheit):
    return (Fahrenheit -32)*5/9

def celsius_to_kelvin(celsius):
    return celsius +273.15

celsius_temp=float(input())

Fahrenhit=celsius_to_Fahrenhit(celsius_temp)

kelvin=celsius_to_kelvin(celsius_temp)

print("Temperature in Fahrenheit: ", Fahrenhit)

print("Temperature in Kelvin:", kelvin)