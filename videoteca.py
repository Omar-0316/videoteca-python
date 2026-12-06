# 1. Funcion modular que cuenta los titulos segun los criterios
def contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite):
    contador = 0

    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]
        # Lógica de negocio: cumplir ambas condiciones simultáneamente
        if calificacion >= umbral_calificacion and anio >=anio_limite:
            contador += 1

    return contador

# 2. creacion de la matriz con 7 titulos [Título, Año, Calificacion Género]
videoteca = [
    ["Dune: Parte Dos", 2024, 8.8,"Ciencia Ficción"],
    ["El Padrino", 1972, 9.2, "Drama"],
    ["Oppenheimer", 2023, 8.4, "Biografía"],
    ["Matrix", 1999, 8.7, "Ciencia Ficción"],
    ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
    ["Spider-Man: Across the Spider-Verse", 2023, 8.6, "Animación"],
    ["Flash", 2023, 6.7, "Acción"]
]

# 3. Definición de criterios
calificacion_minima = 8.5
anio_minimo = 2020

# 4. Llaado a la función y salida por pantalla
total = contar_titulos_destacados(videoteca, calificacion_minima, anio_minimo)

print(f"Criterios: Calificación >= {calificacion_minima} y Año >= {anio_minimo}")
print(f"Total de títulos que cumplen con ambos criterios: {total}")
