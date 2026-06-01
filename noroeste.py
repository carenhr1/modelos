import numpy as np

def esquina_noroeste(oferta, demanda, costos):
    # Copiamos para no modificar las listas originales
    oferta = list(oferta)
    demanda = list(demanda)

    m, n = len(oferta), len(demanda)

    # Matriz de resultados: cuánto se envía de cada origen a cada destino
    asignacion = np.zeros((m, n))
    pasos = []

    # Empezamos en la esquina superior izquierda (noroeste)
    i, j = 0, 0

    while i < m and j < n:
        # Asignamos lo máximo posible sin exceder oferta ni demanda
        cantidad = min(oferta[i], demanda[j])
        asignacion[i][j] = cantidad
        pasos.append((i, j, cantidad))

        # Descontamos lo que acabamos de asignar
        oferta[i]  -= cantidad
        demanda[j] -= cantidad

        # Avanzamos: si agotamos la oferta, bajamos de fila; si agotamos la demanda, avanzamos columna
        if oferta[i] == 0 and j < n - 1:
            i += 1
        elif demanda[j] == 0 and i < m - 1:
            j += 1
        elif oferta[i] == 0:
            i += 1
        else:
            j += 1

    # Costo total = suma de (unidades asignadas × costo unitario) en cada celda
    costo_total = float(np.sum(asignacion * np.array(costos)))
    return asignacion, costo_total, pasos