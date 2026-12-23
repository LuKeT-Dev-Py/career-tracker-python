# Testes do Career Tracker

<<<<<<< HEAD
O arquivo [career_tracker/test_persistencia.py](../career_tracker/test_persistencia.py) reúne os testes automatizados da versão atual. A suíte usa `unittest`, da biblioteca padrão, e contém **22 testes em 6 classes**.
=======
O arquivo [career_tracker/testes/test_persistencia.py](../career_tracker/testes/test_persistencia.py) reúne os testes automatizados da versão atual. A suíte usa `unittest`, da biblioteca padrão, e contém **22 testes em 6 classes**.
>>>>>>> d162fee (Reorganização da distribuição dos modulos em pastas para melhorar a legibilidade do projeto. (Feito com Auxilio de IA))

## Como executar

A partir da raiz do repositório:

```bash
cd career_tracker
python3 -B -m unittest -v testes.test_persistencia
```

Se você já estiver na pasta `career_tracker`, execute somente a segunda linha. No Windows, use `py` no lugar de `python3`. O projeto requer Python 3.12 ou superior.

Para descobrir os testes a partir da raiz do repositório, execute `python3 -B -m unittest discover -s career_tracker -v`.

Os testes de integração preparam uma cópia do código e arquivos fictícios em diretórios temporários. A suíte não precisa de um JSON de candidaturas real nem altera o arquivo local do programa.

## Cenários cobertos

| Classe | Quantidade | O que verifica |
| --- | --- | --- |
<<<<<<< HEAD
| `TestPersistencia` | 14 testes | Cadastro e edição no JSON, incluindo nova tentativa após status inválido; preservação de registros anteriores; filtro por status sem alterar o JSON; recuperação ao reabrir; primeiro uso sem cadastro; lista vazia válida; arquivos malformados, dados inválidos ou codificação inválida sem sobrescrita; rejeição de opções, seleções e campos inválidos; preservação do arquivo após falha na substituição. |
=======
| `TestPersistencia` | 14 testes | Cadastro e edição no JSON, incluindo nova tentativa após status inválido; preservação de registros anteriores; recuperação ao reabrir; filtro pelo menu sem alterar o JSON; primeiro uso sem cadastro; lista vazia válida; arquivos malformados, dados inválidos ou codificação inválida sem sobrescrita; rejeição de opções, seleções e campos inválidos; preservação do arquivo após falha na substituição. |
>>>>>>> d162fee (Reorganização da distribuição dos modulos em pastas para melhorar a legibilidade do projeto. (Feito com Auxilio de IA))
| `TestResumoCandidaturas` | 1 teste | Resumo de três candidaturas, com uma entrevista e duas vagas da mesma empresa. |
| `TestSelecaoCandidatura` | 1 teste | Com duas candidaturas, as escolhas `0`, `1` e `3` retornam `False`, `True` e `False`. |
| `TestFiltroCandidaturas` | 2 testes | A busca por ` ENTREVISTA ` retorna somente as entrevistas na ordem original; uma busca válida sem correspondência retorna `[]`. Os dois testes chamam a função diretamente, sem passar pelo menu. |
| `TestPrepararCargo` | 1 teste | `preparar_cargo()` remove o espaço inicial de um cargo válido e retorna `None` quando recebe só um espaço. |
| `TestNormalizarStatus` | 3 testes | A entrada ` ENTREVISTA ` vira `entrevista` e é aceita. A string vazia e um status fora da lista são rejeitados. |

**Nova tentativa na edição de status:** o [teste de integração `test_edicao_atualiza_candidatura`](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/2a1bb55f15c57fe2865ee1f263725027916999d1/career_tracker/test_persistencia.py#L56-L75) envia primeiro `em análise` e depois ` Entrevista `. Ele confere a mensagem de status inválido, o encerramento sem erro e o JSON final com `entrevista`, preservando a outra candidatura.

<<<<<<< HEAD
**Filtro por status sem alterar o JSON:** o [teste de integração `test_filtro_por_status_preserva_json`](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/0f2abf4074f640e9d25e0d93fc825836356c9aac/career_tracker/test_persistencia.py#L94-L111) envia `2`, ` ENTREVISTA `, `0`, `0` ao menu. Confere a saída com exatamente uma candidatura (Acme em entrevista) no trecho do filtro, o retorno ao menu, o código de saída `0` e a igualdade do conteúdo do JSON fictício antes e depois da consulta.

=======
>>>>>>> d162fee (Reorganização da distribuição dos modulos em pastas para melhorar a legibilidade do projeto. (Feito com Auxilio de IA))
Alguns métodos usam subtestes para conferir várias entradas. O `unittest` conta cada método uma vez no total de 22 testes.

Um resultado `OK` confirma as expectativas desses cenários na execução realizada. Ele não significa que todos os comportamentos possíveis estejam cobertos ou que a leitura detalhada da suíte tenha sido concluída.

## Origem e contribuições

- Os seis testes iniciais de `TestPersistencia` foram acrescentados pelo assistente de IA em 03/11/2026, no [commit e851996](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/e851996796d1500a02c6471bf24cbeae7cdca8b0), junto de ajustes do projeto.
- O teste de resumo com empresa repetida foi implementado pelo autor com orientação, conforme seu registro no README e o [commit de 23/11](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/dbdf986510c59a8e0849eacae6984530b83c8162).
- O teste dos limites da seleção foi acrescentado no [commit de 27/11](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/2d73dc3d3a689ba4bc1974d352d4c66ef7956d20), como evolução posterior da suíte.
- O teste do filtro por status foi acrescentado pelo autor no [commit de 01/12](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/ceb733cde98f9a1d70f8725c678ebd940915b974).
- O autor acrescentou o [teste de busca sem correspondência](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/42a7e71955c158e26737b945f5afa37f32bc54d0) em 04/12: buscar `recusada` entre candidaturas enviadas ou em entrevista retorna uma lista vazia.
- O autor acrescentou o [teste de validação de cargo](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/e77e5683412eb274ec1b14a11956f8ee7fe41824) em 08/12, cobrindo um cargo válido com espaço inicial e uma entrada em branco.

- Em 17/12, o autor [ampliou o teste de edição](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/2a1bb55f15c57fe2865ee1f263725027916999d1) e conferiu, com apoio de IA na investigação de uma falha do próprio teste, a rejeição de um status inválido seguida de uma nova tentativa. A alteração ampliou um teste existente; não acrescentou outro método.

- Em 22/12, o autor [acrescentou o teste de integração do filtro](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/0f2abf4074f640e9d25e0d93fc825836356c9aac), conferindo que o resultado do filtro corresponde à candidatura esperada e que o JSON permanece inalterado. A suíte passou a ter 22 testes em 6 classes.

Essas contribuições devem ser consideradas individualmente. A origem da suíte inicial não atribui automaticamente à IA todos os testes posteriores, e a presença dos arquivos no repositório não declara domínio independente de todo o código pelo autor.

## Registros de execução

| Data | Responsável | Registro |
| --- | --- | --- |
| 03/11/2026 | Assistente | Sete testes aprovados com Python 3.12.14 na publicação original, cuja composição diferia da atual. |
| 24/11/2026 | Assistente | Sete testes aprovados com Python 3.12.3, conforme o registro anterior do README. |
| 24/11/2026 | Autor | Execução dos sete testes confirmada no README, com `python3 -B -m unittest -v test_persistencia`; o autor informou ter revisado diretamente aquela atualização da seção. |
| 27/11/2026 | Assistente | Oito testes aprovados com Python 3.12.14 sobre o commit `2d73dc3d3a689ba4bc1974d352d4c66ef7956d20`. |
| 02/12/2026 | Autor | Confirmou que o filtro funcionou no primeiro menu e que a suíte passou na execução local. |
| 04/12/2026 | Autor | Confirmou a execução local do novo teste de filtro sem correspondência. |
| 08/12/2026 | GitHub Actions | [11 testes aprovados com Python 3.12](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/48137552938), incluindo a validação de cargo. |
| 17/12/2026 | GitHub Actions | [Execução aprovada](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/50143165709) no commit `2a1bb55`, com a suíte de 21 testes em 6 classes e o cenário de nova tentativa na edição. |

| 22/12/2026 | GitHub Actions | [22 testes aprovados com Python 3.12](https://github.com/LuKeT-Dev-Py/career-tracker-python/actions/runs/51152675676) no commit `0f2abf4`, incluindo o filtro que preserva o JSON. |

Na revisão de 27/11, o assistente também conferiu a demonstração do README: cadastrar, editar o status, encerrar e reabrir o programa a partir de outra pasta, mantendo o registro e recuperando a entrevista.

Os registros do assistente e do autor são apresentados separadamente. Uma execução bem-sucedida não confirma a conclusão da análise integral da suíte.

## Acompanhamento de estudo

O [plano de revisão guiada](revisao-guiada-test_persistencia.md) registra a preparação dos testes, entradas automáticas, execuções, cenários de erro e preservação de arquivos. O planejamento original de novembro e os avanços posteriores são mantidos com suas datas. A conclusão depende da compreensão demonstrada pelo autor, sem ser presumida pela passagem do calendário ou por um resultado `OK`.

[Voltar ao README](../README.md#testes)
