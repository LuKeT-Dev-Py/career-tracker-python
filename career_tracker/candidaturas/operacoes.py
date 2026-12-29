import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from career_tracker.validacoes.status import validar_status, normalizar_status


# Mostra a empresa, o cargo e o status da candidatura.
def exibir_candidatura(empresa, status, cargo):
    print(f'Empresa: {empresa} | Cargo: {cargo} | Status: {status.capitalize()}')

# Verifica se o número escolhido está dentro das opções da lista.
def selecao_valida(numero, quantidade):
    
    if numero <= quantidade and numero > 0:
        return True
    else:
        return False

# Grava as candidaturas em um arquivo temporário antes da substituição.
def salvar_candidaturas(lista, caminho):
    destino = Path(caminho)
    temporario = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=destino.parent,
            prefix=f".{destino.name}.", suffix=".tmp", delete=False,
        ) as arquivo:
            temporario = Path(arquivo.name)
            json.dump(lista, arquivo, ensure_ascii=False, indent=2)
        # Só substitui a versão anterior depois que a gravação terminou.
        os.replace(temporario, destino)
        temporario = None
    finally:
        if temporario is not None:
            temporario.unlink(missing_ok=True)

# Conta as candidaturas com status Entrevista.
def contar_entrevistas(lista):
    contador = 0
    for dic in lista:
        if normalizar_status(dic['status']) == 'entrevista':
            contador += 1
    return contador

# Junta o total de candidaturas e o número de entrevistas.
def resumir_candidaturas(lista):
    quantia = len(lista)
    entrevistas = contar_entrevistas(lista)
    return {"total": quantia, "entrevistas": entrevistas}

# Valida o status e seleciona as candidaturas da lista.
def filtrar_candidaturas_por_status(lista, status):
    status_normalizado = normalizar_status(status)
    if not status_normalizado:
        raise ValueError('Digite um status.')
    if not validar_status(status_normalizado):
        raise ValueError('Status inválido.')

    filtradas = []
    for candidatura in lista:
        if candidatura['status'] == status_normalizado:
            filtradas.append(candidatura)
    return filtradas

