import secrets

def numero_aleatorio_seguro(minimo, maximo):
    return secrets.randbelow(maximo - minimo + 1) + minimo

def id_aleatorio(cifras=5):
    return ''.join(str(numero_aleatorio_seguro(0, 9)) for _ in range(cifras))