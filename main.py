import csv
from pathlib import Path

from algoritmo import dijkstra, mostrar_resultados
from grafo import Grafo


ARCHIVO_CSV = Path(__file__).resolve().parent / "resources" / "comunicaciones.csv"


def cargar_datos(ruta):
    """Lee las aristas origen,destino,peso desde un archivo CSV."""
    with ruta.open("r", newline="", encoding="utf-8-sig") as archivo:
        lector = csv.DictReader(archivo)
        columnas = {columna.strip() for columna in (lector.fieldnames or [])}
        requeridas = {"origen", "destino", "peso"}
        if not requeridas.issubset(columnas):
            raise ValueError("El CSV debe incluir las columnas origen,destino,peso")

        datos = []
        for numero_fila, fila in enumerate(lector, start=2):
            try:
                origen = (fila.get("origen") or "").strip()
                destino = (fila.get("destino") or "").strip()
                peso = int((fila.get("peso") or "").strip())
                if not origen or not destino:
                    raise ValueError("origen y destino no pueden estar vacíos")
                datos.append((origen, destino, peso))
            except (TypeError, ValueError) as error:
                raise ValueError(f"Fila {numero_fila} inválida: {error}") from error

    if not datos:
        raise ValueError("El archivo CSV no contiene aristas")
    return datos


def ejecutar_analisis(datos):
    red = Grafo()
    for origen, destino, peso in datos:
        red.agregar_arista(origen, destino, peso)

    print("\n================================")
    print("      CASO DE ESTUDIO: RED")
    print("================================")
    print("Vertices:", red.cardinalidad)
    print("Aristas:", red.cantidad_aristas)

    red.mostrar_grafo()
    red.dibujar_grafo(titulo="Topologia original de la red")

    dijkstra(red, "V10")
    mostrar_resultados(red)

    red.analizar_planaridad()
    red.verificar_k33()

    print("\n================================")
    print("       LARGEST FIRST")
    print("================================")
    colores_lf = red.colorear_largest_first()
    for vertice, canal in sorted(colores_lf.items()):
        print(f"{vertice} -> Canal {canal}")
    valido_lf = red.verificar_coloreado(colores_lf)
    cantidad_lf = len(set(colores_lf.values()))

    print("\n================================")
    print("       SMALLEST LAST")
    print("================================")
    colores_sl = red.colorear_smallest_last()
    for vertice, canal in sorted(colores_sl.items()):
        print(f"{vertice} -> Canal {canal}")
    valido_sl = red.verificar_coloreado(colores_sl)
    cantidad_sl = len(set(colores_sl.values()))

    print("\n================================")
    print("       COMPARACION")
    print("================================")
    print("Largest First:", cantidad_lf, "canales")
    print("Smallest Last:", cantidad_sl, "canales")
    print("Largest First valida:", valido_lf)
    print("Smallest Last valida:", valido_sl)

    red.dibujar_coloreado(colores_lf, "Coloreado Largest First")
    red.dibujar_coloreado(colores_sl, "Coloreado Smallest Last")

    if valido_lf and valido_sl:
        if cantidad_lf <= cantidad_sl:
            red.guardar_canales(colores_lf)
            print("\nEstrategia seleccionada: Largest First")
        else:
            red.guardar_canales(colores_sl)
            print("\nEstrategia seleccionada: Smallest Last")

    print("\n===== CANALES FINALES POR VERTICE =====")
    for identificador in sorted(red.vertices):
        print(red.vertices[identificador])


def main():
    try:
        datos = cargar_datos(ARCHIVO_CSV)
        print(f"Archivo leído: {ARCHIVO_CSV}")
        print(f"Aristas cargadas: {len(datos)}")
        ejecutar_analisis(datos)
    except (OSError, ValueError) as error:
        print(f"No se pudo cargar el grafo: {error}")


if __name__ == "__main__":
    main()
