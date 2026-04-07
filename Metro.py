from collections import deque

class GrafoMetro:
    def __init__(self, grafo):
        self.grafo = grafo

    def ruta_minima(self, origen, destino):
        if origen not in self.grafo or destino not in self.grafo:
            return None

        cola = deque([[origen]])
        visitados = set([origen])

        while cola:
            camino = cola.popleft()
            nodo_actual = camino[-1]

            if nodo_actual == destino:
                return camino

            for vecino in self.grafo[nodo_actual]:
                if vecino not in visitados:
                    visitados.add(vecino)
                    cola.append(camino + [vecino])

        return None


# Grafo del metro
metro = {
    "Portal Norte": ["Toberin"],
    "Toberin": ["Portal Norte", "Calle 142"],
    "Calle 142": ["Toberin", "Calle 127"],
    "Calle 127": ["Calle 142", "Pepe Sierra", "Alcala"],
    "Pepe Sierra": ["Calle 127", "Niza"],
    "Alcala": ["Calle 127", "Calle 100"],
    "Niza": ["Pepe Sierra", "Calle 100"],
    "Calle 100": ["Alcala", "Niza", "Virrey"],
    "Virrey": ["Calle 100", "Centro"],
    "Centro": ["Virrey", "Portal Sur"],
    "Portal Sur": ["Centro"]
}

grafo = GrafoMetro(metro)

# Inputs del usuario
origen = input("Ingrese estación de origen: ")
destino = input("Ingrese estación de destino: ")

# Buscar ruta
ruta = grafo.ruta_minima(origen, destino)

# Resultado
if ruta:
    print("Ruta encontrada:")
    print(" → ".join(ruta))
else:
    print("No se encontró una ruta válida")