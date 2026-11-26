import heapq


def dijkstra(grafo, origen):

    if origen not in grafo.vertices:
        raise ValueError(
            f"El vertice {origen} no existe"
        )

    # Reiniciar los vertices
    for vertice in grafo.vertices.values():
        vertice.reiniciar()

    inicio = grafo.vertices[origen]

    inicio.distancia = 0

    cola = [
        (0, inicio.id)
    ]

    while cola:

        distancia, identificador = heapq.heappop(
            cola
        )

        actual = grafo.vertices[identificador]

        if actual.visitado:
            continue

        actual.visitado = True

        # Examinar vecinos
        for vecino, peso in actual.vecinos.items():

            nueva_distancia = (
                actual.distancia + peso
            )

            if nueva_distancia < vecino.distancia:

                vecino.distancia = nueva_distancia

                vecino.anterior = actual

                heapq.heappush(
                    cola,
                    (
                        nueva_distancia,
                        vecino.id
                    )
                )

    return grafo.vertices


def obtener_ruta(grafo, destino):

    if destino not in grafo.vertices:
        raise ValueError(
            f"El vertice {destino} no existe"
        )

    actual = grafo.vertices[destino]

    if actual.distancia == float('inf'):
        return []

    ruta = []

    while actual is not None:

        ruta.append(actual.id)

        actual = actual.anterior

    return ruta[::-1]


def mostrar_resultados(grafo):

    print("\n===== RUTAS MINIMAS DESDE V10 =====")

    for identificador in sorted(grafo.vertices):

        vertice = grafo.vertices[identificador]

        ruta = obtener_ruta(
            grafo,
            identificador
        )

        print(
            f"{identificador} | "
            f"Latencia: {vertice.distancia} | "
            f"Grado: {vertice.grado} | "
            f"Ruta: {' -> '.join(ruta) if ruta else 'Sin ruta'}"
        )