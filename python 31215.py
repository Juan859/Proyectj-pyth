c0 = int(input("Ingrese un valor entero positivo: "))

if c0 > 0:
    pasos = 0

    while c0 != 1:
        print(c0)

        if c0 % 2 == 0:
            c0 = c0 // 2
        else:
            c0 = 3 * c0 + 1

        pasos += 1

    print(c0)
    print("pasos =", pasos)
else:
    print("Este es un valor no válido para c0")
