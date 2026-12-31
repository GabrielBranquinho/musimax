<!--
COMO USAR: copie para ~/workspace/musimax-estado/INDICE.md na instalação e
preencha {{DATA_DA_INSTALACAO}} (data do dia), {{CAMINHO_DO_BACKUP}}
(backup datado da parte C, com INVENTARIO.md: existente com tamanho ou "inexistente na instalação"), {{FUSO_HORARIO}} (B3) e
{{EXCECOES_ADICIONAIS}} (B18; padrão: nenhuma adicional). Preencha com os caminhos reais criados. É o mapa que qualquer agente abre
primeiro para saber onde cada mecanismo mora. Apague este bloco da cópia.
-->

# Índice do estado — onde cada mecanismo do MusiMax mora

Instalado em {{DATA_DA_INSTALACAO}} a partir do bloco único aprovado.
Backup dos arquivos anteriores: `{{CAMINHO_DO_BACKUP}}`.

| Mecanismo | Onde mora (caminho real) | Como conferir que existe |
|---|---|---|
| Princípios | `~/SOUL.md` | ler o arquivo; nenhum `{{...}}` restante |
| Identidade | `~/IDENTITY.md` | ler o arquivo; nenhum `{{...}}` restante |
| Memória | `~/MEMORY.md` + `~/memory/topics/*.md` | ler; seção sem dado foi apagada ou marcada "não informado" |
| Convenções (inclui auditor, registro, outbox e portão de especificação) | `~/AGENTS.md` | ler as regras 12–16; a 16 é a regra resumida completa do portão |
| Método operacional completo | `~/workspace/musimax-estado/metodo/metodo-operacional.md` | arquivo existe e é a cópia do repositório |
| Agente de Especificação (portão) | `~/workspace/musimax-estado/metodo/agente-de-especificacao.md` | arquivo existe e é a cópia do repositório |
| Como funciona junto (o conjunto) | `~/workspace/musimax-estado/metodo/como-funciona-junto.md` | arquivo existe e é a cópia do repositório |
| Ficha de cada frente | `~/workspace/musimax-estado/frentes/<slug>/ESTADO.md` | uma ficha por frente respondida + `instalacao-musimax` |
| Outbox | `~/workspace/musimax-estado/outbox.md` | tabela com estados PENDENTE/CONFIRMADO/INCERTO |
| Superfícies monitoradas | `~/workspace/musimax-estado/superficies.json` | formato {"arquivos": [...], "urls": [URLs públicas]}; lido pelo script de coleta |
| Roteiro de coerência | `~/workspace/musimax-estado/coerencia/ROTEIRO.md` | uma entrada por superfície registrada (arquivo/URL pública/só-login), fonte e números a conferir |
| Script de coleta (regra fixa) | `~/workspace/musimax-estado/scripts/coleta_estado.py` | coleta arquivo local + URL pública (status/tamanho/hash, sem credencial); rodar uma vez, saída registrada na ficha de instalação |
| Rotina diária das 21h | agendamento `musimax-monitoramento-diario` (21h, {{FUSO_HORARIO}}) | listar os agendamentos e conferir nome/horário/fuso |
| Auditoria mensal de coerência | agendamento `musimax-auditoria-coerencia-mensal` (dia 1º, 13h, {{FUSO_HORARIO}}) | listar os agendamentos e conferir nome/horário/fuso; segue o roteiro e revisa os scripts |
| Auditorias | `~/workspace/musimax-estado/auditorias/` | um registro por auditoria; sem auditor = "não auditado e pendente" |
| Automação instalada (se houver) | ficha da frente dela + agendamento próprio | evidência da primeira execução ou bloqueio exato na ficha |

Exceções permanentes (as mesmas 6, com o mesmo texto, nos arquivos que governam comportamento — SOUL, IDENTITY, AGENTS, MEMORY, este índice, cada ficha e o outbox): (1) gastar
qualquer valor; (2) comercial, proposta ou sensível; (3) excluir ou
cancelar; (4) falar por você fora do texto aprovado; (5) tornar público o
que é privado; (6) reescrever histórico. Além delas, só as adicionais
respondidas no bloco único: {{EXCECOES_ADICIONAIS}}.
