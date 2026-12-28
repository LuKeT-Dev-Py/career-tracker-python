# Limpa o texto do cargo e retorna None se ele ficar em branco.
def preparar_cargo(texto):
    texto = texto.strip()
    if texto == '':
        return None
    else:
        return texto

