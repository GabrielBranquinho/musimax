<!--
IDIOMA E EXCEÇÕES TÉCNICAS (critério único, o mesmo no cabeçalho do prompt de instalação, nos
arquivos do passo 1 e no auditor): a prosa instalada vai no idioma aprovado (A3/B4; corrigir o
idioma traduz fielmente templates/docs, que estão em português); as exceções técnicas nomeadas ficam
exatamente como escritas em qualquer idioma, nunca traduzidas nem apagadas, item a item: `SOUL.md`,
`IDENTITY.md`, `MEMORY.md`, `AGENTS.md`, `ESTADO-FRENTE.md`, `OUTBOX.md`, `INDICE-ESTADO.md`,
`metodo-operacional.md`, `agente-de-especificacao.md`, `como-funciona-junto.md`,
`instalacao-e-primeira-semana.md`, `evidencias.md`, `musimax-estado/`, `INDICE.md`,
`frentes/<slug>/ESTADO.md`, `metodo/`, `coerencia/ROTEIRO.md`, `auditorias/`, `evidencias/`,
`outbox.md`, `superficies.json`, `scripts/coleta_estado.py`, `scripts/coleta-config.json`,
`estado-coleta.json`, `estado-coleta.json.pendente.json`, `estado-coleta.json.lock/`,
`coleta-disparos.log`, `INVENTARIO.md`, `automacoes/<slug>/CONFIG.md`, `outbox.lock/`,
`outbox.lock.recuperacao-<AAAAMMDDTHHMMSS>-<executor-sanitizado>-<sufixo>/`, `musimax-metodo/`,
`musimax-auditorias/`, `musimax-evidencias/`, `musimax-dados-aprovados.md`,
`backup-antes-do-musimax-AAAA-MM-DD/`, `rotina-monitoramento.md`,
`coerencia/rotina-auditoria-mensal.md`, `evidencias-teste/arquivo-teste-executor.md`, `dono.txt`,
`frente-<n>`, `instalacao-musimax`, `automacao-<posição>`, `"arquivos"`, `"urls"`,
`musimax-monitoramento-diario`, `musimax-auditoria-coerencia-mensal`, `musimax-coleta-diaria`,
`musimax-automacao-<slug>`, `musimax-vigia-<slug>`, `trabalho`, `formacao`, `objetivos`, `projetos`,
`como-aprende`, `estudos`, `financas`, `familia-saude-valores`, `equipamentos`, `conteudo-publico`,
`automacoes`, `superficies`, `base`, `raiz_estado`, `log`, `fuso`, `--superficies`, `--base`,
`--raiz-estado`, `--log`, `--fuso`, `--config`, `--confirmar-base`, `--restabelecer`, `--proprio`,
`SEM_NOVIDADE`, `NOVIDADE`, `FALHA`, `BASE_CONFIRMADA`, `BASE_RESTABELECIDA`, `reason=`, `item=`,
`detail=`, `tz=`, `mode=`, `exit=`, `output=`, `file:`, `url:` e os valores do script para esse
campo, mais os valores neutros de mode=/reason= enumerados na docstring do script e o campo token=
do dono.txt (exceção técnica declarada, fora da contagem de tokens; glosa traduzível, fora dos
tokens), `PENDENTE`, `EXECUTANDO`, `CONFIRMADO`, `INCERTO`, `acao`, `alvo`, `conteudo_sha256`,
`discriminador`, `frente`, `"não informado"`, `.corrompido-<data>`, `unico`, `"atual"`,
`"removidos"`, `chave`, `versao_esperada`, `criado_em`, `heartbeat`, `executor`, `pid=`, `start=`,
`heartbeat=` — mais os nomes de placeholder entre chaves duplas, a docstring bilíngue do script e os
comentários e as docstrings internas em português do script copiado verbatim
(`scripts/coleta_estado.py` não se traduz na instalação em outro idioma: traduzir o código quebraria
a cópia conferida e monitorada por hash; a exceção cobre só comentários e docstrings internas, nunca
saída, log nem nome de campo, que seguem os tokens neutros desta lista). Fora dessa lista, do dado
citado da pessoa e de nome próprio/URL, português restante em instalação em outro idioma é defeito
que o auditor aponta; os estados do outbox e o valor literal "não informado" da chave fuso são
glossados uma vez, no idioma aprovado, onde aparecerem primeiro. Aprovação só A ou A+B parcial segue
o mapa determinístico do passo 3 do prompt: item B aprovado em branco usa o destino de branco do
próprio item; item B não aprovado nunca usa destino de branco nem valor presumido — a parte
dependente fica como seção pendente nomeada ("Pendente de aprovação — `B<n>` (`<tema>`): nenhum
dado, destino de branco ou valor presumido aplicado") nos arquivos governantes indicados no mapa,
sem placeholder, sem "nenhuma adicional" (B18), sem "nenhuma declarada" (B16), sem nome inventado
(B1/B2), sem seção apagada de B5–B15 não aprovado e sem ficha, Detail File, automação ou fuso de
item não aprovado; o auditor usa a variante pendente desse mapa, com zero placeholder também nas
seções pendentes. Idioma corrigido na resposta não gera pergunta extra nem frase exata sem
aprovação: a frase de parada é a exata escrita pela pessoa, ou o equivalente literal aprovado pela
regra do A3, ou a seção pendente nomeada quando não houver equivalente inequívoco; o idioma da
resposta, sozinho, não corrige o A3. RAMO SEM PYTHON/SHELL (nomeado e condicionado): só existe se o
mecanismo (c) estiver vigente — o que exige (a) vigente; (c) rejeitado, ou caído porque (a) foi
rejeitado, o ramo não se aplica: nenhum script, config ou `superficies.json` é instalado por este
ramo, nenhuma rotina diária de leitura é criada e nenhuma pendência de Python/shell é declarada. Com
(c) vigente e sem interpretador `python3` ou sem shell/executor capaz de rodar o comando exato
aprovado, script, config e `superficies.json` são instalados e o comando fica registrado, mas
coleta, linha de base, teste de silêncio e teste de executor NÃO são executados nem prometidos; a
pendência é nomeada só em destinos existentes nesse ramo (índice, ficha de instalação, MEMORY,
AGENTS e relatório — sem (a) não há índice nem ficha, e sem (a) o (c) caiu, logo o ramo nem abre).
Novidade sem base não se promete: sem linha de base executada, a rotina diária de despertar, com
fuso e canal aprovados, lê as superfícies registradas e compara só contra o último registro manual
de referência gravado na ficha de instalação e no índice (superfícies lidas, data/hora e fato
observado); na primeira leitura, sem referência anterior, grava essa referência e reporta
"referência manual inicial registrada — novidade anterior não aferível", sem alegar novidade nem
silêncio; nas seguintes, só reporta diferença contra essa referência ou falha de leitura,
atualizando a referência depois de reportar; sem destino gravável para a referência, reporta o
estado lido a cada rodada declarando novidade não detectável — nunca silêncio como se fosse
`SEM_NOVIDADE`. O auditor confere a pendência nomeada, a referência manual e a ausência de evidência
falsa, sem reprovar pela execução ausente; quando houver Python/shell, a linha de base final e o
teste de silêncio rodam antes de qualquer alegação de silêncio. Sem A aprovado ("só B", "só B1–B8"
ou B/C sem A), este arquivo não é instalado nem copiado: o único arquivo de destino desse ramo é
~/workspace/musimax-dados-aprovados.md (se ele já existir, antes de acrescer qualquer seção: backup
datado com INVENTARIO.md só dele, conferido por leitura de volta — arquivo existente nunca é
acrescido sem backup; inexistente, é criado sem backup, porque não há o que perder; o backup desse
arquivo é a única outra escrita do ramo), e nenhum template, mecanismo, exceção, tabela ou fusão
entra.

COMO USAR: copie para ~/workspace/musimax-estado/INDICE.md na instalação e
preencha {{DATA_DA_INSTALACAO}} (data do dia), {{CAMINHO_DO_BACKUP}}
(backup datado da parte C, com INVENTARIO.md: existente com tamanho ou "inexistente na instalação"),
{{FUSO_HORARIO}} (B3; sem fuso governante, escreva "fuso não informado — script executável, rotina
pendente de fuso" e config fuso="não informado" literal, sem agendamento criado), os valores
aprovados (idioma/tom, pronomes/tratamento, local de estado, horários, canal das rotinas, modo de
monitoramento, frase de parada — corrigidos valem no lugar dos padrões), as tabelas de mecanismos e
exceções aprovados (rejeitado só aparece nelas, como não instalado), {{EXCECOES_APROVADAS}} (lista
final A2/B18 renumerada), {{EXCECOES_ADICIONAIS}} (B18; "nenhuma adicional" só com A2 aprovado e B18
aprovado em branco (sem A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase)) e
{{PASTAS_PROTEGIDAS}} (A6/B16; "nenhuma declarada" só com os dois explícitos: A6 aprovado e B16
aprovado em branco (um só dos dois, ou qualquer um não aprovado: seção pendente nomeada, nunca essa
frase) (não aprovado: seção pendente nomeada)). Mecanismo rejeitado não ganha linha de destino
abaixo: a linha dele é removida e fica só na tabela. Arquivo GOVERNANTE: exemplo fictício aqui é
apagado na instalação. Preencha também {{CANAL_DESTINO_E_ACESSO}} (destino+acesso do canal fora do
chat, ou "chat da instalação"), {{COMANDO_EXATO_COLETA}} (comando absoluto aprovado com --config) e
as três tabelas fechadas abaixo. Mecanismo rejeitado: a linha dele sai da tabela de destinos e o
trecho correspondente deste índice é removido, não só marcado — sem (f), nenhuma menção a auditor
sobra como vigente (autochecagem declarada); sem (c), saem script/config/base/log/monitoramento e o
--fuso de coleta; sem (h), saem roteiro e mensal; sem (g), sai outbox; sem (a), este índice não
existe e o registro reduzido mora na MEMORY.
{{CANAL_DAS_ROTINAS}} é o canal aprovado (padrão: chat da instalação);
{{MECANISMOS_APROVADOS_RESUMO}} resume a tabela de mecanismos aprovados
(vigente/rejeitado/corrigido por letra); {{EXECUTOR_UNICO_OUTBOX}} só é
preenchido quando a trava do outbox não é garantida na plataforma
(executor único designado; com trava garantida, escreva "trava
outbox.lock/ garantida neste sistema de arquivos"). Preencha com os caminhos reais criados; caminho
corrigido substitui o padrão em todas as linhas. É o mapa que qualquer agente abre
primeiro para saber onde cada mecanismo mora. Escape de Markdown deste índice: toda célula de tabela
(valores, mecanismos, exceções e destinos) escapa, nesta ordem: barra invertida como `\\`, barra
vertical como `\|`, crase como `` \` ``, colchetes como `\[` e `\]`, parênteses sempre como `\(` e
`\)` (sem julgamento de se formariam link), exclamação sempre como `\!` e ênfase literal como `\*`,
`\_` e `\~` (formas em code span: o que se lê é exatamente o que se escreve; dado literal em célula
nunca vira link, imagem nem ênfase), quebra de linha como `<br>` e `<`, `>` e `&` como entidade
(`&lt;`, `&gt;`, `&amp;`) quando não é HTML pretendido, com contagem de colunas conferida na leitura
de volta; dado dentro de code span usa cerca de crases maior que a maior sequência de crases do
conteúdo, barra vertical escapada mesmo dentro do span e nenhum escape de barra invertida dentro do
span (dentro é literal); comando exato ou caminho com crase ou quebra de linha nunca vai no code
span de uma crase do corpo — vai em bloco cercado com cerca maior que a maior sequência de crases do
conteúdo, ou como lista de argumentos JSON, e o placeholder do comando é substituído por essa forma.
Apague este bloco da cópia.
-->

# Índice do estado — onde cada mecanismo do MusiMax mora

Instalado em {{DATA_DA_INSTALACAO}} a partir do bloco único aprovado.
Valores aprovados que governam esta instalação (correção sua substitui o padrão em todas as
ocorrências — propagação): idioma/tom {{IDIOMA_E_TOM}}; pronomes/tratamento
{{PRONOMES_E_TRATAMENTO}}; local de estado {{LOCAL_DO_ESTADO}}; monitoramento
{{HORARIO_MONITORAMENTO}} ({{MODO_MONITORAMENTO}}); auditoria {{DIA_HORARIO_AUDITORIA}}; canal das
rotinas {{CANAL_DAS_ROTINAS}} (padrão: chat da instalação; destino e acesso:
{{CANAL_DESTINO_E_ACESSO}}); comando exato de coleta só no bloco cercado da seção própria abaixo,
nunca em code span nesta prosa nem em célula de tabela; frase de parada "{{FRASE_DE_PARADA}}". Quem
confere (auditor separado com o mecanismo (f) aprovado; sem (f), o executor por autochecagem
declarada) confere contra ESTES valores governantes da tabela abaixo e contra as tabelas de
mecanismos/exceções aprovados registradas na ficha de instalação (e resumidas aqui:
{{MECANISMOS_APROVADOS_RESUMO}}), não contra os padrões originais do repositório. Caminhos e
horários da tabela abaixo são os padrões aprovados; corrigido no bloco, vale o corrigido em todas as
linhas.
Backup dos arquivos anteriores: `{{CAMINHO_DO_BACKUP}}` (INVENTARIO.md com os 4 arquivos da raiz, o
estado existente — índice, fichas, outbox, superficies.json, roteiro, metodo/, scripts, evidências,
CONFIGs, Detail Files — e a definição dos agendamentos de mesmo nome existentes; estado existente
foi preservado/mesclado, agendamento de mesmo nome atualizado sem duplicar).

## Tabelas governantes (o auditor confere contra elas, não contra os padrões)

### Valores aprovados
| Valor | Valor governante | Fonte | Onde propagado |
|---|---|---|---|
{{TABELA_VALORES_APROVADOS}}

### Mecanismos aprovados
| Letra | Estado | Consequência | Destino |
|---|---|---|---|
{{TABELA_MECANISMOS_APROVADOS}}

### Exceções aprovadas
| Número original | Estado | Texto final |
|---|---|---|
{{TABELA_EXCECOES_APROVADAS}}

| Mecanismo | Onde mora (caminho real) | Como conferir que existe |
|---|---|---|
| Princípios | `~/SOUL.md` | ler o arquivo; nenhum placeholder entre chaves duplas não escapado (dado citado escapado ‹‹...›› não é placeholder) restante (notação de exemplo ‹ASSIM› não é placeholder) |
| Identidade | `~/IDENTITY.md` | ler o arquivo; nenhum placeholder entre chaves duplas não escapado (dado citado escapado ‹‹...›› não é placeholder) restante (notação de exemplo ‹ASSIM› não é placeholder) |
| Memória | `~/MEMORY.md` + Detail Files de slug fixo em `~/memory/topics/` (trabalho, formacao, objetivos, projetos, como-aprende, estudos, financas, familia-saude-valores, equipamentos, conteudo-publico, automacoes — só os nascidos com dado, com ponteiro na MEMORY; B1/B2/B3/B4/B9/B16/B18 não criam arquivo) | ler; seção sem dado foi apagada ou marcada "não informado"; ponteiro sem arquivo e arquivo sem ponteiro são defeito |
| Convenções (inclui os portões aprovados: auditor só com (f), registro só com (e), outbox só com (g), especificação só com (b)) | `~/AGENTS.md` | ler as regras 12–16; a 16 é a regra resumida completa do portão |
| Método operacional completo | `~/workspace/musimax-estado/metodo/metodo-operacional.md` | arquivo existe, placeholders preenchidos com os valores aprovados, links íntegros |
| Agente de Especificação (portão) | `~/workspace/musimax-estado/metodo/agente-de-especificacao.md` | arquivo existe, placeholders preenchidos com os valores aprovados, links íntegros |
| Como funciona junto (o conjunto) | `~/workspace/musimax-estado/metodo/como-funciona-junto.md` | arquivo existe, placeholders preenchidos, links íntegros |
| Instalação e primeira semana (guia) | `~/workspace/musimax-estado/metodo/instalacao-e-primeira-semana.md` | arquivo existe, placeholders preenchidos, links íntegros |
| Ficha de cada frente | `~/workspace/musimax-estado/frentes/<slug>/ESTADO.md` | uma ficha por frente respondida + `instalacao-musimax` |
| Outbox | `~/workspace/musimax-estado/outbox.md` | tabela com executor e versão, estados PENDENTE/EXECUTANDO/CONFIRMADO/INCERTO, chave por serialização exata e reivindicação sob trava `outbox.lock/` com dono.txt (executor/chave/versão/data-hora) e recuperação de trava órfã com reserva atômica do nome por criação exclusiva e renomeação da trava para dentro da reserva como `trava/`, gravando INCERTO/estado resolvido com executor de recuperação e versão+1 antes de remover a reserva inteira — Exclusão durante toda a recuperação (a mesma em OUTBOX, AGENTS regra 15, método, guia, README e INDICE): executor normal, antes de criar `outbox.lock/` e de novo logo depois de criar, confere se existe qualquer `outbox.lock.recuperacao-*/`; havendo reserva viva, espera e relê, nunca transiciona — se criou a trava na janela, remove a própria trava (só com token de posse conferido) sem transicionar e espera. Imediatamente antes do rename/escrita de qualquer transição, o executor normal reconfere reserva de recuperação, token da própria trava e versão esperada da linha — retomado depois de pausa maior que 15 minutos, essa reconferência é obrigatória antes de transicionar, sem exceção: divergiu qualquer um, não transiciona, solta só a própria trava com token conferido, relê e espera. A reserva tem dono próprio: quem a cria grava nela `dono.txt` no formato fechado exato do dono, sete linhas nesta ordem: `executor=`, `chave=`, `versao_esperada=`, `criado_em=`, `heartbeat=`, `prazo=`, `token=` (o mesmo formato da trava, sem linha extra, faltante ou duplicada), renova o heartbeat a cada no máximo 2 minutos e declara `prazo=` (padrão: `criado_em=` + 30 minutos; maior só o registrado na ficha/CONFIG, e `prazo=` nunca muda na renovação); reserva sem dono legível segue idade por mtime nas mesmas janelas de 5/15 minutos da trava. Só o recuperador que criou a reserva renomeia a trava órfã, reconferindo dono/heartbeat/mtime imediatamente antes da renomeação; segundo recuperador nunca renomeia trava viva nem reserva viva alheia, espera. Se a renomeação falhar (trava sumiu, mudou ou voltou a viva), o recuperador remove a própria reserva vazia — só ela, com token conferido e sem `trava/` dentro — antes de esperar, para reserva vazia nunca virar deadlock; reserva com `trava/` dentro nunca é removida nessa limpeza. Fonte da reserva, sem inventar chave/versão/sufixo: a reserva nasce sempre no formato fechado de sete linhas, mas com fonte nomeada quando a linha ainda não é identificável — dono da trava ilegível/ausente, nenhuma linha em EXECUTANDO ou mais de uma linha em EXECUTANDO. Nesses casos o recuperador gera o token, deriva a chave provisória como o sha256 hex de `musimax-reserva-provisoria` + token (64 hex, formato fechado válido, nunca chave de linha inventada), grava `versao_esperada=0` — o zero nomeado de antes da v1, nenhuma linha identificada ainda, nunca versão de linha presumida — e o sufixo do nome sai dessa chave provisória + executor + data/hora, pela mesma fórmula. Identificada a linha dentro da trava renomeada, o recuperador atualiza, com token conferido, só as linhas `chave=` e `versao_esperada=` do dono da reserva para a chave e a versão reais da linha, antes de transicionar — as duas linhas juntas, atomicamente (arquivo temporário na mesma pasta da reserva + rename, nunca estado intermediário com chave real e versao_esperada=0 nem o inverso); com mais de uma linha em EXECUTANDO, a reserva fica provisória (versao_esperada=0) até cada linha ser identificada, e a cada linha identificada o par chave=/versao_esperada= é atualizado atomicamente para ela antes da transição dela, uma por vez, sem chave única inventada para o conjunto e sem reusar a versão da linha anterior; sem linha identificável, a provisória permanece até o registro na ficha e no índice e a limpeza. Linha já identificável antes da reserva usa a chave/versão reais desde o nascimento. Múltiplas reservas abandonadas coexistindo: ordem escrita uma por vez, da mais antiga para a mais nova por `criado_em=` do dono ou, sem dono legível, por mtime (empate: nome em ordem lexicográfica); cada uma segue a ordem composta inteira na própria reserva do recuperador, nunca duas reservas abandonadas renomeadas para dentro da mesma reserva, e a seguinte só começa depois de a anterior transicionar/registrar e limpar. Corrida renomear trava/reserva que voltou viva, em todo ramo (trava simples, reserva abandonada, aninhada): depois de cada renomeação, reconferir dono/heartbeat/mtime dentro do destino renomeado (`trava/`, `reserva-anterior/`, `reserva-anterior/reserva-anterior/trava/`); aparecendo dono/heartbeat fresco (menos de 5 minutos) ou mtime mudado desde a observação, era viva — não transicionar nem executar, restaurar renomeando de volta ao nome original se ele estiver ausente (`trava/` para `outbox.lock/`, `reserva-anterior/` para o nome original da reserva) e remover só a própria reserva vazia; nome original ocupado por outra trava/reserva viva: manter o renomeado como evidência dentro da própria reserva, registrar na ficha e no índice e esperar — nunca duas reivindicações ao mesmo tempo nem remoção de dono fresco. Reserva abandonada (heartbeat vencido há mais de 15 minutos e prazo vencido, sem renovação na janela, ou mtime equivalente sem dono legível) é recuperável pelo segundo recuperador sob a mesma exclusão: ele cria a própria reserva por criação exclusiva e segue a ordem composta escrita do crash duplo (reserva abandonada e trava nova órfã do primeiro recuperador coexistindo): primeiro renomeia a `outbox.lock/` órfã vigente para dentro da própria reserva como `trava/`, depois renomeia a reserva abandonada para dentro da própria como `reserva-anterior/`, e só então adquire a trava nova própria e transiciona sob ela; sem trava vigente, renomeia só a reserva abandonada como `reserva-anterior/` e trata `reserva-anterior/trava/` (se houver) como a trava órfã antes de adquirir a trava nova; sem reserva abandonada, vale a ordem simples da trava órfã para `trava/`. Reserva aninhada: se a reserva abandonada já contém `reserva-anterior/` (crash do segundo recuperador), o terceiro recuperador repete a mesma ordem composta — trava vigente órfã para `trava/` da própria reserva, reserva abandonada do segundo para `reserva-anterior/` da própria — e o caminho nomeado da trava mais antiga é `reserva-anterior/reserva-anterior/trava/`; nenhum nível intermediário é achatado nem apagado antes de conferir, e a limpeza remove a reserva própria inteira, com as aninhadas, só depois da transição gravada e relida ou do registro na ficha e no índice; quem limpa a evidência é esse recuperador (segundo ou terceiro), depois da transição gravada e relida ou, sem linha identificável, depois de registrar o achado na ficha e no índice — sem conseguir conferir, mantém a reserva como evidência com pendência nomeada, nunca apaga no escuro. Logo após renomear a trava órfã, o recuperador adquire uma trava nova `outbox.lock/` com dono=recuperador, token único e heartbeat fresco — se a criação falhar porque outro executor ocupou a janela, espera essa trava sair e tenta de novo, nunca transiciona sem a trava nova. Dono inicial da trava e da reserva nasce por criação exclusiva (O_EXCL\|O_NOFOLLOW) dentro do diretório recém-criado: `dono.txt` já presente ali é plantado/corrida (hardlink para protegido incluído), nunca truncado nem escrito através — a aquisição aborta declarada, mantém a evidência como pendência nomeada e o token só existe depois de o `dono.txt` existir e ser relido; dono ilegível nunca vira dono por truncamento. Posse da trava é por token único no `dono.txt`: renovar heartbeat e soltar a trava só com token e identidade do diretório conferidos contra os da aquisição, soltando na ordem escrita (reconferir token e identidade do diretório, remover `dono.txt` só com a identidade da aquisição, reconferir o diretório e só então removê-lo); nunca escrever `dono.txt` alheio nem remover trava alheia — token divergente é parar e declarar, sem tocar. Isenção escrita do dono da reserva: `dono.txt` da reserva e da trava recuperada não é superfície monitorada nem protegida contra a própria recuperação — renomear trava/reserva e remover a reserva inteira depois da transição conferida não viola pasta protegida nem autorreferência; a isenção não cobre `dono.txt` de reserva ou trava viva alheia, que nunca é escrito, renomeado nem removido. Reserva e trava nova ficam de pé durante conferir a superfície real, reler a versão da linha imediatamente antes da escrita, gravar a transição e reler de volta; só então remove a reserva inteira e por último solta a trava nova. Transição de recuperação sem trava nova adquirida é proibida, e nenhum recuperador sobrescreve transição feita sob a trava nova de outro. (ou executor único designado, declarado aqui: {{EXECUTOR_UNICO_OUTBOX}}) |
| Superfícies monitoradas | `~/workspace/musimax-estado/superficies.json` | formato {"arquivos": [governantes da raiz, índice, fichas, outbox, roteiro, 4 docs de metodo/, Detail Files criados, CONFIGs, script, config, o próprio superficies.json, arquivo local de superfície registrada], "urls": [URLs públicas sem credencial/token e com host público]}; cobertura exata e fechada, a mesma do passo 4.6: em "arquivos" os 4 governantes da raiz (absoluto), INDICE.md, cada ficha criada, outbox.md, coerencia/ROTEIRO.md, os 4 docs de metodo/, cada Detail File criado (absoluto), cada `automacoes/<slug>/CONFIG.md`, scripts/coleta_estado.py, scripts/coleta-config.json, o próprio superficies.json e o arquivo local de cada superfície registrada (item de mecanismo rejeitado/caído sai da lista); em "urls" só URL pública registrada, sem credencial/token e com host público; fora sempre: auditorias/, evidencias/, base, pendente, trava, log e backup (única exceção temporária: o arquivo de teste do executor, só durante o teste, removido ao fim); login/JavaScript e agendamentos não são coletados pelo script; superfície nunca registrada não é monitorada; lido pelo script de coleta |
| Roteiro de coerência | `~/workspace/musimax-estado/coerencia/ROTEIRO.md` | uma entrada por superfície registrada com colunas superfície \| onde mora \| tipo (arquivo/URL pública/só-login) \| fonte de verdade \| números e termos \| coleta automática sim/não \| última leitura \| resultado; mensal letra por letra do que foi lido, amostragem declarada com método/tamanho/excluídos, veredito escopado, nunca absoluto |
| Script de coleta (regra fixa) | `~/workspace/musimax-estado/scripts/coleta_estado.py` + config criada `scripts/coleta-config.json` (superficies/base/raiz_estado/log/fuso absolutos) + base `scripts/estado-coleta.json` com pendente ao lado + log na pasta de evidências; comando exato aprovado registrado na seção "Comando exato de coleta" logo abaixo desta tabela, em bloco cercado — nunca em code span de uma crase nesta célula, porque comando com crase/quebra quebraria a célula (parâmetro vence config; script/config/base/log/evidências corrigíveis um a um no B16 e o fuso aprovado pelo --fuso/config (B3), propagados e testados executando no destino novo; relativo na config resolve contra a pasta da config, parâmetro relativo contra a pasta de trabalho do executor, "arquivos" relativo contra a raiz de estado) | coleta arquivo local + URL pública (status/tamanho/hash, sem credencial); decisão pelo código de saída (0 silêncio, 2 novidade/falha); coleta nunca absorve novidade antes do relatório (pendente), confirmação depois do relatório (--confirmar-base), restabelecimento só do item próprio (--restabelecer --proprio), todo disparo logado no fuso aprovado (sem fuso governante: carimbo sem deslocamento, tz=not-informed, nunca UTC) inclusive erro de argumento/config, trava de concorrência ao lado da base; base final confirmada + teste de silêncio (SEM_NOVIDADE/0) registrados na pasta de evidências (`auditorias/` com o mecanismo (f) aprovado; sem (f), `evidencias/` — toda menção a `auditorias/` nos arquivos instalados é substituída por `evidencias/` nesse ramo) |
| Rotina diária (só com o mecanismo (c) aprovado e A8 aprovado; (c) rejeitado/caído ou A8 não aprovado: esta linha sai inteira, nenhum agendamento diário é citado como vigente e a pendência fica nomeada na tabela de mecanismos) | agendamento vigente conforme o modo e a fase — modo executor conferido: `musimax-coleta-diaria` como vigente único do diário; antes da promoção, `musimax-monitoramento-diario` é só a rotina de despertar que confere o log 10 minutos depois e, promovendo, é removida; modo despertar: `musimax-monitoramento-diario` ({{HORARIO_MONITORAMENTO}}, {{FUSO_HORARIO}}; modo: {{MODO_MONITORAMENTO}}; sem Python/shell: ramo nomeado, pendência declarada, sem coleta/base/silêncio executados nem alegados; sem fuso governante: nenhum agendamento, modo "script executável, rotina pendente de fuso") | listar os agendamentos e conferir nome/horário/fuso contra os valores aprovados; modo executor musimax-coleta-diaria só vale com os 4 critérios e teste registrado na pasta de evidências; sem disparo manual para testar na instalação, o modo é "executor instalado, conferência pendente até o primeiro horário": todo disparo grava linha no log silencioso coleta-disparos.log na pasta de evidências (inclusive código 0), a rotina de despertar musimax-monitoramento-diario roda 10 minutos depois só para ler o log e, achando a linha do disparo agendado, registra a evidência de promoção aqui e na pasta de evidências, remove o agendamento de despertar e deixa musimax-coleta-diaria como agendamento vigente único do diário (sem linha: continua pendente, roda o script, reporta a falha do executor e mantém os dois nomeados com papéis distintos); sem os 4 critérios, é despertar curto no horário; canal conferido contra o aprovado |
| Auditoria mensal de coerência | agendamento `musimax-auditoria-coerencia-mensal` ({{DIA_HORARIO_AUDITORIA}}, {{FUSO_HORARIO}}; sem fuso governante: nenhum agendamento, "roteiro criado, agendamento pendente de fuso") | listar os agendamentos e conferir nome/horário/fuso (sem fuso governante, conferir a ausência dos dois agendamentos e a pendência declarada); segue o roteiro e revisa os scripts |
| Auditorias / evidências | `~/workspace/musimax-estado/auditorias/` (mecanismo (f) aprovado) ou `~/workspace/musimax-estado/evidencias/` (sem (f): só evidência de coleta/teste, nenhuma promessa de auditoria) | um registro por auditoria/evidência; com (f) e sem auditor disponível = "não auditado e pendente"; sem (f), só evidência de coleta/teste/autochecagem, nenhuma promessa de auditoria |
| Automação instalada (se houver; mais de uma, na ordem listada/colada) | ficha `frentes/<slug>/ESTADO.md` + `automacoes/<slug>/CONFIG.md` (objetivo, fonte de dados, cadência, canal + destino + acesso, limites, o que nunca fazer, comando/ferramenta, agendamento (nome, modo ou pendência declarada), superficies, roteiro, evidência e bloqueio) + agendamento `musimax-automacao-<slug>` | registro do ramo da tabela fechada conferido por automação (este índice só existe no ramo completo): ficha, configuração nomeada com campos fechados, agendamento na lista (ou pendência declarada, inclusive conexão faltante), superficies.json com ficha, CONFIG.md e Detail File de automações (se criado) em "arquivos" e URL pública em "urls" (cobertura exata do passo 4.6), roteiro, memória; evidência da primeira execução ou bloqueio exato na ficha; sem (a), sem A1 ou sem destino fixado, registro reduzido: CONFIG.md em `~/workspace/automacoes/<slug>/` + linha na MEMORY, auditado como reduzido |

## Comando exato de coleta (formato fechado)

Credencial em qualquer forma real (a mesma regra no README, no método, no guia, nos governantes e no
script): nome sem aspas com entidade HTML numérica/nomeada em texto e em pares de URL, separador
nomeado `&colon;`/`&equals;`, escape `\x3a`/`\x3d`, dois-pontos/igual de largura total, XML
`<password>valor</password>`, namespace (`<ns:password>`, dois-pontos em qualquer posição da
tag/atributo (`<:password>`, `<a:password:b>`), atributo sensível em tag comum e `ns:password=`) e
equivalentes, valor na primeira linha não vazia seguinte sem indentação (linhas em branco entre não
quebram; limite explícito: só essa linha, as seguintes não) quando a linha termina no separador sem
valor, homóglifo maiúsculo/minúsculo e tabela de homóglifos completa para a família (Σ e demais
gregos/cirílicos que imitam letra latina) normalizados antes da conferência em texto, URL e arquivo
e leetspeak no nome (`p4ssword`, `passw0rd`) e arquivo
`password-<segredo>`/`password.<segredo>`/`secret.<segredo>` (composição invertida: qualquer
separador não-alfanumérico depois de prefixo sensível mascara tudo depois do primeiro separador em
todo componente do caminho e da URL, preservando só a extensão final conhecida da lista sem valor —
`password.txt` sem valor fica, extensão antes do segredo, segredo curto como extensão final e
extensão desconhecida mascaram; espaço em texto solto vale igual a chave, `password <frase>` e
`secret.txt <frase>`; nome sensível com mais de 80 caracteres mascara igual; sobremáscara de
caminho/prosa declarada, `password-policy.txt` vira `password-***.txt` e a identidade fica pelo
hash) mascarado em saída/log e na chave `file:` da base/pendente com hash do item, sem quebrar
identidade nem duplicado; `author`, `monkey` e `passaporte` preservados. Limite declarado: segredo
opaco sem nome sensível reconhecível não é distinguível de dado público.

Pai, corrida e prazo (a mesma regra no README, no método, no guia, nos governantes e no script):
pasta pai inexistente só nasce componente a componente por `dir_fd` depois de fixar e conferir cada
ancestral contra os proibidos — nunca dentro da trava nem de destino proibido, na gravação atômica,
no log e na aquisição da trava; temporário conferido pelo fd (chmod/chown/xattr pelo fd, troca por
link/exchange atômico onde o sistema oferece, identidade do alvo conferida depois), hardlink com
contenção reconferida antes de truncar, log criado nunca apagado em erro (não leva linha alheia nem
a própria durável), posse da trava reconferida antes de cada escrita de pendente/base, janela
residual declarada onde o sistema não oferece troca atômica e contenção sem `/proc` (não-Linux)
fail-closed; prazo total de 900 segundos desde o disparo, cobrindo resolução, protegidos, trava,
base/pendente e coleta, e pasta pai enorme lida por `scandir` limitado em entradas e prazo interno;
trava nascida como pasta temporária única renomeada sem substituir, dono criado, renovado e removido
só por `dir_fd` fixado na aquisição (identidade divergente na aquisição ou depois falha sem efeito
na trava vítima) Limite `dir_fd`/Windows declarado: `dir_fd` fixado é mecanismo POSIX (Linux/macOS);
o Python no Windows não suporta `dir_fd` e lá o script sai FALHA declarada sem prometer trava nem
escrita atômica — promessa igual ao mecanismo. Remoção do pendente em todo modo (coleta, confirmação
e restabelecimento) reconfere a posse antes de remover, URL tem prazo de 60 segundos e o total
restante em cada abertura e em cada salto de redirecionamento (timeout da operação é o menor dos
dois, recalculado por salto; servidor lento no redirecionamento é FALHA de prazo, nunca espera nova
por salto) e a janela de queda do processo no exchange é nomeada: morto depois do exchange e antes
de apagar o temporário, sobra `.coleta-*.tmp` com o conteúdo antigo ao lado do alvo novo, sem
limpeza automática prometida.

Horário de verão (regra instalada, a mesma nos governantes, no método e nos templates): horário
local inexistente no dia da virada roda uma vez só, no primeiro instante válido depois dele,
declarado no relatório/log; horário ambíguo repetido roda uma vez só, na primeira ocorrência, nunca
duas — disparo único por rotina e dia aprovado.

Slug de frente/automação: no máximo 48 caracteres cortando no último hífen dentro do limite; slug
longo sem hífen nos primeiros 48 caracteres tem corte duro em 48, e sufixo de colisão/reserva entra
dentro do limite (base encurtada para caber o sufixo em 48).

O comando exato aprovado mora só aqui, em bloco cercado — nunca em code span de uma crase em célula
de tabela nem em prosa. A cerca tem uma crase a mais que a maior sequência de crases do comando
(mínimo três); comando com quebra de linha vai inteiro dentro do bloco, sem resumir nem quebrar em
dois comandos.

```text
{{COMANDO_EXATO_COLETA}}
```


Exceções permanentes aprovadas (o mesmo texto em todos os arquivos governantes — SOUL, IDENTITY,
AGENTS, MEMORY, este índice, cada ficha, outbox, Detail Files e os 4 docs de metodo/ —, sem remissão
no lugar do texto): {{EXCECOES_APROVADAS}}. Adicionais: {{EXCECOES_ADICIONAIS}}. Pastas protegidas:
{{PASTAS_PROTEGIDAS}}.
