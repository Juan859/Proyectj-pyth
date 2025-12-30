# Step 1: crear la lista vacía
Beatles = []

print("Step 1:", Beatles)

# Step 2: agregar a los miembros
Beatles.append("John Lennon")
Beatles.append("Paul McCartney")
Beatles.append("George Harrison")

print("Step 2:", Beatles)

# Step 3: pedir dos nuevos miembros a eliminar
for member in range(2):
    Beatles.append(input("Band member: "))

print("Step 3:", Beatles)

# Step 4: eliminar a los dos últimos miembros
del Beatles[-1]
del Beatles[-1]

print("Step 4:", Beatles)

# Step 5: insertar a Ringo Starr al inicio
Beatles.insert(0, "Ringo Starr")

print("Step 5:", Beatles)

# Probar la longitud de la lista
print("The Fab", len(Beatles))
