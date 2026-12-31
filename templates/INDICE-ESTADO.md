<!--
COMO USAR: copie para ~/workspace/musimax-estado/INDICE.md na instalação e
preencha {{DATA_DA_INSTALACAO}} (data do dia), {{CAMINHO_DO_BACKUP}}
(backup datado da parte C, com INVENTARIO.md: existente com tamanho ou "inexistente na instalação"), {{FUSO_HORARIO}} (B3), os valores aprovados (idioma/tom, pronomes/tratamento, local de estado, horários, canal das rotinas, modo de monitoramento, frase de parada — corrigidos valem no lugar dos padrões), as tabelas de mecanismos e exceções aprovados (rejeitado só aparece nelas, como não instalado), {{EXCECOES_APROVADAS}} (lista final A2/B18 renumerada), {{EXCECOES_ADICIONAIS}} (B18; padrão: nenhuma adicional) e {{PASTAS_PROTEGIDAS}} (A6/B16; padrão: nenhuma declarada). Mecanismo rejeitado não ganha linha de destino abaixo: a linha dele é removida e fica só na tabela. Arquivo GOVERNANTE: exemplo fictício aqui é apagado na instalação.
{{CANAL_DAS_ROTINAS}} é o canal aprovado (padrão: chat da instalação);
{{MECANISMOS_APROVADOS_RESUMO}} resume a tabela de mecanismos aprovados
(vigente/rejeitado/corrigido por letra); {{EXECUTOR_UNICO_OUTBOX}} só é
preenchido quando a trava do outbox não é garantida na plataforma
(executor único designado; com trava garantida, escreva "trava
outbox.lock/ garantida neste sistema de arquivos"). Preencha com os caminhos reais criados; caminho corrigido substitui o padrão em todas as linhas. É o mapa que qualquer agente abre
primeiro para saber onde cada mecanismo mora. Apague este bloco da cópia.
-->

# Índice do estado — onde cada mecanismo do MusiMax mora

Instalado em {{DATA_DA_INSTALACAO}} a partir do bloco único aprovado.
Valores aprovados que governam esta instalação (correção sua substitui o padrão em todas as ocorrências — propagação): idioma/tom {{IDIOMA_E_TOM}}; pronomes/tratamento {{PRONOMES_E_TRATAMENTO}}; local de estado {{LOCAL_DO_ESTADO}}; monitoramento {{HORARIO_MONITORAMENTO}} ({{MODO_MONITORAMENTO}}); auditoria {{DIA_HORARIO_AUDITORIA}}; canal das rotinas {{CANAL_DAS_ROTINAS}} (padrão: chat da instalação); frase de parada "{{FRASE_DE_PARADA}}". Auditor confere contra ESTES valores e contra as tabelas de mecanismos/exceções aprovados registradas na ficha de instalação (e resumidas aqui: {{MECANISMOS_APROVADOS_RESUMO}}), não contra os padrões originais do repositório. Caminhos e horários da tabela abaixo são os padrões aprovados; corrigido no bloco, vale o corrigido em todas as linhas.
Backup dos arquivos anteriores: `{{CAMINHO_DO_BACKUP}}`.

| Mecanismo | Onde mora (caminho real) | Como conferir que existe |
|---|---|---|
| Princípios | `~/SOUL.md` | ler o arquivo; nenhum `{{...}}` restante |
| Identidade | `~/IDENTITY.md` | ler o arquivo; nenhum `{{...}}` restante |
| Memória | `~/MEMORY.md` + `~/memory/topics/*.md` | ler; seção sem dado foi apagada ou marcada "não informado" |
| Convenções (inclui auditor, registro, outbox e portão de especificação) | `~/AGENTS.md` | ler as regras 12–16; a 16 é a regra resumida completa do portão |
| Método operacional completo | `~/workspace/musimax-estado/metodo/metodo-operacional.md` | arquivo existe, placeholders preenchidos com os valores aprovados, links íntegros |
| Agente de Especificação (portão) | `~/workspace/musimax-estado/metodo/agente-de-especificacao.md` | arquivo existe, placeholders preenchidos com os valores aprovados, links íntegros |
| Como funciona junto (o conjunto) | `~/workspace/musimax-estado/metodo/como-funciona-junto.md` | arquivo existe, placeholders preenchidos, links íntegros |
| Instalação e primeira semana (guia) | `~/workspace/musimax-estado/metodo/instalacao-e-primeira-semana.md` | arquivo existe, placeholders preenchidos, links íntegros |
| Ficha de cada frente | `~/workspace/musimax-estado/frentes/<slug>/ESTADO.md` | uma ficha por frente respondida + `instalacao-musimax` |
| Outbox | `~/workspace/musimax-estado/outbox.md` | tabela com executor e versão, estados PENDENTE/EXECUTANDO/CONFIRMADO/INCERTO, chave por serialização exata e reivindicação sob trava `outbox.lock/` (ou executor único designado, declarado aqui: {{EXECUTOR_UNICO_OUTBOX}}) |
| Superfícies monitoradas | `~/workspace/musimax-estado/superficies.json` | formato {"arquivos": [fichas + arquivo local de superfície registrada], "urls": [URLs públicas sem credencial e com host público]}; auditorias/, evidencias/, roteiro, índice, outbox e estado-coleta.json nunca entram (única exceção temporária: o arquivo de teste do executor, removido ao fim do teste); lido pelo script de coleta |
| Roteiro de coerência | `~/workspace/musimax-estado/coerencia/ROTEIRO.md` | uma entrada por superfície registrada (arquivo/URL pública/só-login), fonte e números a conferir |
| Script de coleta (regra fixa) | `~/workspace/musimax-estado/scripts/coleta_estado.py` | coleta arquivo local + URL pública (status/tamanho/hash, sem credencial); decisão pelo código de saída (0 silêncio, 2 novidade/falha); linha de base final + teste de silêncio (SEM_NOVIDADE/0) registrados na pasta de evidências (`auditorias/` com o mecanismo (f) aprovado; sem (f), `evidencias/` — toda menção a `auditorias/` nos arquivos instalados é substituída por `evidencias/` nesse ramo) |
| Rotina diária | agendamento `musimax-monitoramento-diario` ({{HORARIO_MONITORAMENTO}}, {{FUSO_HORARIO}}; modo: {{MODO_MONITORAMENTO}}) | listar os agendamentos e conferir nome/horário/fuso contra os valores aprovados; modo executor musimax-coleta-diaria só vale com os 4 critérios e teste registrado na pasta de evidências; sem disparo manual para testar na instalação, o modo é "executor instalado, conferência pendente até o primeiro horário" e a rotina de despertar continua até a evidência do primeiro disparo agendado; sem os 4 critérios, é despertar curto no horário; canal conferido contra o aprovado |
| Auditoria mensal de coerência | agendamento `musimax-auditoria-coerencia-mensal` ({{DIA_HORARIO_AUDITORIA}}, {{FUSO_HORARIO}}) | listar os agendamentos e conferir nome/horário/fuso; segue o roteiro e revisa os scripts |
| Auditorias / evidências | `~/workspace/musimax-estado/auditorias/` (mecanismo (f) aprovado) ou `~/workspace/musimax-estado/evidencias/` (sem (f): só evidência de coleta/teste, nenhuma promessa de auditoria) | um registro por auditoria/evidência; sem auditor disponível = "não auditado e pendente" |
| Automação instalada (se houver) | ficha `frentes/<slug>/ESTADO.md` + `automacoes/<slug>/CONFIG.md` + agendamento `musimax-automacao-<slug>` | registro completo conferido: ficha, configuração nomeada, agendamento na lista (ou pendência declarada), superficies.json, roteiro, memória; evidência da primeira execução ou bloqueio exato na ficha; sem (a), registro reduzido: CONFIG.md em `~/workspace/automacoes/<slug>/` + linha na MEMORY, auditado como reduzido |

Exceções permanentes aprovadas (o mesmo texto em todos os arquivos governantes — SOUL, IDENTITY, AGENTS, MEMORY, este índice, cada ficha, outbox, Detail Files e os 4 docs de metodo/ —, sem remissão no lugar do texto): {{EXCECOES_APROVADAS}}. Adicionais: {{EXCECOES_ADICIONAIS}}. Pastas protegidas: {{PASTAS_PROTEGIDAS}}.
