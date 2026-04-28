# CAGHR
# Bucles en Python

#Mostramos un título para identificar el programa
print("\n--- PROGRAMA 3: Simulacion de Logs de Error ---")

# Solicitamos al usuario cuantos errores desea simular
# Utilizamos input() para capturar el dato y lo convertimos a entero con int()
errores = int(input('¿Cuantos errores desea simular?: '))

# Iniciamos un bucle for que se repetira desde 1 hasta el número ingresado por el usuario
# range(1,errores + 1) genrea una secuencia de 1 al número indicado( inclusive)
for  i in range (1, errores + 1):
    # En cada iteracion se imprime un mensaje de error simulado con el número de errror
    # Utillizamos f-string para insertar dinamicamente el valor de 'i' en el texto
    print(f'[ERROR {i}] Fallo detectado en el sistema de base de datos.')




