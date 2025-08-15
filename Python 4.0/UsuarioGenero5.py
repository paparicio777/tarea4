

# Inicializar variables
usuarios_validos = 0
hombres = 0
mujeres = 0
suma_edades = 0

# Variables para controlar la menor y mayor edad
menor_edad = None
genero_menor = ""
mayor_edad = None
genero_mayor = ""

# Mientras no se registren 5 usuarios válidos
while usuarios_validos < 5:
    genero = input(f"Ingrese el género del usuario {usuarios_validos + 1} (H/M): ").strip().upper()
    
    if genero in ('H', 'M'):
        # Pedir edad y validar
        while True:
            try:
                edad = int(input("Ingrese la edad: "))
                if edad > 0:
                    break
                else:
                    print("La edad debe ser mayor a 0.")
            except ValueError:
                print("Por favor, ingrese un número válido.")

        # Acumular datos
        if genero == 'H':
            hombres += 1
        else:
            mujeres += 1
        
        suma_edades += edad
        usuarios_validos += 1

        # Actualizar menor edad
        if menor_edad is None or edad < menor_edad:
            menor_edad = edad
            genero_menor = genero

        # Actualizar mayor edad
        if mayor_edad is None or edad > mayor_edad:
            mayor_edad = edad
            genero_mayor = genero

    else:
        print("Entrada inválida. Por favor, ingrese 'H' para hombre o 'M' para mujer.")

# Calcular promedio de edad
promedio_edad = suma_edades / usuarios_validos

# Imprimir los resultados
print("\nResultados:")
print(f"Hombres: {hombres}")
print(f"Mujeres: {mujeres}")
print(f"Promedio de edad general: {promedio_edad:.2f} años")

# Mostrar menor y mayor edad con género
print(f"Menor edad: {menor_edad} años (Género: {'Hombre' if genero_menor == 'H' else 'Mujer'})")
print(f"Mayor edad: {mayor_edad} años (Género: {'Hombre' if genero_mayor == 'H' else 'Mujer'})")
