# Reúne os imports usados pelo menu.
from career_tracker.candidaturas.operacoes import exibir_candidatura, resumir_candidaturas
from career_tracker.validacoes.status import STATUS_PERMITIDOS, validar_status, normalizar_status
from career_tracker.candidaturas.postgres import (
    listar_candidaturas, filtrar_por_status, cadastrar_candidatura, listar_vagas,
    atualizar_status
)
