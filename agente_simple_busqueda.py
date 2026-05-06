import collections
import time

def busqueda_arboles(problema, frontera):
    estado_inicial = problema['estado_inicial']
    nodo_inicial = crear_nodo(estado_inicial)
    insertar_en_frontera(frontera, nodo_inicial)
    print(f"[BUSQUEDA] Nodo inicial ({estado_inicial}) insertado en la frontera.")
    visitados = set()
    while not frontera_vacia(frontera):
        nodo = borrar_primero(frontera)
        estado = nodo['estado']
        if estado in visitados:
            continue
        visitados.add(estado)
        time.sleep(0.5)
        print(f"[BUSQUEDA] Nodo extraído: {estado} (profundidad {nodo['profundidad']})")
        if problema['test_objetivo'](estado):
            print(f"[BUSQUEDA] ¡Objetivo alcanzado! Estado: {estado}")
            return nodo
        sucesores = expande_nodo(nodo, problema, visitados)
        for s in sucesores:
            insertar_en_frontera(frontera, s)
        print(f"[BUSQUEDA] {len(sucesores)} sucesores agregados a la frontera.")
    print("[BUSQUEDA] Frontera vacía. No se encontró solución.")
    return None

def expande_nodo(nodo, problema, visitados=None):
    estado = nodo['estado']
    sucesores = []
    time.sleep(0.5)
    print(f"[EXPANDIR] Expandiendo nodo: {estado}")
    for accion, resultado in problema['sucesor_fn'](estado):
        if visitados is not None and resultado in visitados:
            continue  
        nuevo_nodo = crear_nodo(
            estado=resultado,
            padre=nodo,
            accion=accion,
            profundidad=nodo['profundidad'] + 1
        )
        sucesores.append(nuevo_nodo)
        time.sleep(0.5)
        print(f"[EXPANDIR] Sucesor generado: {resultado} (acción: {accion})")
    if not sucesores:
        time.sleep(0.5)
        print("[EXPANDIR] No se generaron sucesores.")
    return sucesores

def crear_nodo(estado,padre=None,accion=None, profundidad=0):
    return {
        'estado': estado,
        'padre': padre,
        'accion': accion,
        'profundidad': profundidad
    }

def recorre_mapa(inicial, objetivo, grafo, tecnica):
    estado_actual = inicial
    ciudades_cerradas = []
    plan = None
    plan_final = []
    time.sleep(0.5)
    print(f"[AGENTE] Inicio: {inicial}, Objetivo: {objetivo}")
    while True:
        if estado_actual == objetivo:
            time.sleep(0.5)
            print(f"[AGENTE] ¡ÉXITO! Se ha llegado a {objetivo}.")
            print(f"[AGENTE] Ruta final ejecutada: {plan_final}")
            return 'exito'
        if valida_plan(plan, ciudades_cerradas):
            time.sleep(0.5)
            print("[AGENTE] Plan inválido o inexistente. Replanificando...")
            plan = planificar(estado_actual, objetivo, grafo, ciudades_cerradas, tecnica)
            if plan is None:
                print("[AGENTE] No se encontró ruta posible. FALLO.")
                return 'fallo'
            entrada = input("Introduzca ciudades a cerrar (espacio entre ciudades, Enter para ninguna): ")
            if entrada.strip():
                ciudades_cerradas = entrada.strip().split()
                print(f"[AGENTE] Ciudades cerradas actualizadas: {ciudades_cerradas}")
            else:
                pass
        siguiente = plan[0]
        if ciudad_cerrada(siguiente, ciudades_cerradas):
            print(f"[AGENTE] La ciudad {siguiente} está cerrada. Replanificando...")
            plan = None
            continue
        ejecutar_movimiento(estado_actual, siguiente)
        plan_final.append(siguiente)
        estado_actual = siguiente
        plan = plan[1:]

        entrada = input("¿Desea cerrar alguna ciudad adicional? (espacio entre ciudades, Enter para continuar): ")
        if entrada.strip():
            nuevas_cerradas = entrada.strip().split()
            ciudades_cerradas.extend(nuevas_cerradas)
            ciudades_cerradas = list(set(ciudades_cerradas))
            print(f"[AGENTE] Ciudades cerradas actualizadas: {ciudades_cerradas}")
            if any(c in plan for c in nuevas_cerradas):
                print("[AGENTE] El plan contiene ciudades recién cerradas. Se replanificará en la siguiente iteración.")
                plan = None

    return "fallo"

def valida_plan(plan,ciudades_cerradas):
    if not plan:
        return True
    for ciudad in plan:
        if ciudad_cerrada(ciudad, ciudades_cerradas):
            print(f"[PLAN] Plan inválido: ciudad cerrada detectada -> {ciudad}")
            return True
    return False

def planificar(estado_actual,objetivo,grafo,ciudades_cerradas,tecnica):
    print(f"[PLANIFICAR] Buscando ruta de {estado_actual} a {objetivo}. Ciudades cerradas: {ciudades_cerradas}")
    problema = crear_problema(estado_actual, objetivo, grafo, ciudades_cerradas)
    frontera = crear_frontera_inicial(tecnica)  
    solucion = busqueda_arboles(problema, frontera)
    if solucion is None:
        print("[PLANIFICAR] No se encontró solución.")
        return None
    ruta = extraer_plan(solucion)
    time.sleep(0.5)
    print(f"[PLANIFICAR] Plan encontrado: {ruta}")
    return ruta

def ejecutar_movimiento(origen, destino):
    print(f"[MOVIMIENTO] Moviendo de {origen} a {destino}.")

def ciudad_cerrada(ciudad,cerradas):
    return ciudad in cerradas

def obtener_vecinos_abiertos(estado, grafo,ciudades_cerradas):
    vecinos = []
    if estado not in grafo:
        return vecinos
    for vecino in grafo[estado]:
        if not ciudad_cerrada(vecino, ciudades_cerradas):
            vecinos.append(vecino)
        else:
            print(f"[VECINOS] Omitiendo vecino cerrado: {vecino} (desde {estado})")
    return vecinos

def extraer_plan(nodo_solucion):
    plan = []
    nodo = nodo_solucion
    while nodo['padre'] is not None and nodo['accion'] is not None:
        plan.insert(0, nodo['estado'])
        nodo = nodo['padre']
    print(f"[EXTRAER] Ruta recuperada: {plan}")
    return plan

def crear_problema(estado_inicial,objetivo, grafo,ciudades_cerradas):
    def test_objetivo(estado):
        return estado == objetivo
    def sucesor_fn(estado):
        sucesores = []
        for vecino in obtener_vecinos_abiertos(estado, grafo, ciudades_cerradas):
            sucesores.append((f"ir a {vecino}", vecino))
        return sucesores
    problema = {
        'estado_inicial': estado_inicial,
        'test_objetivo': test_objetivo,
        'sucesor_fn': sucesor_fn
    }
    return problema

def crear_frontera_inicial(tecnica):
    time.sleep(0.5)
    print(f"[FRONTERA] Creada frontera vacía de tipo: {tecnica}")
    return {
        "datos": [],
        "tipo": tecnica
    }

def insertar_en_frontera(frontera, nodo):
    frontera["datos"].append(nodo)  

def borrar_primero(frontera):
    if not frontera["datos"]:
        raise IndexError("Frontera vacia")
    if frontera["tipo"] == "bfs":
        return frontera["datos"].pop(0)   # FIFO
    elif frontera["tipo"] == "dfs":
        return frontera["datos"].pop()    # LIFO
    else:
        raise ValueError("Tecnica no soportada")

def frontera_vacia(frontera):
    return len(frontera["datos"]) == 0

if __name__ == "__main__":
    rumania_grafo = {
        "Arad":             ["Zerind", "Timisoara", "Sibiu"], 
        "Zerind":           ["Oradea", "Arad"], 
        "Timisoara":        ["Arad", "Lugoj"], 
        "Sibiu":            ["Arad", "Oradea", "Fagaras", "Rimnicu Vilcea"], 
        "Oradea":           ["Sibiu", "Zerind"], 
        "Lugoj":            ["Timisoara", "Mehadia"], 
        "Fagaras":          ["Sibiu", "Bucharest"], 
        "Rimnicu Vilcea":   ["Sibiu", "Pitesti", "Craiova"], 
        "Mehadia":          ["Lugoj", "Dobreta"], 
        "Dobreta":          ["Mehadia", "Craiova"], 
        "Craiova":          ["Dobreta", "Rimnicu Vilcea", "Pitesti"], 
        "Pitesti":          ["Rimnicu Vilcea", "Craiova", "Bucharest"], 
        "Bucharest":        ["Fagaras", "Pitesti", "Giurgiu", "Urziceni"], 
        "Giurgiu":          ["Bucharest"],
        "Urziceni" :        ["Bucharest", "Hirsova", "Vaslui"],
        "Hirsova" :         ["Urziceni","Eforie"],
        "Vaslui" :          ["Iasi", "Urziceni"],
        "Iasi" :            ["Vaslui", "Neamt"],
        "Neamt" :           ["Iasi"]

}
    tecnica = input("Que tipo de busqueda se usara?: ")
    resultado = recorre_mapa("Arad", "Fagaras", rumania_grafo,tecnica)
    print("Resultado final:", resultado)