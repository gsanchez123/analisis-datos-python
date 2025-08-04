# Abrir y leer el archivo
with open("ventass.txt", "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines()

# Mostrar la cantidad de líneas y las primeras 5
print(f"Total de líneas: {len(lineas)}")
print("Primeras 5 líneas:")
for linea in lineas[:5]:
    print(linea.strip())
# Abrimos el archivo
with open("ventass.txt", "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines()

# Mostramos las primeras líneas
print("Primeras 5 líneas del archivo:")
for linea in lineas[:5]:
    print(linea.strip())
# Separar cada línea en partes
for linea in lineas[:5]:
    partes = linea.strip().split(",")
    print(partes)
total_vendido = 0

for linea in lineas:
    partes = linea.strip().split(",")
    if len(partes) == 5:  # Asegurarnos que tenga 5 columnas
        try:
            total = int(partes[4])
            total_vendido += total
        except ValueError:
            print("Error al convertir esta línea:", partes)

print(f"💰 Total vendido: ${total_vendido}")
