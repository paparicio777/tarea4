#Pedro Aparicio Herrera - 250243
#Generos

hombres = 0
mujeres = 0
edadpromh = 0
edadpromm = 0
edadpromg = 0
edadgh = 0
edadgm = 0
usuarios_validos = 0
usuarios_invalidos = 0
edadmenorh = float('inf')
edadmayorh = float('-inf')
edadmenorm = float('inf')
edadmayorm = float('-inf')
edadmenorg = float('inf')
edadmayorg = float('-inf')

print("Ingrese el genero de 5 usuarios, H para hombre, M para mujer : ")

while usuarios_validos < 5:
    genero = input(f"Ingrese el genero del usuario {usuarios_validos + 1}: ").upper()

    if genero == 'H':
        edadh = int(input("Cual es la edad: "))
        edadgh += edadh
        hombres += 1
        usuarios_validos += 1
        
        if edadh < edadmenorh:
            edadmenorh = edadh
        if edadh > edadmayorh:
            edadmayorh = edadh
            
        if edadh < edadmenorg:
            edadmenorg = edadh
        if edadh > edadmayorg:
            edadmayorg = edadh

    elif genero == 'M':
        edadm = int(input("Cual es la edad: "))
        edadgm += edadm
        mujeres += 1
        usuarios_validos += 1
        
        if edadm < edadmenorm:
            edadmenorm = edadm
        if edadm > edadmayorm:
            edadmayorm = edadm
            
        if edadm < edadmenorg:
            edadmenorg = edadm
        if edadm > edadmayorg:
            edadmayorg = edadm
            
    else:
        usuarios_invalidos += 1
        print("Entrada invalida, ingrese H para hombre y M para mujer")
    
if hombres > 0:
    edadpromh = edadgh / hombres

if mujeres > 0:
    edadpromm = edadgm / mujeres

total_usuarios = hombres + mujeres

if total_usuarios > 0:
    edadpromg = (edadgh + edadgm) / total_usuarios

print("\nResultados:")
print(f"Hombres: {hombres}")
print(f"Edad promedio en Hombres: {edadpromh}")
if hombres > 0:
    print(f"La edad menor en Hombres fue: {edadmenorh}")
    print(f"La edad mayor en Hombres fue: {edadmayorh}")
else:
    print("No se registraron hombres.")

print(f"\nMujeres: {mujeres}")
print(f"Edad promedio en Mujeres: {edadpromm}")
if mujeres > 0:
    print(f"La edad menor en Mujeres fue: {edadmenorm}")
    print(f"La edad mayor en Mujeres fue: {edadmayorm}")
else:
    print("No se registraron mujeres.")

print(f"\nLa edad promedio entre Hombres y Mujeres es: {edadpromg}")
if total_usuarios > 0:
    print(f"La edad menor en General fue: {edadmenorg}")
    print(f"La edad mayor en General fue: {edadmayorg}")
else:
    print("No se registraron usuarios validos.")
    
print(f"Intentos invalidos: {usuarios_invalidos}")
