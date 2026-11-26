import networkx as nx
import matplotlib.pyplot as plt

from matplotlib.patches import Patch
from vertice import Vertice

class Grafo:

    def __init__(self):

        self.vertices = {}

        # Modelo no dirigido de NetworkX
        self.modelo = nx.Graph()

    # =====================================
    # CONSTRUCCION DEL GRAFO
    # =====================================

    def agregar_vertice(self, identificador):

        if identificador not in self.vertices:

            self.vertices[identificador] = Vertice(
                identificador
            )

            self.modelo.add_node(identificador)

    def agregar_arista(self, origen, destino, peso):

        if not isinstance(peso, int) or isinstance(peso, bool) or peso <= 0:
            raise ValueError("El peso debe ser un entero positivo")

        if origen == destino:
            raise ValueError("No se permiten lazos en este modelo")

        self.agregar_vertice(origen)
        self.agregar_vertice(destino)

        v1 = self.vertices[origen]
        v2 = self.vertices[destino]

        # Conexion no dirigida
        v1.agregar_vecino(v2, peso)
        v2.agregar_vecino(v1, peso)

        # Sincronizar con NetworkX
        self.modelo.add_edge(
            origen,
            destino,
            weight=peso
        )

    @property
    def cardinalidad(self):

        return len(self.vertices)

    @property
    def cantidad_aristas(self):

        return self.modelo.number_of_edges()

    def mostrar_grafo(self):

        for vertice in self.vertices.values():

            conexiones = [
                f"{v.id}({peso})"
                for v, peso in vertice.vecinos.items()
            ]

            print(
                f"{vertice.id}: {', '.join(conexiones)}"
            )

    # =====================================
    # VISUALIZACION DEL GRAFO
    # =====================================

    def dibujar_grafo(
        self,
        titulo="Topologia de red",
        mostrar_pesos=True
    ):

        posiciones = nx.spring_layout(
            self.modelo,
            seed=42
        )

        plt.figure(figsize=(14, 10))

        nx.draw(
            self.modelo,
            posiciones,
            with_labels=True,
            node_color="skyblue",
            node_size=900,
            font_weight="bold",
            edge_color="gray",
            width=1.5
        )

        if mostrar_pesos:

            pesos = nx.get_edge_attributes(
                self.modelo,
                "weight"
            )

            nx.draw_networkx_edge_labels(
                self.modelo,
                posiciones,
                edge_labels=pesos,
                font_size=8
            )

        plt.title(titulo, fontsize=16)
        plt.axis("off")
        plt.tight_layout()
        plt.show()

    # =====================================
    # ANALISIS DE PLANARIDAD
    # =====================================

    def analizar_planaridad(self):

        es_plano, certificado = nx.check_planarity(
            self.modelo,
            counterexample=True
        )

        print("\n===== ANALISIS DE PLANARIDAD =====")

        if es_plano:

            print("La topologia ES PLANA")

            posiciones = nx.planar_layout(
                self.modelo
            )

        else:

            print("La topologia NO ES PLANA")

            print(
                "Se encontro un contraejemplo "
                "de Kuratowski."
            )

            print(
                "Vertices del contraejemplo:",
                list(certificado.nodes())
            )

            print(
                "Aristas del contraejemplo:",
                list(certificado.edges())
            )

            posiciones = nx.spring_layout(
                self.modelo,
                seed=42
            )

        plt.figure(figsize=(13, 9))

        nx.draw(
            self.modelo,
            posiciones,
            with_labels=True,
            node_color="skyblue",
            node_size=850,
            font_weight="bold",
            edge_color="gray"
        )

        estado = "PLANA" if es_plano else "NO PLANA"

        plt.title(
            f"Analisis de planaridad: {estado}"
        )

        plt.axis("off")
        plt.show()

        return es_plano, certificado

    # =====================================
    # VERIFICACION DEL SUBGRAFO K3,3
    # =====================================

    def verificar_k33(self):

        conjunto_a = [
            "V02", "V03", "V06"
        ]

        conjunto_b = [
            "V13", "V15", "V21"
        ]

        existe = all(
            self.modelo.has_edge(a, b)
            for a in conjunto_a
            for b in conjunto_b
        )

        print("\n===== VERIFICACION K3,3 =====")

        print("Existe K3,3:", existe)

        if existe:

            print(
                "El grafo contiene un subgrafo K3,3."
            )

            print(
                "Por el teorema de Kuratowski, "
                "el grafo no es plano."
            )

            k33 = nx.complete_bipartite_graph(
                3, 3
            )

            mapeo = {
                0: "V02",
                1: "V03",
                2: "V06",
                3: "V13",
                4: "V15",
                5: "V21"
            }

            k33 = nx.relabel_nodes(
                k33,
                mapeo
            )

            posiciones = nx.bipartite_layout(
                k33,
                conjunto_a
            )

            plt.figure(figsize=(9, 6))

            colores = [
                "royalblue" if v in conjunto_a
                else "limegreen"
                for v in k33.nodes()
            ]

            nx.draw(
                k33,
                posiciones,
                with_labels=True,
                node_color=colores,
                node_size=1400,
                font_weight="bold",
                edge_color="black",
                width=1.8
            )

            plt.title("Subgrafo K3,3")
            plt.axis("off")
            plt.show()

        return existe

    # =====================================
    # COLOREADO LARGEST FIRST
    # =====================================

    def colorear_largest_first(self):

        orden = sorted(
            self.vertices.values(),
            key=lambda v: (-v.grado, v.id)
        )

        colores = {}

        for vertice in orden:

            usados = {
                colores[vecino.id]
                for vecino in vertice.vecinos
                if vecino.id in colores
            }

            color = 1

            while color in usados:
                color += 1

            colores[vertice.id] = color

        return colores

    # =====================================
    # COLOREADO SMALLEST LAST
    # =====================================

    def colorear_smallest_last(self):

        restantes = set(
            self.vertices.keys()
        )

        orden_eliminacion = []

        # Fase 1: eliminacion
        while restantes:

            vertice = min(
                restantes,
                key=lambda v: (
                    sum(
                        vecino.id in restantes
                        for vecino in self.vertices[v].vecinos
                    ),
                    v
                )
            )

            orden_eliminacion.append(vertice)

            restantes.remove(vertice)

        # Fase 2: coloreado inverso
        orden = orden_eliminacion[::-1]

        colores = {}

        for identificador in orden:

            vertice = self.vertices[identificador]

            usados = {
                colores[vecino.id]
                for vecino in vertice.vecinos
                if vecino.id in colores
            }

            color = 1

            while color in usados:
                color += 1

            colores[identificador] = color

        return colores

    # =====================================
    # VERIFICACION DEL COLOREADO
    # =====================================

    def verificar_coloreado(self, colores):

        conflictos = []

        for origen, destino in self.modelo.edges():

            if colores[origen] == colores[destino]:

                conflictos.append(
                    (origen, destino)
                )

        print("\n===== VERIFICACION DE COLOREADO =====")

        if conflictos:

            print("Existen conflictos:")
            print(conflictos)

            return False

        print("No existen conflictos.")
        print("Asignacion valida.")

        return True

    # =====================================
    # GUARDAR CANALES EN LOS VERTICES
    # =====================================

    def guardar_canales(self, colores):

        for identificador, canal in colores.items():

            self.vertices[identificador].canal = canal

    # =====================================
    # VISUALIZAR COLOREADO
    # =====================================

    def dibujar_coloreado(
        self,
        colores,
        titulo="Coloreado de vertices"
    ):

        paleta = {
            1: "royalblue",
            2: "limegreen",
            3: "orange",
            4: "purple",
            5: "tomato",
            6: "gold"
        }

        posiciones = nx.spring_layout(
            self.modelo,
            seed=42
        )

        colores_nodos = [
            paleta.get(colores[v], "gray")
            for v in self.modelo.nodes()
        ]

        plt.figure(figsize=(14, 10))

        nx.draw(
            self.modelo,
            posiciones,
            with_labels=True,
            node_color=colores_nodos,
            node_size=900,
            font_weight="bold",
            edge_color="gray"
        )

        pesos = nx.get_edge_attributes(
            self.modelo,
            "weight"
        )

        nx.draw_networkx_edge_labels(
            self.modelo,
            posiciones,
            edge_labels=pesos,
            font_size=8
        )

        cantidad = len(set(colores.values()))

        leyenda = [
            Patch(
                facecolor=paleta[c],
                label=f"Canal {c}"
            )
            for c in sorted(set(colores.values()))
        ]

        plt.legend(
            handles=leyenda,
            loc="upper right"
        )

        plt.title(
            f"{titulo} - {cantidad} canales"
        )

        plt.axis("off")
        plt.tight_layout()
        plt.show()