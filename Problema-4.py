# Curso: Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
# Estudiante: Ricardo David Vega Villarreal
# Problema 4: Catálogo de videoteca digital


def contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite):
    """
    Recorre la matriz del catálogo y cuenta cuántos títulos cumplen
    simultáneamente con la calificación mínima y el año de lanzamiento límite.
    """
    contador = 0

    for titulo in catalogo:
        calificacion = titulo[2]
        anio_lanzamiento = titulo[1]

        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            contador += 1

    return contador


def mostrar_reporte(catalogo, umbral_calificacion, anio_limite, total_cumplen):
    """
    Muestra el catálogo completo y el resultado del conteo según los criterios.
    """
    print("=" * 65)
    print("REPORTE DE CATÁLOGO - VIDEOTECA DIGITAL")
    print("=" * 65)
    print(
        f"{'Título':<25} | {'Año':<6} | {'Calificación':<12} | {'Género':<15}"
    )
    print("-" * 65)

    for fila in catalogo:
        print(f"{fila[0]:<25} | {fila[1]:<6} | {fila[2]:<12.1f} | {fila[3]:<15}")

    print("=" * 65)
    print(f"Criterios evaluados:")
    print(f"  - Calificación mínima: {umbral_calificacion}")
    print(f"  - Año de lanzamiento mínimo: {anio_limite}")
    print("-" * 65)
    print(
        f"Total de títulos que cumplen con ambos criterios: {total_cumplen}"
    )
    print("=" * 65)


def main():
    # Matriz con 8 títulos (cumple el requisito mínimo de 7 títulos)
    # Formato por fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.6, "Drama"],
        ["Interestelar", 2014, 9.0, "Ciencia Ficción"],
        ["Spider-Man: Across", 2023, 8.7, "Animación"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["The Batman", 2022, 7.9, "Acción"],
        ["Intensamente 2", 2024, 8.1, "Animación"],
        ["Origen", 2010, 8.8, "Suspenso"],
    ]

    # Criterios definidos de popularidad y actualidad
    umbral_calificacion = 8.5
    anio_limite = 2022

    # Llamado a la función de conteo
    total = contar_titulos_destacados(
        catalogo_videoteca, umbral_calificacion, anio_limite
    )

    # Salida de resultados
    mostrar_reporte(
        catalogo_videoteca, umbral_calificacion, anio_limite, total
    )


if __name__ == "__main__":
    main()