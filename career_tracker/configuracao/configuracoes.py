import os

pasta_projeto = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pasta_dados = os.path.join(pasta_projeto, "dados")

CAMINHO_CANDIDATURAS = os.path.join(pasta_dados, "candidaturas_treino.json")
CAMINHO_CONFERENCIA = os.path.join(pasta_dados, "candidaturas_laboratorio.json")

# Mantém o acesso aos dados de quem ainda tem o JSON ao lado de main.py.
caminho_anterior = os.path.join(pasta_projeto, "candidaturas_treino.json")
if not os.path.lexists(CAMINHO_CANDIDATURAS) and os.path.lexists(caminho_anterior):
    CAMINHO_CANDIDATURAS = caminho_anterior
