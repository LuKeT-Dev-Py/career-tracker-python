from datetime import date
from pathlib import Path
import sys

from psycopg import Error as ErroPostgres

# Adiciona a pasta do projeto à busca de módulos na execução direta.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from career_tracker.config.modulos import (
    STATUS_PERMITIDOS, exibir_candidatura, normalizar_status,
    resumir_candidaturas, validar_status,
    listar_candidaturas, filtrar_por_status, cadastrar_candidatura, listar_vagas,
    atualizar_status,
)


# Mostra o ID do banco junto com os dados da candidatura.
def exibir_candidatura_com_id(candidatura):
    print(f"ID {candidatura['ID_candidatura']} | ", end='')
    exibir_candidatura(candidatura['empresa'], candidatura['status'], candidatura['cargo'])


# Monta o texto com os status aceitos no menu.
status_validos = 'Status disponíveis: ' + ', '.join(
    status.capitalize() for status in STATUS_PERMITIDOS
)

empresas_a_cadastrar = 1
try:
    empresas_cadastradas = listar_candidaturas()
except ErroPostgres as erro:
    print(f'Não foi possível consultar as candidaturas no PostgreSQL: {erro}')
    raise SystemExit(1) from None
else:
    resumo = resumir_candidaturas(empresas_cadastradas)

    print('\n=== Candidaturas cadastradas ===')
    if resumo['total'] == 0:
        print('Nenhuma candidatura cadastrada.')
    else:
        print(f"Total: {resumo['total']} | Em entrevista: {resumo['entrevistas']}")
        print()
        for candidatura in empresas_cadastradas:
            exibir_candidatura_com_id(candidatura)

menu = ('1 - Cadastrar candidatura',
        '2 - Filtrar por status',
        '0 - Ir para a edição de status')
while True:
    print("\n=== Cadastro e consulta ===")
    for opcao in menu:
        print(opcao)

    escolha = input("\nEscolha uma opção: ")
    try:
        escolha = int(escolha)
    except ValueError:
        print('Opção inválida. Digite 1, 2 ou 0.')
        continue
    if escolha == 1:
        break
    elif escolha == 2:
        print('\n=== Filtro por status ===')
        print(status_validos)
        status_filtro = normalizar_status(input('Status para filtrar: '))
        if not validar_status(status_filtro):
            print('Status inválido. Escolha uma das opções acima.')
            continue

        # Envia o status com inicial maiúscula, como está gravado no banco.
        try:
            filtradas = filtrar_por_status(status_filtro.capitalize())
        except ErroPostgres as erro:
            print(f'Não foi possível filtrar as candidaturas no PostgreSQL: {erro}')
            continue

        if not filtradas:
            print(f'\nNenhuma candidatura com status {status_filtro.capitalize()}.')
            continue
        print(f'\nCandidaturas encontradas ({status_filtro.capitalize()}): {len(filtradas)}')
        for candidatura in filtradas:
            exibir_candidatura(candidatura['empresa'], candidatura['status'], candidatura['cargo'])
    elif escolha == 0:
        if len(empresas_cadastradas) == 0:
            print('Sessão encerrada.')
            raise SystemExit(0)
        else:
            empresas_a_cadastrar = 2
            break
    else:
        print('Opção inválida. Digite 1, 2 ou 0.')

while empresas_a_cadastrar <= 1:
    print('\n=== Nova candidatura ===')

    # Busca as vagas no banco e avisa quando a lista está vazia.
    vagas = listar_vagas()
    if not vagas:
        print('Nenhuma vaga disponível para cadastro.')
        break

    print('Vagas disponíveis')
    print('ID da vaga | Empresa | Cargo')
    ids_vagas = set()

    # Exibe as vagas e guarda os IDs que podem ser escolhidos.
    for vaga_id, empresa, cargo in vagas:
        print(f'{vaga_id} | {empresa} | {cargo}')
        ids_vagas.add(vaga_id)

    # Pede o ID da vaga até receber um ID da lista.
    while True:
        try:
            vaga_id = int(input('\nID da vaga: '))
        except ValueError:
            print('Digite um ID inteiro.')
            continue
        if vaga_id in ids_vagas:
            break
        print('Vaga inválida. Escolha um ID da lista.')

    # Pede o status até receber uma das opções aceitas.
    print()
    while True:
        print(status_validos)
        status = input('Status da candidatura: ')
        status = normalizar_status(status)

        if not validar_status(status):
            print("Status inválido. Tente novamente.")
            continue
        else:
            break

    # Provisório no laboratório: cadastros simultâneos podem escolher o mesmo ID.
    # Na V1, o PostgreSQL deve gerar o ID.
    id_candidatura = max(
        (candidatura['ID_candidatura'] for candidatura in empresas_cadastradas),
        default=0,
    ) + 1

    # Grava a candidatura no PostgreSQL e recarrega a lista.
    cadastrar_candidatura(status.capitalize(), id_candidatura, vaga_id, date.today())
    empresas_cadastradas = listar_candidaturas()
    print(f'\nCandidatura cadastrada com sucesso. ID: {id_candidatura}')
    empresas_a_cadastrar += 1


editar = True
menu = ('1 - Editar status',
        '0 - Encerrar sessão')
while True:
    print("\n=== Edição de status ===")
    for opcao in menu:
        print(opcao)

    escolha = input("\nEscolha uma opção: ")
    try:
        escolha = int(escolha)
    except ValueError:
        print('Opção inválida. Digite 1 ou 0.')
        continue
    if escolha == 1:
        if not empresas_cadastradas:
            print('Nenhuma candidatura disponível para edição.')
            continue
        break
    elif escolha == 0:
        if len(empresas_cadastradas) == 0:
            raise SystemExit('Saindo')
        else:
            editar = False
            break
    else:
        print('Opção inválida. Digite 1 ou 0.')

while editar:
    print('\n=== Selecione uma candidatura ===')
    candidaturas_por_id = {
        candidatura['ID_candidatura']: candidatura
        for candidatura in empresas_cadastradas
    }
    for candidatura in empresas_cadastradas:
        exibir_candidatura_com_id(candidatura)

    print('\nPressione Enter sem digitar um ID para encerrar a sessão.')
    while True:
        escolha_id = input('ID da candidatura: ').strip()
        if not escolha_id:
            print('Sessão encerrada.')
            raise SystemExit(0)

        try:
            id_candidatura = int(escolha_id)
        except ValueError:
            print('Digite um ID inteiro mostrado na lista.')
            continue

        if id_candidatura not in candidaturas_por_id:
            print('Candidatura não encontrada. Digite um ID da lista.')
            continue
        selecionada = candidaturas_por_id[id_candidatura]
        break

    # Pede o novo status para a candidatura selecionada.
    print(f"\nCandidatura selecionada: ID {id_candidatura}")
    print(f"Status atual: {selecionada['status']}")
    while True:
        print(status_validos)
        novo_status = normalizar_status(input('Novo status: '))
        if not validar_status(novo_status):
            print('Status inválido. Tente novamente.')
            continue
        break

    # Usa o ID do banco para atualizar o registro escolhido no menu.
    resultado = atualizar_status(novo_status.capitalize(), id_candidatura)

    if resultado == 0:
        print('Status não atualizado. Candidatura não encontrada.')
        continue

    # Recarrega a lista para exibir os valores gravados no banco.
    print('\n=== Candidatura atualizada ===')
    empresas_cadastradas = listar_candidaturas()

    for candidatura in empresas_cadastradas:
        if candidatura['ID_candidatura'] == id_candidatura:
            print(f"ID da candidatura: {candidatura['ID_candidatura']}")
            print(f"Status: {candidatura['status']}")
            print(f"Data da candidatura: {candidatura['data_candidatura']}")
            print(f"ID da vaga: {candidatura['ID_vaga']}")
            break
