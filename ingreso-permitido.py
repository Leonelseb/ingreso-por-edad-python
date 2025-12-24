# Paso 1: Solicitar al usuario que ingrese la edad del cliente

edad = int(input("Por favor, ingrese tu edad: "))



# Paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca
Permitido = True
if edad >= 18:
    permitido = True
else: 
    permitido = False


# Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca 

if permitido:
    print("Puedes igresar a la discoteca")
else:
    print("Lo sentimos, no se puede ingresar siendo menor de edad")    