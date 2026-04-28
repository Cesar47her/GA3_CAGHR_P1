# CAGHR
# Bucles en Python

#Mostramos un titulo para identificar el programa
print("\n--- PROGRAMA 5: Puestos por Departamento(anidado) ---")
# Solicitamos al usuario la cantidad total de departamentos a ingresar
# input() devuelve una cadena, así que usamos int() para convertirlo a
departamentos = int(input("¿Cuantos departamentos hay? : "))
# Creamos una lista vacía donde almacenaremos los nombres de los departamentos
nombres_departamentos = []
# Iniciamos un bucle for que se repite una vez por cada departamento
for i in range(departamentos):

    # Solicitamos el nombre del departamento actual
    # Mostramos el número usando i + 1 (porque range empieza desde 0)
    nombre = input(f"Nombre del departamento #{i + 1}: ")

    # Agregamos el nombre del departamento a la lista creada anteriormente
    nombres_departamentos.append(nombre)

    # Solicitamos al usuario cuántos puestos hay dentro de este departamento
    puestos = int(input(f"¿Cuántos puestos tiene {nombre}? : "))

    # Mostramos un subtitulo antes de listar los puestos del departamento
    print(f"\nPuestos en {nombre}:")



