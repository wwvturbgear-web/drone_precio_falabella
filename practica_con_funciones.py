def saludar(nombre):
    print(f"Hola {nombre}, qué tal?")

saludar("Willian")    


def doble (numero):
    resultado = numero * 2
    print(f"El doble de {numero} es {resultado}")
doble(1000)
 
def apodo_programador(edad):
    if edad < 18:
        print(f"Con {edad} años eres: Hacker junior ")
    elif edad < 25:
        print(f"Con {edad} años eres: Code Ninja ")
    else:
        print(f"Con {edad} años eres: senior Dev ")
apodo_programador(17)


import random
def lanzar_moneda():
    resultado = random.choice(["Cara" , "Sello"])

    print(f"Cayó: {resultado} ")
lanzar_moneda()   