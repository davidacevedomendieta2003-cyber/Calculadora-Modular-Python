import sumar
import restar
import multiplicacion
import divicion

on=True
my_listen=["opcion (1) suma","opcion (2) resta","opcion (3) multiplicacion","opcion (4) divicion", "opcion (5) salir"]

while on:

    for menu in my_listen:
        print(menu)

    
    opcion=int(input("digite una opcion "))
    try:
        if opcion<=4 and opcion>=1:
            number1=float(input("digite el primer numero "))
            number2=float(input("Digite el segundo nombre "))

            match opcion:
                case 1:
                    resultado=sumar.sum(number1,number2)
                    print(f"\nsu suma {resultado}\n")
                case 2: 
                    resultado=restar.res(number1,number2)
                    print(f"su resta {resultado}\n")
                case 3:
                    resultado=multiplicacion.multiplicacion(number1,number2)
                    print(f"su multiplicacion {resultado}\n")
                case 4:
                    resultado=divicion.divicion(number1,number2)
                    printf(f"su divicion {resultado}\n")

        elif opcion==5:
            print("Saliendo")
            on=False

        else:
            print("opcion invalida, Digite una opcion de 1 a 5")
    except Exception as e:
        print("Digite numero validos ")

   