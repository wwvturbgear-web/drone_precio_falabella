"""
ejemplos varios de declaracion de variables
"""
#asignacion simple
nom_per = "Armando"
ape_per = "Ruiz"
edad_per = 49
sue_per = 1200.98
act_per = True

#Asignaciones multiples
cant_prod, msj_bien, estado = 5, "hola", True
print(cant_prod)
#Asignar el mismo valor a varias variables
x = y = z = 10
print(x)
print(y)
print(z)

#tipo de datos especiales (estructura de datos)
"""
list
diccionarios
tuplas
conjuntos
"""
cursos = ["python", "django", "flask", 20, 130, 70, True, ["Fastapi", "Pandas"]] #Lista

empleados = {
    "CODIGO": "200", "NOMBRE": "ARMANDO", "APELLIDO": "RUIZ",
}
print(empleados["NOMBRE"])
