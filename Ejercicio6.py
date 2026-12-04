print("CONVERSOR DE TEMPERATURA ")

# Solicitar temperatura
celsius = float(input("Ingrese la temperatura en grados Celsius: "))

# Verificar el cero absoluto
if celsius < -273.15:
    print("Advertencia: temperatura inferior al cero absoluto")

else:
    # Convertir a Fahrenheit
    fahrenheit = (celsius * 9/5) + 32

    # Convertir a Kelvin
    kelvin = celsius + 273.15

    # Mostrar resultados
    print("\n RESULTADOS")
    print("Grados Celsius:", celsius)
    print("Grados Fahrenheit:", round(fahrenheit, 2))
    print("Grados Kelvin:", round(kelvin, 2))