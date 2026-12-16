STATUS_PERMITIDOS = ('enviada', 'entrevista', 'recusada')


def validar_status(status):
    return status in STATUS_PERMITIDOS


def normalizar_status(texto):
    return texto.strip().lower()
