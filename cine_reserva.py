asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

print("Sala de cine - Estado inicial")
print("0 = libre    1 = reservado")
print("-" * 25)

for fila in asientos:
    for asiento in fila:
        print(asiento, end="  ")
    print()  

print()

print("Reserva de asiento")
while True:
    try:
        fila = int(input("Ingrese número de fila (0 a 2): "))
        if fila < 0 or fila > 2:
            print("Error: La fila debe estar entre 0 y 2")
            continue
        
        columna = int(input("Ingrese número de columna (0 a 3): "))
        if columna < 0 or columna > 3:
            print("Error: La columna debe estar entre 0 y 3")
            continue
            
        break
    except ValueError:
        print("Error: Debe ingresar un número entero")

if asientos[fila][columna] == 1:
    print(f"\n¡El asiento ({fila},{columna}) ya está reservado!")
else:
    asientos[fila][columna] = 1
    print(f"\n¡Asiento ({fila},{columna}) reservado con éxito!")

print("\nEstado actual de la sala:")
print("  0  1  2  3")  
print("-" * 17)

for i in range(3):
    print(i, end=" | ")
    for j in range(4):
        print(asientos[i][j], end="  ")
    print()