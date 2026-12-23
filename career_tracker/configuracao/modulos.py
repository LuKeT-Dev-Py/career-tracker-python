import json

from candidaturas.operacoes import (
    EstruturaCandidaturasInvalida, exibir_candidatura, tratar_lista,
    verificar_alteracao, selecao_valida, salvar_candidaturas,
    carregar_candidaturas, resumir_candidaturas, filtrar_candidaturas_por_status
)
from configuracao.configuracoes import CAMINHO_CANDIDATURAS
from validacoes.empresa import empresa_preenchida, limpar_empresa
from validacoes.status import STATUS_PERMITIDOS, validar_status, normalizar_status
from validacoes.cargo import preparar_cargo
