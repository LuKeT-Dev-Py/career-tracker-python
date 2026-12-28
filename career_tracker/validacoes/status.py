STATUS_PERMITIDOS = ('enviada', 'entrevista', 'recusada')


# Confere se o status está entre as opções permitidas.
def validar_status(status):
    return status in STATUS_PERMITIDOS


# Remove os espaços das pontas e deixa o status em minúsculas.
def normalizar_status(texto):
    return texto.strip().lower()
