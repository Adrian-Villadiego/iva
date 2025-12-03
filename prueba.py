#llamar un mensaje cada que se requiera
def llamada(mensaje):
    print("Cordial saludo")
    print("Bienvenido")
    print(mensaje)
    
    opcion = input("Ingrese una opción... Entre 1 y 3: ")
    if opcion == 1:
        llamada("Elegiste la opción 1")
    elif opcion == 2:
        llamada("Elegiste la opción 2")
    elif opcion == 3:
        llamada("Elegiste la opción 3")
    else:
        print("Opción no es correcta")
        
        
#
def calcularAltura():
    altura = float(input("Ingrese su altura en metros: "))
    if altura >= 190:
        print("Eres alto")
    else:
        print("Eres bajo")
        
calcularAltura()