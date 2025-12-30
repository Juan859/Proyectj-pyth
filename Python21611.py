# Pedir la hora inicial
hour = int(input("Time (hours): "))
mins = int(input("Time (minutes): "))

# Pedir la duración del evento
dura = int(input("Event duration (minutes): "))

# Sumar la duración a los minutos
mins = mins + dura

# Convertir minutos extra a horas
hour = hour + (mins // 60)

# Obtener los minutos restantes
mins = mins % 60

# Ajustar las horas al formato 0–23
hour = hour % 24

# Mostrar el resultado
print(hour, ":", mins, sep="")
