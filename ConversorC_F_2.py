s = 0

def cal():
    if s == 1:
        print("Escriba el valor de temperatura en °C:")
        c = float(input())
        return 9/5 * c + 32
    else:
        print("Escriba el valor de temperatura en °F:")
        f = float(input())
        return (f - 32) * 5/9

while s < 3:
    print("Seleccione la operación:")
    print("1. Celcius a Farenheit")
    print("2. Farenheit a Celcius")
    s = int(input())
    while s > 2 or s < 1:
        print("Error! Operación no existe, ingrese una opción correcta:")
        s = int(input())
    if s == 1:
        gr = "°F"
    else:
        gr = "°C"
    print(cal(),gr)