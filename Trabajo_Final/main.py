#Maquina de Cafe
from Menu import mostrar_menu
from pedidos import pedir
from historial import mostrar_historial
from api import app

def main(): 
    while True:
        #Mostrar el menu
        mostrar_menu()
        opcion = input ("Seleccione una opcion: ")
        if opcion == "1":
            pedir()

        elif opcion == "2": 
            mostrar_historial() #Ver el historial de ventas

        elif opcion == "3": 
            print("Gracias por usar la Maquina de Cafe. ¡Hasta luego!")
            pass
            break
        else:
            print("Opcion no valida, por favor intente de nuevo")

if __name__ == "__main__":
    main() 

            