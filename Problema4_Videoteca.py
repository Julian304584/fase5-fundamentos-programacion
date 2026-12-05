"""
UNAD - Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Anexo 4 - Problema 4: Videoteca digital

Cada película se almacena como:
[Título, Año de lanzamiento, Calificación (1 a 10), Género]
"""

def contar_titulos_que_cumplen(videoteca, calificacion_minima, anio_limite):
    """Retorna cuántos títulos cumplen simultáneamente los dos criterios."""
    contador = 0

    for pelicula in videoteca:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


def mostrar_catalogo(videoteca):
    """Presenta los títulos registrados en la matriz."""
    print("\nCATÁLOGO DE LA VIDEOTECA")
    print("-" * 68)
    print(f"{'Título':<23}{'Año':<9}{'Calificación':<15}{'Género'}")
    print("-" * 68)

    for pelicula in videoteca:
        print(f"{pelicula[0]:<23}{pelicula[1]:<9}"
              f"{pelicula[2]:<15.1f}{pelicula[3]}")


def main():
    # Matriz de siete títulos (cumple el mínimo solicitado en el anexo).
    videoteca = [
        ["La ruta perdida", 2021, 8.5, "Aventura"],
        ["Horizonte", 2019, 9.0, "Drama"],
        ["Código perdido", 2022, 7.5, "Ciencia ficción"],
        ["Mundo azul", 2020, 8.0, "Animación"],
        ["Sombras", 2023, 8.9, "Suspenso"],
        ["Aventura final", 2018, 7.8, "Acción"],
        ["El último viaje", 2020, 7.9, "Drama"]
    ]

    # Parámetros de ejemplo; pueden cambiarse según el criterio elegido.
    calificacion_minima = 8.0
    anio_limite = 2020

    mostrar_catalogo(videoteca)

    total = contar_titulos_que_cumplen(
        videoteca, calificacion_minima, anio_limite
    )

    print("\nCRITERIOS APLICADOS")
    print(f"Calificación mínima: {calificacion_minima}")
    print(f"Año de lanzamiento mínimo: {anio_limite}")
    print("\nRESULTADO")
    print(f"Total de títulos que cumplen ambos criterios: {total}")


if __name__ == "__main__":
    main()
