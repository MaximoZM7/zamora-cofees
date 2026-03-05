ARCHIVOS_PEDIDOS = "historial_ventas.txt"

def mostrar_historial():
    try:
        print("\nHistorial de Ventas:")
        with open(ARCHIVOS_PEDIDOS, "r", encoding="utf-8") as archivo:
            ventas = archivo.readlines()
            if ventas:
                for i, venta in enumerate(ventas, start=1):
                    print(str(i) + ". " + venta.strip())
            else:
                print("No hay ventas registradas.")
            
    except FileNotFoundError:
        print("\n No se ha encontrado el historial de ventas.")
        return