rutas = {
    "Portal Norte": [("Suba", 7), ("Calle 100", 5)],
    "Suba": [("Centro", 4)],
    "Calle 100": [("Centro", 6)],
    "Centro": [("Sur", 3), ("Terminal", 9)],
    "Sur": [("Terminal", 4)],
    "Terminal": []
}

import heapq

def heuristica(nodo, objetivo):
    return 1

def a_estrella(grafo, inicio, objetivo):
    cola = []
    heapq.heappush(cola, (0, inicio))
    
    costos = {inicio: 0}
    padres = {inicio: None}
    credits
    while cola:
        costo_actual, nodo_actual = heapq.heappop(cola)
        
        if nodo_actual == objetivo:
            break
        
        for vecino, costo in grafo[nodo_actual]:
            nuevo_costo = costos[nodo_actual] + costo
            
            if vecino not in costos or nuevo_costo < costos[vecino]:
                costos[vecino] = nuevo_costo
                prioridad = nuevo_costo + heuristica(vecino, objetivo)
                heapq.heappush(cola, (prioridad, vecino))
                padres[vecino] = nodo_actual
    
    camino = []
    nodo = objetivo
    while nodo:
        camino.append(nodo)
        nodo = padres[nodo]
    
    return camino[::-1]


# 🚀 EJECUCIÓN DEL PROGRAMA
inicio = "Portal Norte"
destino = "Terminal"

ruta = a_estrella(rutas, inicio, destino)

print("Inicio:", inicio)
print("Destino:", destino)
print("Mejor ruta encontrada:", " -> ".join(ruta))
