ARCHIVOS_PEDIDOS = "historial_ventas.txt"
def pedir():
    print("\n Elegir la opcion de cafe que desea pedir: ")
    print("1. Cafe Americano")
    print("2. Cafe con Leche")
    print("3. Capuchino")
    print("4. Latte")

    opcion = input("Seleccione una opcion: ")

    cafes= {
        "1": "Cafe Americano",
        "2": "Cafe con Leche",
        "3": "Capuchino",
        "4": "Latte"
    }

    if opcion in cafes:
        cafe_seleccionado = cafes[opcion]
        print(f"Has seleccionado: {cafe_seleccionado}, ¡Disfruta tu cafe!")

        with open(ARCHIVOS_PEDIDOS, "a", encoding="utf-8") as archivo:
            archivo.write(cafe_seleccionado + "\n")
    else:
        print("Opcion no valida, por favor intente de nuevo")

