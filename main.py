opcion = 0
num_cuenta = 0
letra = ""
cantidad = 0.0

while opcion != 3:
    print("\nOpcion 1: Registra un nuevo movimiento.")
    print("Opcion 2: Obtener el saldo de una de las cuentas especifica.")
    print("Opcion 3: Salir")
    opcion = int(input("Dame una Opcion: "))
    if opcion != 1 and opcion != 2 and opcion != 3:
        print("**Error: Opcion no valida**")
    else:
        if opcion == 1:
            # Proceso para registrar un nuevo movimiento
            while True:
                num_cuenta = int(input("Especifique la cuenta a afectar: "))
                if num_cuenta < 1 or num_cuenta > 10:
                    print("La cuenta solicitada no existe")
                else:
                    break
            print("Entrando a catalogo de cuentas")
            while True:
                letra = input("Seleccione letra C para cargo o letra A para abono: ").upper()
                if letra == "C":
                    print("Haciendo cargo...")
                    cantidad = float(input("Escriba cantidad: $"))
                    break
                elif letra == "A":
                    print("Haciendo abono...")
                    cantidad = float(input("Escriba cantidad: $"))
                    break
                else:
                    print("La letra que selecciono es incorrecta")
        else:
            if opcion == 2:
                while True:
                    print("Opcion 2: Obtener el saldo de una de las cuentas especifica.")
                    num_cuenta = int(input("Que numero de cuenta desea obtener el saldo? "))
                    if num_cuenta < 1 or num_cuenta > 10:
                        print("El numero de cuenta solicitada no existe")
                    else:
                        break
                print("Calculando saldo de la cuenta")
            else:
                if opcion == 3:
                    print("Sesion Finalizada")
