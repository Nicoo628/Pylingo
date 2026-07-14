def mostrar_menu():
    print("TRADUCTOR")
    print("1. Agregar tarjeta")
    print("2. Ver tarjetas")
    print("3. Estudiar")
    print("4. Salir")
    

def main():
    while True:
        mostrar_menu
        opcion = input("Seleccionar una opcion: ")
        
        if opcion == "1":
            print("Agregar tarjeta")
        elif opcion == "2":
            print("Ver tarjetas")
        elif opcion == "3":
            print("Modo Estudio")
        elif opcion == "4":
            print("chaoo")
            break
        else:
            print("del 1 hasta el 4 amermelao")
          
if __name__ == "__main__":
    main()
          