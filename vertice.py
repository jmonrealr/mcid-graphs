class Vertice:

    def __init__(self, identificador):

        self.id = identificador

        # Diccionario de vecinos: {Vertice: peso}
        self.vecinos = {}

        # Atributos para Dijkstra
        self.distancia = float('inf')
        self.anterior = None
        self.visitado = False

        # Canal de comunicacion
        self.canal = None

    def agregar_vecino(self, vertice, peso):

        if not isinstance(peso, int) or isinstance(peso, bool) or peso <= 0:
            raise ValueError("El peso debe ser un entero positivo")

        self.vecinos[vertice] = peso

    @property
    def grado(self):

        return len(self.vecinos)

    @property
    def peso_total(self):

        return sum(self.vecinos.values())

    def reiniciar(self):

        self.distancia = float('inf')
        self.anterior = None
        self.visitado = False

    def __str__(self):

        return (
            f"Vertice: {self.id} | "
            f"Grado: {self.grado} | "
            f"Peso total: {self.peso_total} | "
            f"Canal: {self.canal}"
        )
