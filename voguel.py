import numpy as np

def calcular_penalidad_fila(i, costos, col_activa, demanda, n):
    # Recogemos los costos disponibles en esta fila (solo columnas aún activas con demanda)
    vals = sorted(costos[i][j] for j in range(n) if col_activa[j] and demanda[j] > 0)

    # La penalidad es la diferencia entre el SEGUNDO y PRIMER/ menor costo:
    # representa "cuánto perdemos" si no elegimos la celda más barata
    if len(vals) >= 2:
        return vals[1] - vals[0]

    # Si solo hay un costo disponible, esa es la penalidad (no hay alternativa)
    return vals[0] if vals else 0


def calcular_penalidad_col(j, costos, fila_activa, oferta, m):
    # Misma lógica que la fila, pero recorriendo verticalmente la columna j
    vals = sorted(costos[i][j] for i in range(m) if fila_activa[i] and oferta[i] > 0)

    if len(vals) >= 2:
        return vals[1] - vals[0]

    return vals[0] if vals else 0


def seleccionar_celda(pen_filas, pen_cols, costos, fila_activa, col_activa, oferta, demanda, m, n):
    max_f = max(pen_filas)
    max_c = max(pen_cols)
 
    if max_f >= max_c:
        # La fila con mayor penalidad "urge más": asignamos en su celda de menor costo
        i = pen_filas.index(max_f)
        j = min(
            (j for j in range(n) if col_activa[j] and demanda[j] > 0),
            key=lambda j: costos[i][j]
        )
    else:
        # La columna con mayor penalidad urge más: asignamos en su fila de menor costo
        j = pen_cols.index(max_c)
        i = min(
            (i for i in range(m) if fila_activa[i] and oferta[i] > 0),
            key=lambda i: costos[i][j]
        )
    return i, j


def vogel(oferta, demanda, costos):
    # Copiamos todo para no mutar los datos originales
    oferta  = list(oferta)
    demanda = list(demanda)
    costos  = [list(row) for row in costos]

    m, n = len(oferta), len(demanda)
    asignacion = np.zeros((m, n))
    pasos = []
    INF = float('inf')

    # Banderas para saber qué filas/columnas siguen teniendo disponibilidad
    fila_activa = [True] * m
    col_activa  = [True] * n

    total_asignado  = 0
    total_requerido = sum(demanda)

    while total_asignado < total_requerido:

        # 1. Calcular penalidades — filas y columnas inactivas reciben -INF
        #    para que nunca sean elegidas como la de mayor penalidad
        pen_filas = [
            calcular_penalidad_fila(i, costos, col_activa, demanda, n)
            if fila_activa[i] and oferta[i] > 0 else -INF
            for i in range(m)
        ]
        pen_cols = [
            calcular_penalidad_col(j, costos, fila_activa, oferta, m)
            if col_activa[j] and demanda[j] > 0 else -INF
            for j in range(n)
        ]

        # 2. Elegir la celda donde la "urgencia" (penalidad máxima) es mayor
        i, j = seleccionar_celda(pen_filas, pen_cols, costos,
                                  fila_activa, col_activa, oferta, demanda, m, n)

        # 3. Asignar todo lo posible sin exceder oferta ni demanda
        cantidad = min(oferta[i], demanda[j])
        asignacion[i][j] += cantidad
        pasos.append((i, j, cantidad))

        # 4. Descontar lo asignado de ambos lados
        oferta[i]  -= cantidad
        demanda[j] -= cantidad
        total_asignado += cantidad

        # 5. Si una fila u columna se agotó, marcarla inactiva para las próximas iteraciones
        if oferta[i]  == 0: fila_activa[i] = False
        if demanda[j] == 0: col_activa[j]  = False

    # Costo total = producto punto entre asignaciones y costos, sumado
    costo_total = float(np.sum(asignacion * np.array(costos)))
    return asignacion, costo_total, pasos