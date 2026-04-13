import random
numero_secreto = random.randint(0,100)
adivinado=False
print("Bienvenido al juego de adivinanza")
while not adivinado:
    entrada=input("Introduce un numero de 00 a 99:")
    numero=int(entrada)
    if numero == numero_secreto:
        print("Feliciatciones! Has adivinado el número")
        adivinado=True
    elif numero<numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")
        
        