# Documentação do Career Tracker

Para executar a aplicação com PostgreSQL, comece pelo [README principal](../README.md). A partir de 28/12/2026, o fluxo ativo usa PostgreSQL; os registros da fase JSON são históricos.

## Referências atuais

| Documento | O que consultar |
| --- | --- |
| [Guia dos testes](TESTES.md) | Teste de integração PostgreSQL, execução local e situação da suíte e do CI. |
| [Análise guiada dos testes](revisao-guiada-test_persistencia.md) | Plano original de estudo e avanços documentados, com revisão completa ainda sem confirmação. |
| [CHANGELOG](../CHANGELOG.md) | Versões publicadas e alterações posteriores na branch principal. |

## Registros de evolução

A versão JSON, com seus exemplos e testes, está preservada no [README de 23/12](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/dd43857074ac3471b26f1e39e72c83c0d573553f/README.md) e no [guia anterior dos testes](https://github.com/LuKeT-Dev-Py/career-tracker-python/blob/dd43857074ac3471b26f1e39e72c83c0d573553f/docs/TESTES.md).

Estes documentos descrevem o código e os resultados de cada etapa. Arquivos, comandos e limitações citados nos registros antigos podem ter mudado; para usar a versão atual, siga o README principal.

| Data | Etapa |
| --- | --- |
| 28/09/2026 | [Validação de empresa](2026-09-28-validacao-empresa.md). |
| 02/10/2026 | [Limpeza e normalização das entradas](2026-10-02-normalizacao-entradas.md). |
| 07/10/2026 | [Cadastro em memória e edição parcial](2026-10-07-cadastro-memoria-edicao-parcial.md). |
| 08/10/2026 | [Edição validada](2026-10-08-edicao-validada.md). |
| 21/10/2026 | [Gravação JSON com leitura ainda separada](2026-10-21-json-parcial.md). |
| 03/11/2026 | [Persistência no programa principal](2026-11-03-persistencia-json.md). |

O [README anterior preservado](readme-anterior-2026-10-31.md) registra a apresentação do projeto naquela fase. A imagem `demonstracao.png` também pertence à primeira versão; não é uma captura da interface atual.

## Revisão da apresentação em 27/11/2026

O README passou a refletir os dois menus atuais e os oito testes existentes. Foram removidas as orientações de execução para `conferir_carregamento.py`, que já não está no código atual, e os detalhes de testes e estudo receberam páginas próprias.

O assistente conferiu o ciclo demonstrado no README em uma cópia temporária e executou os oito testes sobre o código do [commit analisado](https://github.com/LuKeT-Dev-Py/career-tracker-python/commit/2d73dc3d3a689ba4bc1974d352d4c66ef7956d20). Esta atualização altera somente documentos; não cria uma nova versão funcional nem modifica código, testes ou dados.
