

on=True
my_listen=["opcion (1) suma","opcion (2) resta","opcion (3) multiplicacion","opcion (4) divicion", "opcion (5) salir"]

while on:

    for menu in my_listen:
        print(menu)

    
    opcion=int(input("digite una opcion"))
    try:
        if 4<= opcion >0:
            number1=float(input("digite el primer numero"))
            number2=float(input("Digite el segundo nombre"))

        elif opcion==5:
            print("Saliendo")
            on=False

        else:
            print("opcion invalida, Digite una opcion de 1 a 5")
    except Exception as e:
        print("Digite numero ")
