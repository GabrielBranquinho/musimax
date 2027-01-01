# Instalação e primeira semana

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
entra.  Quoting do comando literal aprovado, regra única: cada valor substituído é UM argumento; em
shell POSIX vai entre aspas simples, com cada aspas simples interna trocada por '\'' — espaço, aspas
duplas, $, ;, &, |, <, >, crase e quebra de linha dentro das aspas simples são literais, sem
expansão nem comando novo, e o mesmo vale para `--proprio '<item>'` (item com quebra de linha
inclusive) e --fuso 'não informado'; executor sem shell POSIX recebe a lista de argumentos (argv) ou
o --config, nunca o texto colado sem aspas. Valor começando com -- na forma com espaço (--proprio
'--algo') é aceito pelo parser; só token exatamente igual a parâmetro/flag conhecido conta como
valor ausente nessa forma e usa a forma `--proprio='<item>'`, que aceita qualquer valor não vazio.
Parâmetro repetido é FALHA reason=repeated_parameter (única exceção --proprio, que acumula; item
repetido conta uma vez), chave JSON duplicada na config, em superficies.json, na base ou no pendente
é FALHA reason=duplicate_json_key (na config/superficies, nenhuma linha de log — caso 5 dos cinco
casos sem linha; na base/pendente, linha de log normal com essa FALHA e base/pendente intactos,
salvo outro dos cinco casos), e valor na forma `--parâmetro=<valor>` também é um argumento só;
ambiguidade de invocação (repetido, duplicada, desconhecido, valor ausente) é fail-closed do log:
nenhuma linha escrita em destino nenhum, saída com FALHA reason=log_protected_unenumerable junto da
falha original, e --log sem valor nunca cai para o log da config. Saída e log do script são tokens
neutros em qualquer idioma (SEM_NOVIDADE/BASE_CONFIRMADA/BASE_RESTABELECIDA; NOVIDADE/FALHA
`reason=<código>` item=/detail= em texto JSON de uma linha só; log tz=/mode=/exit=/output=), sem
português fora da lista de exceções. --confirmar-base sem arquivo pendente: sem novidade,
SEM_NOVIDADE código 0 e nada confirmado; com novidade, FALHA reason=confirm_no_pending código 2.

> **Rótulo:** este é o guia da instalação **manual (alternativa)** e da
> primeira semana. O caminho principal é o prompt único do
> [README](https://github.com/GabrielBranquinho/musimax) — colar, responder uma vez, pronto. Use
> este
> guia se preferir copiar arquivo por arquivo, ou para os testes da
> primeira semana depois de instalar por qualquer caminho.

> **Em uma frase:** você copia quatro arquivos-modelo para a sua conta do Muse,
> preenche os espaços marcados, aprova um bloco único de padrões — e na primeira
> semana testa, de propósito, as três coisas que fazem o sistema valer a pena:
> discordância fundamentada, delegação com ficha e correção que vira regra.

Tempo de instalação **estimado** (estimativa do autor, sem medição pública
em instalações de terceiros; varia com seus arquivos e respostas): 30 a
60 minutos no total, cerca de 15 de atenção sua na resposta ao bloco
único; o resto é leitura, escrita e conferência do agente. Não precisa saber programar. No caminho
principal
são exatamente 2 comandos seus: colar o prompt do README e responder uma
vez ao bloco único. Se travar em algum passo, o erro mais
comum de cada etapa está listado na seção 6.

Caminho, horário e nome de agendamento citados neste guia são os padrões aprovados do bloco (A7/A8):
valor corrigido na calibração substitui todas as ocorrências na cópia instalada em `metodo/`.

Antes de começar, vale ler [como-funciona-junto.md](como-funciona-junto.md)
para saber o que cada arquivo faz. Este guia é o passo a passo; aquele é o
porquê.

---

## 1. Pré-requisito

- **Uma conta Muse ativa**, com acesso aos arquivos do agente (`SOUL.md`,
  `IDENTITY.md`, `MEMORY.md`, `AGENTS.md`) e ao espaço de trabalho
  (`~/workspace/`). É nesses arquivos que o MusiMax mora: ele não é um
  programa separado, é o conteúdo e as regras dentro deles.
- **Python 3 e shell para o script de coleta** (mecanismo (c)): sem interpretador `python3` ou sem
  shell/executor capaz de rodar o comando exato aprovado, vale o ramo sem Python/shell nomeado
  abaixo — instalação continua, silêncio do script não é prometido.
- **Os templates deste repositório** (pasta `templates/`), baixados ou abertos
  para copiar.
- **Atenção para responder ao bloco único** (estimativa: cerca de 15 minutos). Não instale com
  pressa entre
  duas reuniões: a qualidade da MEMORY inicial decide quanto o agente vai
  acertar na primeira semana.

> **Segurança, antes de tudo:** nenhum template pede senha, token, chave ou
> dado bancário — e você nunca deve escrever credencial em arquivo de memória
> ou convenção. Se algum modelo que você encontrar por aí pedir isso, não é
> deste sistema. Senha mora no cofre de credenciais da plataforma, nunca em
> texto.

## 2. Calibração: bloco único numerado, 2 comandos no total

**Ambiente primeiro, automação depois.** A sequência canônica é a mesma
no prompt, neste guia e no método: ler repositório e arquivos atuais da
pessoa → bloco único (mecanismos A1 e exceções A2 corrigíveis/rejeitáveis
na mesma resposta) → inventário e backup datado conferido contra o
INVENTARIO.md, antes de qualquer escrita (inclusive tabelas, índice,
ficha e MEMORY) → tabelas de aprovados registradas → 4 arquivos
mesclados com a precedência da fusão → mecanismos
aprovados criados nos destinos nomeados (índice, método com os 4
documentos preenchidos, fichas, Detail Files com dado, outbox,
superfícies, roteiro de coerência, script testado com base provisória confirmada e coleta
SEM_NOVIDADE,
auditorias) → as rotinas aprovadas agendadas e conferidas na lista, no
canal aprovado → automação pedida/colada construída, testada e registrada
por completo → **linha de base final e teste de silêncio, depois da
última escrita monitorada** → auditor separado confere a instalação (sem o mecanismo (f): sem
auditor, com o mapa de remoção do A1 aplicado e a evidência em `evidencias/`) →
relatório final sem pergunta nova, no canal aprovado (sem A8 aprovado: este chat da instalação,
nomeado assim). O prompt completo, com os itens
A1–A11, B1–B18 e o plano de fusão (parte C), está no
[README](https://github.com/GabrielBranquinho/musimax) — ele é a fonte única do texto de instalação;
este
guia não repete uma segunda versão para não divergir.

O que esperar — e o que cobrar:

- **Exatamente 2 comandos seus:** colar o prompt (com automação/documento
  juntos, se quiser) e responder uma vez ao bloco único. Pergunta fora do
  bloco, confirmação do que já está no bloco ou segundo onboarding para a
  automação é defeito — corrija na hora; essa já é a primeira correção
  virando regra (seção 5, teste 3).
- **Leitura antes da fusão.** O plano de fusão (parte C) só aparece depois
  de o agente ler seus arquivos atuais, dizendo o que existe e o que será
  preservado. Backup datado em
  `~/workspace/backup-antes-do-musimax-AAAA-MM-DD/` com inventário
  (existente com tamanho ou "inexistente na instalação"), precedência
  explícita (exceção aprovada e pasta protegida governam sobre regra
  existente contrária, suspensa e citada; correção do bloco vence
  template e regra existente; fato/regra seu vence o template no resto),
  nada seu apagado em silêncio — tudo aprovado no mesmo
  "aprovado", sem comando extra.
- **Ele escreve só o que tem fonte.** Resposta sua, arquivo anterior,
  documento anexado ou padrão do bloco. Fato "completado" sem fonte na
  MEMORY contamina tudo depois; campo sem fonte, em item aprovado, é "não informado" ou
  seção apagada; em item B não aprovado, é seção pendente nomeada pelo mapa determinístico, nunca
  destino de branco.
- **Mecanismo prometido = destino criado e conferido.** Índice, método com
  os 4 documentos em `~/workspace/musimax-estado/metodo/` (placeholders
  preenchidos, links íntegros), regra 16 do
  portão no AGENTS com o SOUL mandando consultá-la, ficha por frente,
  outbox, `superficies.json` no formato declarado, roteiro de coerência
  derivado das superfícies registradas, os agendamentos aprovados
  listados contra os valores aprovados com canal conferido (ou pendência
  declarada), automação com o registro do ramo da tabela fechada do destino da automação e evidência
  ou bloqueio no destino do ramo
  exato e, depois da última escrita monitorada, linha de base final +
  teste de silêncio registrados na pasta de evidências (`auditorias/` com (f); sem (f),
  `evidencias/`). Sem essa
  evidência, o relatório declara a pendência — não afirma que está de pé.
- **Auditor separado da instalação** (se o mecanismo (f) foi aprovado;
  rejeitado, o relatório declara "auditoria rejeitada na calibração" e a
  evidência de coleta/teste fica em `evidencias/`). Quem instalou não se
  audita: um agente separado confere, contra as tabelas de aprovados e
  com checklist derivado delas (só cobra mecanismo aprovado; sem (a),
  audita o registro reduzido como reduzido), zero placeholder e links íntegros em todos os
  arquivos instalados, mecanismo rejeitado ausente como regra vigente,
  lista final de exceções, adicionais e pastas protegidas idênticas em
  todos os arquivos governantes sem remissão, nenhum exemplo fictício em
  arquivo governante e os de `metodo/` rotulados, precedência aplicada,
  regra 16 do portão se aprovada, backup contra o inventário,
  preservação, destinos (incluindo roteiro de coerência), fusão com inventário/backup/fusão também
  do estado existente (local atual e aprovado, índice, fichas, outbox e trava, superficies.json,
  roteiro, metodo/, scripts e base, auditorias/evidencias com o log, CONFIGs, Detail Files e
  agendamentos de mesmo nome com definição registrada), preservando/mesclando o estado sem duplicar
  agendamento — agendamento existente de mesmo nome segue UMA VERDADE SÓ, campo a campo (horário,
  fuso, canal, comando/destinos): correção expressa no bloco para aquele campo (inclusive destino
  corrigido no B16, para o comando) vence e o agendamento existente de mesmo nome é atualizado no
  lugar, depois do backup, só nesse campo, para o valor expresso; silêncio naquele campo contra
  definição existente diferente do padrão preserva o campo existente como valor governante, registra
  "padrão não aplicado por agendamento existente contrário" na tabela e propaga o existente para
  arquivos e comando; sem agendamento existente, vale o padrão aprovado. Nunca atualizar campo em
  silêncio nem preservar campo corrigido expressamente; comando antigo só sobra vigente no campo
  preservado por silêncio, e aí ele é o governante declarado, não resíduo, e nunca há duplicação;
  sem poder atualizar campo corrigido expressamente, desativa/remove o antigo e cria o aprovado
  conferindo a lista, e sem poder nenhum dos dois a rotina não é declarada de pé nesse campo e a
  pendência exata é declarada, subcampo parcial com destino fechado (B7 prazo sem objetivo
  registrado sem inventar objetivo; B15 sem conta mantém a seção e as regras respondidas, sem
  superficies/roteiro; pendência B8/B9 sub-subcampo a sub-subcampo sem descrição/dono/data
  inventados; primeira linha da MEMORY sem vírgula resíduo; IDENTITY existente × B2 em branco
  preserva traço/emoji no silêncio e substitui na resposta), outbox com executor/versão/trava,
  script, agendamentos com canal e modo
  conferidos, automação com o registro do ramo da tabela fechada e teste de silêncio depois
  dela. Sem auditor
  disponível, o relatório diz "instalação não auditada e pendente de
  auditoria".
- **Exceções e pastas protegidas em voz alta no relatório:** a lista final aprovada (padrão: (1)
  gastar qualquer valor; (2) comercial, proposta ou sensível; (3) excluir ou cancelar; (4) falar por
  você fora do texto aprovado; (5) tornar público o que é privado; (6) reescrever histórico), mais
  as adicionais respondidas ou "nenhuma adicional" só com A2 aprovado e B18 aprovado em branco (sem
  A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase), e as pastas protegidas ou
  "nenhuma declarada" só com os dois explícitos: A6 aprovado e B16 aprovado em branco (um só dos
  dois, ou qualquer um não aprovado: seção pendente nomeada, nunca essa frase) (item não aprovado:
  seção pendente nomeada, nunca essas frases; hierarquia: o mapa do bloco vence instrução
  incondicional de template/guia) — mesmo texto em todos os arquivos governantes, sem remissão. Se
  divergir entre arquivos, é defeito a corrigir no mesmo ciclo.

Aprovação só A ou A+B parcial segue o mapa determinístico do passo 3 do prompt: item B aprovado em
branco usa o destino de branco do próprio item; item B não aprovado nunca usa destino de branco nem
valor presumido — a parte dependente fica como seção pendente nomeada ("Pendente de aprovação —
`B<n>` (`<tema>`): nenhum dado, destino de branco ou valor presumido aplicado") nos arquivos
governantes indicados no mapa, sem placeholder, sem "nenhuma adicional" (B18), sem "nenhuma
declarada" (B16), sem nome inventado (B1/B2), sem seção apagada de B5–B15 não aprovado e sem ficha,
Detail File, automação ou fuso de item não aprovado; o auditor usa a variante pendente desse mapa,
com zero placeholder também nas seções pendentes. Idioma corrigido na resposta não gera pergunta
extra nem frase exata sem aprovação: a frase de parada é a exata escrita pela pessoa, ou o
equivalente literal aprovado pela regra do A3, ou a seção pendente nomeada quando não houver
equivalente inequívoco; o idioma da resposta, sozinho, não corrige o A3. RAMO SEM PYTHON/SHELL
(nomeado e condicionado): só existe se o mecanismo (c) estiver vigente — o que exige (a) vigente;
(c) rejeitado, ou caído porque (a) foi rejeitado, o ramo não se aplica: nenhum script, config ou
`superficies.json` é instalado por este ramo, nenhuma rotina diária de leitura é criada e nenhuma
pendência de Python/shell é declarada. Com (c) vigente e sem interpretador `python3` ou sem
shell/executor capaz de rodar o comando exato aprovado, script, config e `superficies.json` são
instalados e o comando fica registrado, mas coleta, linha de base, teste de silêncio e teste de
executor NÃO são executados nem prometidos; a pendência é nomeada só em destinos existentes nesse
ramo (índice, ficha de instalação, MEMORY, AGENTS e relatório — sem (a) não há índice nem ficha, e
sem (a) o (c) caiu, logo o ramo nem abre). Novidade sem base não se promete: sem linha de base
executada, a rotina diária de despertar, com fuso e canal aprovados, lê as superfícies registradas e
compara só contra o último registro manual de referência gravado na ficha de instalação e no índice
(superfícies lidas, data/hora e fato observado); na primeira leitura, sem referência anterior, grava
essa referência e reporta "referência manual inicial registrada — novidade anterior não aferível",
sem alegar novidade nem silêncio; nas seguintes, só reporta diferença contra essa referência ou
falha de leitura, atualizando a referência depois de reportar; sem destino gravável para a
referência, reporta o estado lido a cada rodada declarando novidade não detectável — nunca silêncio
como se fosse `SEM_NOVIDADE`. O auditor confere a pendência nomeada, a referência manual e a
ausência de evidência falsa, sem reprovar pela execução ausente; quando houver Python/shell, a linha
de base final e o teste de silêncio rodam antes de qualquer alegação de silêncio.

Aprovação só de B ("só B", "só B1–B8" ou B/C sem A) não instala nada deste guia: nenhum template,
mecanismo, exceção, tabela, rotina, automação ou fusão; o único arquivo de destino é
~/workspace/musimax-dados-aprovados.md (já existindo: backup datado com INVENTARIO.md só dele,
conferido, antes de acrescer; inexistente: criado sem backup, nada a perder) com os dados B
aprovados em prosa e os não aprovados como pendência (dentro de pasta protegida do B16 aprovado ou
sem escrita possível, nenhum arquivo e bloqueio declarado no chat), e o relatório sai no chat da
instalação. Idioma corrigido no bloco traduz a prosa instalada; as exceções técnicas da lista única
do cabeçalho deste guia ficam exatamente como escritas, item a item, e o auditor confere por essa
mesma lista. Guarde o bloco respondido ou um resumo dele na ficha
`frentes/instalacao-musimax/ESTADO.md`: é a evidência do que foi combinado.

BORDAS ENUMERADAS — aprovação parcial qualquer subconjunto, rejeição, destinos e escrita (regra
única, a mesma no prompt, no método, no guia, no como-funciona-junto e no critério do auditor;
divergência é defeito). Leitura da resposta única, fechada: "aprovado" sozinho aprova A+B+C
inteiros; correção/rejeição nomeada sem lista de aprovação (ex.: "A1 sem (g)", "A2 sem (3)", "B8:
...") aprova A+B+C com aquela correção/rejeição; lista explícita ("só A3 e A5", "aprovado: A1,
B1–B8", "só B") aprova exatamente os itens listados e nenhum outro — item não listado é NÃO
aprovado, nunca silêncio-padrão; silêncio só vale dentro de item aprovado, subcampo a subcampo. Item
B aprovado não aprova o A correspondente nem cria mecanismo, destino ou rotina dele; item A aprovado
não aprova dado B. Parte C não aprovada: nenhuma fusão nem sobrescrita de arquivo existente —
instala só em destino novo/vazio aprovado e o conflito fica pendência nomeada; C aprovada sem nenhum
A cai no ramo só-B (registro único, nada instalado). Mapa determinístico de A não aprovado, item a
item, qualquer subconjunto: A1 não aprovado = nenhum mecanismo (a)–(i) instalado, só os demais A
aprovados valem nos 4 arquivos; A2 não aprovado = nenhuma exceção padrão vigente (B18 aprovado, se
houver, é a lista inteira, renumerada; sem B18, seção pendente nomeada e nenhum ato irreversível,
gasto ou efeito externo sem decisão expressa no caso); A3 não aprovado = idioma/tom/humor pendentes
(B4 aprovado fixa só o idioma; sem B4, a prosa fica no idioma em que o bloco foi apresentado,
registrado como idioma de apresentação não aprovado, frase de parada pendente); A4 não aprovado = B2
aprovado vale sozinho, sem B2 nome existente é preservado e papel/traços/emoji ficam pendentes, sem
padrão; A5 não aprovado = autonomia e frase de parada pendentes, só leitura e o registro aprovado,
nenhuma rotina ou efeito por autonomia presumida; A6 não aprovado = B16 aprovado vale sozinho, sem
B16 pastas protegidas pendentes, nunca "nenhuma declarada"; A7 não aprovado = B16 aprovado fixa os
destinos, sem B16 cada destino de estado/método/roteiro/outbox/script/config/superfícies/evidências
fica pendente por fonte e mecanismo que precisa dele (a/c/e/g/h) fica pendente por destino, sem
criar a pasta padrão; A8 não aprovado = nenhuma rotina A8 criada nem atualizada, horários/canal
pendentes (automação B17 com cadência própria pode agendar se houver fuso governante e plataforma);
A9 não aprovado = estilo pendente (arquivo de estilo B15 aprovado vale sozinho; sem ele, a regra de
texto em nome da pessoa fica só com o não inventar contexto, sem a frase padrão); A10 não aprovado =
B10 aprovado vale sozinho, sem B10 jeito de aprender/decidir pendente e as frases do padrão A10 saem
do corpo dos arquivos; A11 não aprovado = nenhuma automação construída, mesmo com B17 respondido ou
prompt colado (fica registrada como pendente), rotinas A8 independentes não mudam. Agendamento
existente × mecanismo rejeitado, caído, A8/A11 não aprovado, sem fuso governante ou plataforma sem
agendamento: agendamento de nome musimax-* desse mecanismo nunca é atualizado nem mantido ativo como
vigente — a definição é registrada no inventário/backup e ele é desativado; plataforma que não
desativa, ele NÃO é removido por regra automática (remover é excluir/cancelar, exceção A2: com A2
não aprovado, e mesmo com A2 aprovado sem decisão expressa no caso, remoção só com decisão expressa
minha no caso concreto, registrada; sem essa decisão, pendência exata nomeada declarando o
agendamento não desativável aguardando decisão); sem poder desativar, pendência exata declarada,
rotina não declarada de pé e disparo que ocorrer só grava log/registro, sem efeito nem relatório. O
auditor confere na lista de agendamentos lida de volta: nenhum agendamento ativo de mecanismo
rejeitado/caído/não aprovado, e o destino dessa conferência é a tabela de mecanismos aprovados mais
a lista lida. Agendamento de mesmo nome cuja definição não é a do mecanismo (comando/destino não
reconhecível e sem registro anterior) não é sequestrado: colisão declarada e o aprovado nasce com
sufixo -2 registrado em todos os arquivos. Escrita e backup, toda escrita da instalação sem exceção
(4 arquivos, estado, metodo/, ficha, outbox, config, superficies.json, roteiro, Detail File,
CONFIG.md, evidência, log e backup): antes de escrever, conferir o destino sem abrir — symlink
(inclusive pendurado) só é escrito pelo alvo se o alvo estiver dentro do destino aprovado e fora de
pasta protegida, e o link é preservado; hardlink, grafia que só difere na caixa ou grafia NFC × NFD
do mesmo nome é o mesmo arquivo/destino por fail-closed — normalização Unicode na contenção, no
mesmo destino, no log, no item monitorado e no destino corrigido, porque mount insensível a
normalização funde NFC e NFD — em qualquer sistema ou pasta (macOS, Windows e Linux, inclusive mount
que não distingue caixa, pasta vazia, pasta só de dígitos/símbolos e raiz, destino ainda inexistente
incluído), salvo prova de que a pasta distingue caixa — entrada existente com letras dentro da pasta
cuja grafia de caixa trocada não é o mesmo arquivo, ou os dois arquivos existindo como inodes
distintos —, caso em que são arquivos distintos; falso positivo vira pendência declarada, nunca
escrita sobre protegido, e o outro nome é conferido contra governante/protegido antes, preservando o
inode ou declarando pendência; FIFO, dispositivo, socket ou diretório no lugar de arquivo é
pendência nomeada, nunca aberto, apagado nem substituído; pasta de destino symlinkada para fora do
aprovado ou para pasta protegida é pendência, sem escrita pelo apelido; arquivo existente acima de
100.000.000 de bytes não é copiado para backup nem sobrescrito — inventário registra nome, tamanho e
data, e a pendência é declarada. Backup não segue symlink para fora do aprovado: copia o link como
link, ou o alvo só se dentro do aprovado, declarando no inventário qual foi. Propagação frase a
frase de A10, tom (A3/B2), papel (A4/B2) e estilo (A9/B15) corrigidos, rejeitados ou não aprovados:
preencher placeholder não basta — cada frase do corpo que afirma o padrão (AGENTS regras 2, 3, 9 e
11; IDENTITY Quem sou, Personalidade, Relação, Papel no desenvolvimento, Como penso e me comunico,
Identidade profissional e Essência; SOUL seção 6; MEMORY Quem é e como aprende; metodo/, guia e
como-funciona-junto instalados) é substituída pela frase aprovada ou removida, e o auditor busca os
termos do padrão não vigente fora da tabela de aprovados. Vazamento de rejeitado, caído ou não
aprovado, mecanismo e exceção, todo arquivo: a remoção inclui título de seção/regra, numeração
(regras e seções renumeradas e toda remissão "regra N"/"seção N"/item atualizada), destino,
agendamento, superficies.json, roteiro, comando, placeholder, exemplo e menção como vigente em
FAQ/relatório — sobra só a linha na tabela de aprovados e a consequência no relatório; em especial
SOUL seção 14 itens 4, 5, 10 e 11 por mecanismo, AGENTS regras 1, 3, 5, 7, 12, 13, 14, 15 e 16, e
sem o mecanismo (a) nenhum destino sem estado (índice, ficha, outbox, roteiro, superficies.json,
Detail File) é citado como existente, vale o registro reduzido nomeado. Exceção rejeitada sai de
todas as listas, a lista final renumera e o texto rejeitado só fica na tabela. Escape de Markdown em
toda tabela instalada (índice valores/mecanismos/exceções/destinos, outbox, roteiro, ficha, Detail
Files): célula escapa, nesta ordem: barra invertida como `\\`, barra vertical como `\|`, crase como
`` \` ``, colchetes como `\[` e `\]`, parênteses sempre como `\(` e `\)` (sem julgamento de se
formariam link), exclamação sempre como `\!` e ênfase literal como `\*`, `\_` e `\~` (formas em code
span: o que se lê é exatamente o que se escreve) (dado literal em célula nunca vira link, imagem nem
ênfase), quebra de linha como `<br>` e `<`, `>` e `&` como entidade (`&lt;`, `&gt;`, `&amp;`) quando
não é HTML pretendido, com a contagem de colunas conferida na leitura de volta; dado dentro de code
span usa cerca de crases maior que a maior sequência de crases do conteúdo, barra vertical escapada
mesmo dentro do span e nenhum escape de barra invertida dentro do span (dentro é literal); comando
exato ou caminho com crase ou quebra de linha nunca vai em code span de uma crase — vai em bloco
cercado com cerca maior que a maior sequência de crases do conteúdo, ou como lista de argumentos
JSON; Limites fechados da coleta: superficies com até 10.000 itens (arquivos+urls; acima, FALHA sem
coletar nenhum — e o limite vale antes de enumerar os protegidos do log, sem lista enorme nem
comparação item a item), duplicado resolvido conferido em tempo linear por identidade/caminho em
tabela hash com caixa só nos representantes de mesmo casefold, prazo total de 900 segundos desde o
disparo cobrindo resolução de destinos, enumeração dos protegidos, trava, leitura de base/pendente,
duplicado, assinatura de arquivo e DNS/open/leitura de URL, cada URL em no máximo 60 segundos desde
o seu início e o total restante em cada abertura e em cada salto de redirecionamento (timeout da
operação é o menor dos dois, recalculado por salto; servidor lento no redirecionamento é FALHA de
prazo, nunca espera nova por salto), trava nascida como pasta temporária única renomeada sem
substituir, dono criado, renovado e removido só por `dir_fd` fixado na aquisição (identidade
divergente na aquisição ou depois falha sem efeito na trava vítima), remoção do pendente em todo
modo (coleta, confirmação e restabelecimento) reconfere a posse antes de remover, janela de queda do
processo no exchange nomeada (morto depois do exchange e antes de apagar o temporário, sobra
`.coleta-*.tmp` com o conteúdo antigo ao lado do alvo novo, sem limpeza automática prometida) e item
restante como FALHA declarada de prazo — coleta enorme sempre termina; idade da trava pelo mtime
mais recente entre diretório e dono.txt (heartbeat fresco de coleta de até 900 s nunca parece
obsoleto só pelo mtime do diretório). Contenção do log e da gravação de base/pendente pela
identidade do pai fixado por fd (dir_fd), não pelo caminho — pai symlink para a trava/pasta
protegida, pai renomeado para dentro da trava depois da fixação e alvo ainda inexistente dentro dela
são FALHA sem criar nada; todo open de pasta é O_NONBLOCK + fstat de diretório (pai FIFO nunca
pendura); temporário e rename dentro do pai fixado, nenhum passo reabre por caminho; pasta pai
inexistente só nasce componente a componente por dir_fd depois de fixar/conferir cada ancestral
contra os proibidos (nunca dentro da trava/proibido, na gravação, no log e na trava), temporário
conferido pelo fd com chmod/chown/xattr pelo fd e troca por link/exchange atômico onde o sistema
oferece, hardlink com contenção reconferida antes de truncar, log criado nunca apagado em erro,
posse da trava reconferida antes de cada escrita de pendente/base, janela residual declarada sem
troca atômica, contenção não-Linux sem /proc fail-closed e pasta pai enorme por scandir limitado,
linha escrita até completar com fsync de arquivo e pasta (escrita curta continua; write 0 é FALHA
declarada; escrita parcial do sistema pode intercalar com linha de outro processo — fsync é
durabilidade, não atomicidade da linha; remoção do pendente que falha nunca é engolida atrás de
SEM_NOVIDADE); título com quebra ou # vira uma linha só escapada; URL com espaço ou parêntese vai
sem link ou com destino escapado. Linha do outbox em EXECUTANDO sem trava tem reivindicado em,
heartbeat e prazo no formato fechado do template OUTBOX: sem heartbeat renovado e com prazo vencido,
a recuperação roda mesmo sem trava órfã. Gramática fechada da resposta única: formas aceitas são (1)
"aprovado", "ok", "sim" ou "pode" sozinhos = A+B+C inteiros; (2) lista explícita de itens/partes
("só A", "só B1–B8", "aprovado: A1, B1") = exatamente os listados; (3) correção/rejeição/exclusão
nomeada ("A1 sem (g)", "A2 sem (3)", "B8: ...", "aprovado só A, menos A8" = A1–A7 e A9–A11, B e C
não aprovados) — exclusão/rejeição expressa vence inclusão e aprovação genérica no ponto nomeado,
lista vence "aprovado" genérico, e silêncio só vale dentro de item aprovado. "não" sozinho, resposta
vazia, pergunta ("aprovado?") ou texto ambíguo sem item nomeado = NENHUM item aprovado: nada é
instalado nem escrito — nem musimax-dados-aprovados.md, nem tabela, nem backup — e o único retorno é
uma mensagem no chat declarando "nenhum item aprovado, nada instalado" com as formas aceitas acima;
responder de novo é comando extra da pessoa, fora da promessa de 2 comandos, nunca exigido de quem
responde numa forma aceita. A1 não aprovado, mapa corpo a corpo: nenhum mecanismo (a)–(i) entra em
arquivo nenhum — SOUL fica só com estrutura, autonomia/exceções/frase dos A aprovados e sem
princípios de mecanismo; IDENTITY derivado só de A4/B2/A3/B7/B8 aprovados; MEMORY só com dados B
aprovados, sem seção de automação/rotina de mecanismo (única exceção: a linha única do registro
reduzido quando A11+B17 aprovados, pela tabela fechada do destino da automação); AGENTS sem regras
de mecanismo (sem ficha/índice, portão, coleta, erro-vira-regra, registro, auditor, outbox, mensal e
princípios), só exceções/pastas/autonomia/estilo aprovados; nenhum destino de estado, metodo/,
outbox, roteiro, superficies.json, script, config, base, log ou agendamento de mecanismo é criado;
as tabelas registram "A1 não aprovado — nenhum mecanismo instalado" e o auditor confere ausência,
não cobra destino de mecanismo (automação A11+B17, se houver, confere só o registro do ramo da
tabela fechada (reduzido CONFIG+MEMORY sem A1/(a)/destino; (iii) completo menos superficies com
(a)+destino sem (c))). Fechos do mapa parcial: A3 não aprovado com A5 aprovado — a frase de parada
do A5 governa e NÃO fica pendente (pendente só sem A5); A7 não aprovado com B16 aprovado em branco —
branco NÃO remete ao padrão A7 não aprovado: cada destino fica pendente nomeado por fonte, sem criar
pasta padrão (o mesmo vale para B16 em branco sem A6: pastas protegidas pendentes, nunca "nenhuma
declarada"; e B18 em branco sem A2: adicionais pendentes, nunca "nenhuma adicional" — "nenhuma
adicional" só com A2 aprovado e B18 aprovado em branco e "nenhuma declarada" só com os dois
explícitos: A6 aprovado e B16 aprovado em branco (um só dos dois, ou qualquer um não aprovado: seção
pendente nomeada, nunca essa frase), hierarquia única em templates, guia e docs: o mapa deste bloco
vence qualquer instrução incondicional de template); A4 não aprovado, sem B2 aprovado e sem nome
existente — nome do agente fica seção pendente nomeada em IDENTITY/MEMORY/índice, título sem nome,
nenhum "Muse" presumido, e papel/traços/emoji também pendentes nomeados. (i) rejeitado com A9
aprovado: a base de estilo do A9/B15 mora na seção nomeada "Estilo de texto em nome da pessoa" do
AGENTS (fora das regras removidas com (i)) e numa linha da MEMORY — rejeitar (i) nunca apaga o A9
aprovado. Parte C inventaria só o conhecível antes da resposta (arquivos existentes lidos, conflitos
entre regra existente e padrões apresentados, destinos padrão candidatos); destino corrigido do B16
e conflito com adicional do B18 só são conhecíveis depois da resposta e têm ramo fechado sem
pergunta nova: conferidos contra pastas protegidas e contra todo outro destino, conflito segue a
precedência da parte C com regra suspensa citada, colisão destino×protegida ou destino×destino é
pendência nomeada sem escrever dentro, e o relatório declara o desfecho. Leitura prévia com a mesma
proteção da escrita (passo 1, governantes existentes, documento anexado, estado existente): nunca
abrir FIFO, dispositivo ou socket; diretório não é lido como arquivo; arquivo acima de 100.000.000
de bytes não é lido inteiro — inventário registra nome, tamanho e data e o plano declara "não lido
por tamanho"; symlink é resolvido e declarado antes de ler, alvo fora do aprovado ou em pasta
protegida não tem conteúdo lido nem citado, só o link entra no inventário; hardlink e grafia que só
difere na caixa são o mesmo arquivo por fail-closed em qualquer sistema ou pasta (macOS, Windows e
Linux, inclusive mount que não distingue caixa, pasta vazia, pasta só de dígitos/símbolos e raiz,
destino ainda inexistente incluído), salvo prova de que a pasta distingue caixa — entrada existente
com letras dentro da pasta cuja grafia de caixa trocada não é o mesmo arquivo, ou os dois arquivos
existindo como inodes distintos —, caso em que são arquivos distintos; falso positivo vira pendência
declarada, nunca escrita sobre protegido, declarado; credencial/token no conteúdo é redigido ANTES
de qualquer citação em plano, tabela, backup ou relatório — cita-se só "credencial presente em
`<arquivo>`, redigida", nunca o valor. Agendamento homônimo: só agendamento provadamente do
mecanismo (nome musimax-* E definição — comando/destino — conferindo com o mecanismo ou registro
anterior dele) entra no destino de desativar/remover quando o mecanismo é rejeitado/caído/não
aprovado; homônimo cuja definição não é a do mecanismo NUNCA é desativado, removido, rejeitado nem
aprovado — é colisão declarada e o aprovado nasce com sufixo -2 registrado, o homônimo intacto. Dado
da pessoa contendo chaves duplas não colide com placeholder: dado citado com ‹...› entre chaves
duplas é gravado escapado, cada par de chaves de abertura trocado por ‹‹ e cada par de fechamento
por ›› — menção explicativa a chaves duplas usa só a notação ‹...›, nunca o literal: zero literal de
chaves duplas fora de placeholder real nos templates e zero total nos docs copiáveis/instalados e
nos READMEs, com a nota "(dado citado, chaves escapadas)"; a varredura de zero placeholder e o
auditor procuram só nome em maiúsculas/underscore entre chaves duplas NÃO escapado, nunca cobram o
escapado como placeholder e nunca regravam o dado sem escape. Config de coleta declarada incompleta
é FALHA código 2 mesmo que parâmetros completassem os destinos — regra única no prompt (A7), no
script, no método seção 3 e no guia: parâmetro só vence o valor de chave presente em config
completa. Todo destino de escrita é conferido contra todo outro destino, inclusive o próprio script,
config, superficies, base, pendente, trava, dono, log e evidências, por caminho, symlink, hardlink e
caixa; e enumeração de protegidos que falhar é fail-closed: sem enumerar por completo o que não pode
ser sobrescrito (superficies ilegível/inválido/FIFO/enorme/"arquivos" não-lista), nenhuma escrita
protegida acontece nessa rodada — no log do script, nenhuma linha é escrita e a FALHA
reason=log_protected_unenumerable na saída é a evidência. Ordem do backup, inequívoca e sem exceção
de destino: inventário e backup datado conferido por leitura de volta contra o INVENTARIO.md vêm
ANTES de qualquer escrita da instalação — antes das tabelas aprovadas, do índice, da ficha de
instalação, da MEMORY, dos 4 governantes, de metodo/, do registro reduzido e de qualquer outro
destino, existente ou novo (destino existente só é tocado depois de copiado e conferido; a única
escrita anterior ao backup conferido é o próprio backup e o seu INVENTARIO.md); só depois do backup
conferido registram-se as tabelas aprovadas e escreve-se o resto, na ordem dos passos. Gramática
fechada de placeholder: nome é [A-Z][A-Z0-9_]* entre chaves duplas; placeholder descritivo é nome
seguido de QUALQUER separador que não seja letra maiúscula, dígito nem underscore — dois-pontos,
travessão, hífen, ponto e vírgula, vírgula, barra, parêntese, espaço ou quebra de linha — e
descrição até o fechamento, sem chaves duplas dentro da descrição; placeholder aninhado dentro de
outro é proibido (cada placeholder fecha antes do próximo abrir, substituição determinística bloco a
bloco); a lista fechada do guia e os templates têm exatamente os mesmos nomes, nos dois sentidos,
extraídos por todas as gramáticas (simples e descritiva com qualquer separador) — nome em template
fora da lista, ou na lista sem template e sem fonte/destino, é defeito. Destino corrigido no B16 com
caminho relativo, resolução fechada: relativo sem til resolve contra a pasta pessoal (home) da
pessoa, nunca contra a pasta de trabalho do executor nem contra o repositório; ~ sozinho e ~/
expandem para a home, ~outro-nome não expande e é pendência nomeada; normalização lexical primeiro
(segmentos . e .. resolvidos sem seguir symlink) e depois caminho real (realpath) para toda
comparação contra protegido e contra todo outro destino — symlink em qualquer trecho faz o destino
real ser o alvo, conferido antes de escrever, com o link preservado; o caminho final registrado em
tabelas, índice, ficha, comando e agendamento é sempre o absoluto resolvido, nunca o relativo como
escrito. Escape de Markdown fora de tabela e de comando, corpo e título de arquivo governante: dado
citado da pessoa nunca entra como HTML cru — <, > e & viram entidade (&lt;, &gt;, &amp;) em corpo,
título e célula, e HTML pretendido só existe onde o template aprovado o traz, nunca vindo do dado;
crase em dado citado no corpo vai em code span com cerca maior que a maior sequência de crases do
conteúdo ou escapada como \`, nunca solta abrindo code span; título governante é uma linha só:
quebra de linha vira espaço, # inicial ou em sequência vira \#, < > & viram entidade e crase fica
literal escapada, sem code span nem link dentro do título. No script de coleta, ambiguidade de
invocação é fail-closed do log: parâmetro repetido qualquer (única exceção --proprio, que acumula),
flag repetida, chave JSON duplicada qualquer na config, argumento desconhecido ou valor ausente
tornam a enumeração de protegidos impossível — nenhuma linha de log é escrita em destino nenhum
nessa rodada, nem na primeira ocorrência, e a saída traz FALHA reason=log_protected_unenumerable
junto da falha original; --log sem valor nunca cai para o log da config. Enumeração única e
completa: cinco casos sem linha de log, os mesmos em todo lugar que os cita: (1) nenhum destino de
log dado nem extraível (sem --log e config ausente/ilegível sem log); (2) --log sem valor (nunca cai
para o log da config); (3) log em destino sem permissão de escrita ou não regular
(log_write_failed); (4) log em destino protegido (log_self_referential); (5) lista de protegidos não
enumerável por completo — superficies ilegível, destino de base/superficies/raiz não extraível (sem
--superficies/--base/--raiz-estado, item relativo sem raiz, ou config incompleta sem
base/superficies/raiz) ou ambiguidade de invocação (parâmetro/flag repetido, chave duplicada na
config, argumento desconhecido, valor ausente) — (log_protected_unenumerable); nos casos (4) e (5) o
protegido fica intacto e nenhuma linha é escrita em lugar nenhum; em todos os cinco, a saída FALHA
código 2 é a evidência, e o destino do log é validado contra os protegidos antes de qualquer efeito
(trava, pendente ou base). Versão do repositório não é fixada no prompt (links e ZIP apontam a
branch principal): vale o conteúdo lido na instalação, registrado no índice/ficha com data e, se
legível, commit/hash lido; se o repositório mudar entre copiar e colar e o bloco lido divergir do
prompt colado (itens diferentes), o agente para antes de qualquer escrita, declara a divergência,
não instala pela metade nem mistura versões — nada é escrito nesse ramo (nem backup, nem tabela, nem
registro) e o único retorno é uma mensagem no chat; retomar exige colar o prompt novo da versão lida
e responder de novo ao bloco, comando extra da pessoa fora da promessa de 2 comandos, nunca exigido
de quem colou e respondeu numa forma aceita da mesma versão. TABELA FECHADA DO DESTINO DA AUTOMAÇÃO
(a mesma no passo 4, no passo 6, nas bordas e no FAQ; ramo a ramo, nesta ordem de precedência): (i)
sem nenhum A aprovado, ou A11 não aprovado, ou B17 sem objetivo e sem prompt colado: nenhuma
automação construída e nenhum CONFIG criado — B17/prompt fica só registrado como pendente no destino
existente do ramo (registro único só-B, ou índice/ficha de instalação/MEMORY conforme os A
aprovados) e as rotinas A8 não mudam; (ii) A11 aprovado com objetivo no B17 ou prompt colado, mas A1
não aprovado, ou (a) rejeitado/caído, ou (a) aprovado sem destino fixado (A7 não aprovado e B16 não
aprovado ou em branco): registro reduzido único — `CONFIG.md` em `~/workspace/automacoes/<slug>/`
com a lista fechada de campos e uma linha na MEMORY (nome, cadência, canal, onde mora a CONFIG,
evidência ou bloqueio), sem ficha, índice, superficies.json, roteiro nem Detail File, sem criar a
pasta padrão de estado e sem seção de automação além dessa linha; (iii) A11+B17 com (a) aprovado e
destino fixado (A7 aprovado ou B16 respondido), sem (c): registro completo menos superficies — ficha
`frentes/<slug>/ESTADO.md` e `automacoes/<slug>/CONFIG.md` no local aprovado com a mesma lista
fechada de campos, roteiro só com (h), índice e MEMORY, sem superficies.json nem script; (iv) idem
com (c): registro completo com superficies.json na cobertura exata do passo 4.6. Em (ii)–(iv),
agendamento próprio `musimax-automacao-<slug>` só com cadência agendada, fuso governante quando a
cadência depende de fuso e plataforma com agendamento (cadência manual ou em branco, sem fuso ou sem
plataforma: nenhum agendamento fingido, instrução e pendência na CONFIG); outbox só com (g) aprovado
e destino de estado fixado — sem (g) ou no ramo reduzido nenhum outbox é prometido; bloqueio de
acesso ou dado registra-se no destino do próprio ramo (ficha no completo, CONFIG+MEMORY no
reduzido), sem agendamento nem superficies de URL. Slug alocado depois do reservado
`instalacao-musimax` e das frentes B8 aprovadas, colisão com sufixo -2, -3, ficha/CONFIG separados
por automação; pasta `automacoes/<slug>` ou `frentes/<slug>` pré-existente com conteúdo que não é
desta automação registrada é colisão explícita: ganha sufixo -2, -3 e nunca é mesclada, sobrescrita
nem reaproveitada (mescla só ficha/CONFIG existente da mesma automação já registrada). Credencial
por composição invertida em todo lugar que a cita: prefixo sensível seguido de qualquer separador
não-alfanumérico mascara tudo depois do primeiro separador, preservando só a extensão final
conhecida da lista sem valor (`password.txt` fica; extensão antes do segredo, segredo curto como
extensão final e extensão desconhecida mascaram), espaço em texto solto vale igual a chave
(`password <frase>`, `secret.txt <frase>`), nome sensível com mais de 80 caracteres mascara igual,
XML com dois-pontos em qualquer posição da tag/atributo mascara, tabela de homóglifos completa para
a família (Σ e demais gregos/cirílicos que imitam letra latina), sobremáscara de caminho/prosa
declarada (`password-policy.txt` vira `password-***.txt`, identidade pelo hash); `--proprio`
restabelece item de arquivo e de URL exatamente como está em `arquivos`/`urls`; limite
`dir_fd`/Windows declarado: `dir_fd` fixado é mecanismo POSIX (Linux/macOS), o Python no Windows não
suporta `dir_fd` e lá o script sai FALHA declarada sem prometer trava nem escrita atômica, promessa
igual ao mecanismo.


## 3. Copiar cada template para onde (depois do bloco aprovado)

Cada template tem uma casa. Copiar para o lugar errado é o erro nº 1 de
instalação (seção 6), porque o agente lê cada arquivo com uma expectativa
diferente:

| Template | Vai para | O que o agente espera encontrar lá |
|---|---|---|
| `templates/SOUL.md` | `~/SOUL.md` | Princípios de como pensar e agir. |
| `templates/IDENTITY.md` | `~/IDENTITY.md` | Quem o agente é: nome, tom, papel. |
| `templates/MEMORY.md` | `~/MEMORY.md` | Fatos sobre você, decisões e estado dos projetos. |
| `templates/AGENTS.md` | `~/AGENTS.md` | Convenções de trabalho e lições registradas. |

Passo a passo:

1. **Faça backup do que já existe, antes de baixar ou substituir qualquer arquivo** (a mesma ordem
   da seção manual dos READMEs PT/EN: backup datado conferido é o passo 1). Copie os arquivos atuais
   que existirem
   para `~/workspace/backup-antes-do-musimax-AAAA-MM-DD/` (data do dia da
   instalação) e grave um `INVENTARIO.md` na pasta listando os 4
   (SOUL/IDENTITY/MEMORY/AGENTS) como existente (com tamanho) ou
   "inexistente na instalação" — arquivo que não existe não é copiado nem
   inventado, e a ausência fica registrada. Instalação boa é reversível: se
   não gostar, você volta atrás em um minuto.
2. **Copie um template de cada vez** para o destino da tabela. Se já houver
   conteúdo seu no destino, preserve e mescle em vez de substituir
   apagando (backup do passo 1 antes; nada seu sai sem a sua aprovação). Não misture: não cole o
   SOUL dentro da MEMORY "para ficar tudo
   junto" — a separação é o mecanismo (veja
   [como-funciona-junto.md](como-funciona-junto.md), seção 1).
3. **Confira lendo de volta.** Abra cada arquivo no destino e confirme que o
   título e as seções são os do template certo. Trinta segundos aqui evitam a
   semana inteira de "o agente está estranho" por arquivo trocado.
4. **Crie os destinos dos mecanismos** (sem eles, você instalou só os
   princípios): ORDEM CANÔNICA DE CONSTRUÇÃO (a mesma no prompt, no guia, no método e no manual
   PT/EN; os rótulos 4.1–4.9 nomeiam subpassos de construção, distintos dos mecanismos (a)–(i) do
   A1, e a execução segue esta ordem literal, nunca a ordem numérica dos rótulos): backup datado
   conferido (parte C) → índice já com as três tabelas do passo 3 (4.1) → governantes
   SOUL/IDENTITY/MEMORY/AGENTS (passo 3) → metodo/ (4.2) → fichas, com a ficha de instalação
   recebendo a cópia das três tabelas (4.3) → Detail Files (4.4) → outbox (4.5) → pasta de
   evidências (4.8) → roteiro (4.9, só com (h)) → script+config criados (preparação do 4.7) →
   superficies.json (4.6) → teste/base provisória (4.7: NOVIDADE código 2 → `--confirmar-base`
   BASE_CONFIRMADA código 0 → coleta SEM_NOVIDADE código 0) → rotinas (passo 5) → automação (passo
   6) → base final (6.5). É a mesma ordem literal na instalação nova (cada destino nasce no seu
   subpasso, índice e ficha já com as tabelas) e na existente (cada destino é mesclado no lugar, no
   mesmo subpasso, tabelas atualizadas no índice em 4.1 e na ficha em 4.3, nunca antes do backup);
   sem o mecanismo (a) não há índice nem ficha e as três tabelas vão para a MEMORY no subpasso dos
   governantes. Tudo que o superficies.json lista já existe quando ele é criado, exceto ficha/CONFIG
   da automação ainda a construir no passo 6: nesse ramo o superficies do 4.6 é cobertura provisória
   declarada não-exata, faltando só ficha/CONFIG/Detail File da automação, e o passo 6 completa a
   cobertura exata do 4.6 antes da base final; sem automação a construir, a cobertura do 4.6 já
   nasce exata. Monitorado ausente na coleta é FALHA e bloqueia a confirmação — por isso nenhum item
   entra no superficies antes de existir. Sem (c): sem superficies/script/teste/base; a automação só
   cria ficha/CONFIG/roteiro no ramo (iii), que exige (a) aprovado e destino fixado, sem sequência
   de base prometida — sem (a) aprovado ou sem destino fixado vale o ramo (ii), registro reduzido
   CONFIG+MEMORY, sem ficha nem roteiro, e sem A11 vale o ramo (i), nada construído; sem (h): sem
   roteiro, e o superficies não lista roteiro. Na base final: havendo escrita monitorada depois da
   provisória (rotinas, automação, registros), coleta NOVIDADE → confirmar → SEM_NOVIDADE; sem
   nenhuma escrita monitorada depois da provisória, a coleta final SEM_NOVIDADE/código 0 declara a
   provisória como final, sem confirmação fingida. A sequência NOVIDADE→BASE_CONFIRMADA→SEM_NOVIDADE
   é alcançável literalmente em todo ramo com (c), com ou sem automação. Na prática:
   `~/workspace/musimax-estado/INDICE.md` a partir de
   `templates/INDICE-ESTADO.md`; método completo, Agente de Especificação, como-funciona-junto e
   este
   guia copiados para `~/workspace/musimax-estado/metodo/` (ou local
   aprovado), placeholders preenchidos e links ajustados
   (e a regra resumida completa do portão escrita no seu `AGENTS.md`, regra
   16, com o `SOUL.md` mandando consultá-la); uma ficha por frente em
   `~/workspace/musimax-estado/frentes/<slug>/ESTADO.md` a partir de
   `templates/ESTADO-FRENTE.md` (mais `frentes/instalacao-musimax/`);
   Detail Files pela tabela fechada de Detail Files de slug fixo (trabalho B5, formacao B6,
   objetivos B7 objetivo ou prazo, projetos B8, como-aprende B10 respondido, estudos B11, financas
   B12, familia-saude-valores B13, equipamentos B14, conteudo-publico B15 qualquer subcampo mesmo
   sem conta, automacoes B17; ponteiro na seção da MEMORY e linha na lista final só onde o arquivo
   nasce; B1/B2/B3/B4/B9/B16/B18 não criam arquivo, por regra fechada); slug instalacao-musimax
   reservado antes das frentes; ordem fechada reservado → frentes B8 → automação B17 no mesmo espaço
   `frentes/<slug>`, colisão automação×frente ou com o reservado ganha sufixo -2, -3 com ficha
   separada; outbox em `~/workspace/musimax-estado/outbox.md` com trava órfã reivindicada com
   reserva atômica do nome de recuperação (criação exclusiva do diretório
   `outbox.lock.recuperacao-<AAAAMMDDTHHMMSS>-<executor-sanitizado>-<sufixo>/`, nome ocupado ganha
   `-2`, `-3` com criação exclusiva nova, nunca conferir livre e depois renomear) e renomeação de
   `outbox.lock/` para dentro da reserva como `trava/`, dono lido em `trava/dono.txt`, superfície
   real conferida, transição gravada (INCERTO se não der para saber, CONFIRMADO/PENDENTE pela
   evidência) com executor de recuperação e versão anterior +1, leitura de volta e só então remoção
   da reserva de recuperação inteira; Exclusão durante toda a recuperação (a mesma em OUTBOX, AGENTS
   regra 15, método, guia, README e INDICE): executor normal, antes de criar `outbox.lock/` e de
   novo logo depois de criar, confere se existe qualquer `outbox.lock.recuperacao-*/`; havendo
   reserva viva, espera e relê, nunca transiciona — se criou a trava na janela, remove a própria
   trava (só com token de posse conferido) sem transicionar e espera. Imediatamente antes do
   rename/escrita de qualquer transição, o executor normal reconfere reserva de recuperação, token
   da própria trava e versão esperada da linha — retomado depois de pausa maior que 15 minutos, essa
   reconferência é obrigatória antes de transicionar, sem exceção: divergiu qualquer um, não
   transiciona, solta só a própria trava com token conferido, relê e espera. A reserva tem dono
   próprio: quem a cria grava nela `dono.txt` no formato fechado exato do dono, sete linhas nesta
   ordem: `executor=`, `chave=`, `versao_esperada=`, `criado_em=`, `heartbeat=`, `prazo=`, `token=`
   (o mesmo formato da trava, sem linha extra, faltante ou duplicada), renova o heartbeat a cada no
   máximo 2 minutos e declara `prazo=` (padrão: `criado_em=` + 30 minutos; maior só o registrado na
   ficha/CONFIG, e `prazo=` nunca muda na renovação); reserva sem dono legível segue idade por mtime
   nas mesmas janelas de 5/15 minutos da trava. Só o recuperador que criou a reserva renomeia a
   trava órfã, reconferindo dono/heartbeat/mtime imediatamente antes da renomeação; segundo
   recuperador nunca renomeia trava viva nem reserva viva alheia, espera. Se a renomeação falhar
   (trava sumiu, mudou ou voltou a viva), o recuperador remove a própria reserva vazia — só ela, com
   token conferido e sem `trava/` dentro — antes de esperar, para reserva vazia nunca virar
   deadlock; reserva com `trava/` dentro nunca é removida nessa limpeza. Fonte da reserva, sem
   inventar chave/versão/sufixo: a reserva nasce sempre no formato fechado de sete linhas, mas com
   fonte nomeada quando a linha ainda não é identificável — dono da trava ilegível/ausente, nenhuma
   linha em EXECUTANDO ou mais de uma linha em EXECUTANDO. Nesses casos o recuperador gera o token,
   deriva a chave provisória como o sha256 hex de `musimax-reserva-provisoria` + token (64 hex,
   formato fechado válido, nunca chave de linha inventada), grava `versao_esperada=0` — o zero
   nomeado de antes da v1, nenhuma linha identificada ainda, nunca versão de linha presumida — e o
   sufixo do nome sai dessa chave provisória + executor + data/hora, pela mesma fórmula.
   Identificada a linha dentro da trava renomeada, o recuperador atualiza, com token conferido, só
   as linhas `chave=` e `versao_esperada=` do dono da reserva para a chave e a versão reais da
   linha, antes de transicionar — as duas linhas juntas, atomicamente (arquivo temporário na mesma
   pasta da reserva + rename, nunca estado intermediário com chave real e versao_esperada=0 nem o
   inverso); com mais de uma linha em EXECUTANDO, a reserva fica provisória (versao_esperada=0) até
   cada linha ser identificada, e a cada linha identificada o par chave=/versao_esperada= é
   atualizado atomicamente para ela antes da transição dela, uma por vez, sem chave única inventada
   para o conjunto e sem reusar a versão da linha anterior; sem linha identificável, a provisória
   permanece até o registro na ficha e no índice e a limpeza. Linha já identificável antes da
   reserva usa a chave/versão reais desde o nascimento. Múltiplas reservas abandonadas coexistindo:
   ordem escrita uma por vez, da mais antiga para a mais nova por `criado_em=` do dono ou, sem dono
   legível, por mtime (empate: nome em ordem lexicográfica); cada uma segue a ordem composta inteira
   na própria reserva do recuperador, nunca duas reservas abandonadas renomeadas para dentro da
   mesma reserva, e a seguinte só começa depois de a anterior transicionar/registrar e limpar.
   Corrida renomear trava/reserva que voltou viva, em todo ramo (trava simples, reserva abandonada,
   aninhada): depois de cada renomeação, reconferir dono/heartbeat/mtime dentro do destino renomeado
   (`trava/`, `reserva-anterior/`, `reserva-anterior/reserva-anterior/trava/`); aparecendo
   dono/heartbeat fresco (menos de 5 minutos) ou mtime mudado desde a observação, era viva — não
   transicionar nem executar, restaurar renomeando de volta ao nome original se ele estiver ausente
   (`trava/` para `outbox.lock/`, `reserva-anterior/` para o nome original da reserva) e remover só
   a própria reserva vazia; nome original ocupado por outra trava/reserva viva: manter o renomeado
   como evidência dentro da própria reserva, registrar na ficha e no índice e esperar — nunca duas
   reivindicações ao mesmo tempo nem remoção de dono fresco. Reserva abandonada (heartbeat vencido
   há mais de 15 minutos e prazo vencido, sem renovação na janela, ou mtime equivalente sem dono
   legível) é recuperável pelo segundo recuperador sob a mesma exclusão: ele cria a própria reserva
   por criação exclusiva e segue a ordem composta escrita do crash duplo (reserva abandonada e trava
   nova órfã do primeiro recuperador coexistindo): primeiro renomeia a `outbox.lock/` órfã vigente
   para dentro da própria reserva como `trava/`, depois renomeia a reserva abandonada para dentro da
   própria como `reserva-anterior/`, e só então adquire a trava nova própria e transiciona sob ela;
   sem trava vigente, renomeia só a reserva abandonada como `reserva-anterior/` e trata
   `reserva-anterior/trava/` (se houver) como a trava órfã antes de adquirir a trava nova; sem
   reserva abandonada, vale a ordem simples da trava órfã para `trava/`. Reserva aninhada: se a
   reserva abandonada já contém `reserva-anterior/` (crash do segundo recuperador), o terceiro
   recuperador repete a mesma ordem composta — trava vigente órfã para `trava/` da própria reserva,
   reserva abandonada do segundo para `reserva-anterior/` da própria — e o caminho nomeado da trava
   mais antiga é `reserva-anterior/reserva-anterior/trava/`; nenhum nível intermediário é achatado
   nem apagado antes de conferir, e a limpeza remove a reserva própria inteira, com as aninhadas, só
   depois da transição gravada e relida ou do registro na ficha e no índice; quem limpa a evidência
   é esse recuperador (segundo ou terceiro), depois da transição gravada e relida ou, sem linha
   identificável, depois de registrar o achado na ficha e no índice — sem conseguir conferir, mantém
   a reserva como evidência com pendência nomeada, nunca apaga no escuro. Logo após renomear a trava
   órfã, o recuperador adquire uma trava nova `outbox.lock/` com dono=recuperador, token único e
   heartbeat fresco — se a criação falhar porque outro executor ocupou a janela, espera essa trava
   sair e tenta de novo, nunca transiciona sem a trava nova. Dono inicial da trava e da reserva
   nasce por criação exclusiva (O_EXCL|O_NOFOLLOW) dentro do diretório recém-criado: `dono.txt` já
   presente ali é plantado/corrida (hardlink para protegido incluído), nunca truncado nem escrito
   através — a aquisição aborta declarada, mantém a evidência como pendência nomeada e o token só
   existe depois de o `dono.txt` existir e ser relido; dono ilegível nunca vira dono por
   truncamento. Posse da trava é por token único no `dono.txt`: renovar heartbeat e soltar a trava
   só com token e identidade do diretório conferidos contra os da aquisição, soltando na ordem
   escrita (reconferir token e identidade do diretório, remover `dono.txt` só com a identidade da
   aquisição, reconferir o diretório e só então removê-lo); nunca escrever `dono.txt` alheio nem
   remover trava alheia — token divergente é parar e declarar, sem tocar. Isenção escrita do dono da
   reserva: `dono.txt` da reserva e da trava recuperada não é superfície monitorada nem protegida
   contra a própria recuperação — renomear trava/reserva e remover a reserva inteira depois da
   transição conferida não viola pasta protegida nem autorreferência; a isenção não cobre `dono.txt`
   de reserva ou trava viva alheia, que nunca é escrito, renomeado nem removido. Reserva e trava
   nova ficam de pé durante conferir a superfície real, reler a versão da linha imediatamente antes
   da escrita, gravar a transição e reler de volta; só então remove a reserva inteira e por último
   solta a trava nova. Transição de recuperação sem trava nova adquirida é proibida, e nenhum
   recuperador sobrescreve transição feita sob a trava nova de outro. `superficies.json` no formato
   `{"arquivos": ["frentes/<slug>/ESTADO.md", ...], "urls": ["https://...",
   ...]}` — cobertura exata do passo 4.6 em `arquivos` (governantes, índice, fichas, outbox,
   roteiro, metodo/, Detail Files, CONFIGs, script, config, superficies.json, arquivo local de
   superfície registrada) (auditorias/, evidencias/, base, pendente, trava e log nunca entram,
   exceto o arquivo de teste do executor durante o teste) e só URL pública sem credencial e
   com host público em `urls`, que o script baixa sem credencial (URL com
   credencial embutida ou host privado/local ele rejeita como FALHA);
   superfície só com login fica só no roteiro; roteiro de coerência em
   `~/workspace/musimax-estado/coerencia/ROTEIRO.md`, derivado das
   superfícies registradas; script em
   `~/workspace/musimax-estado/scripts/coleta_estado.py` (primeira execução fecha o procedimento:
   coleta sai "NOVIDADE reason=new_item"/código 2 e grava só o pendente — esperado, não falha, ainda
   não
   é base; depois `--confirmar-base` grava a base provisória
   (BASE_CONFIRMADA/código 0) e nova coleta chega literalmente a
   SEM_NOVIDADE/código 0; a base final vem depois, no passo 7); pasta
   de evidências (`auditorias/` com (f); sem (f), `evidencias/`). Exemplo fictício nos docs copiados
   para `metodo/` fica
   rotulado como fictício; em arquivo governante (SOUL/IDENTITY/MEMORY/
   AGENTS/índice/ficha/outbox) apaga-se sempre. Mecanismo rejeitado no
   bloco não ganha destino; exceção rejeitada sai da lista em todos os
   arquivos governantes, com a contagem da lista final.
5. **Agende as duas rotinas e confira na lista:** (só as dos mecanismos aprovados: diária só com
   (c), mensal só com (h); sem (c), nenhum script/superficies/monitoramento; sem (h), nenhum
   roteiro/mensal) monitoramento diário no
   horário aprovado (padrão 21h) no seu fuso, nome
   `musimax-monitoramento-diario`, rodando o script primeiro (arquivo local
   + URL pública, sem credencial; decisão pelo código de saída: 0 =
   silêncio para você, 2 = uma mensagem curta com o fato e o resumo do dia
   junto; com o executor agendado `musimax-coleta-diaria` cumprindo os 4 critérios (dispara no
   horário sem acordar o agente, comando exato aprovado com destinos por parâmetro/config
   (--superficies, --base, --raiz-estado, --log, --fuso ou --config com as cinco chaves
   superficies/base/raiz_estado/log/fuso — config declarada incompleta é FALHA código 2 mesmo que
   parâmetros completassem (regra única: prompt A7, script, método seção 3 e este guia); corrigir só
   o superficies.json ou só o local de estado no B16 muda o parâmetro correspondente em
   comando/agendamento/regras/docs e a propagação é testada executando o script no destino
   corrigido), com log silencioso coleta-disparos.log na pasta de evidências aprovada (todo disparo
   grava data/hora, código e saída, inclusive código 0); em conferência pendente, a rotina de
   despertar musimax-monitoramento-diario roda 10 minutos depois só para ler o log e, achando a
   linha do disparo agendado, registra a evidência de promoção, remove o agendamento de despertar e
   deixa musimax-coleta-diaria como agendamento vigente único do diário (sem linha: continua
   pendente, roda o script, reporta a falha do executor e mantém os dois nomeados com papéis
   distintos), código 0 não acorda ninguém, código 2 entrega a saída integral ao agente) e conferido
   por teste de disparo manual registrado na pasta de evidências (arquivo de teste temporário no
   superficies.json só durante o teste, removido ao fim; sem disparo manual na plataforma, fica
   "executor instalado, conferência pendente até o primeiro horário" e a rotina de despertar
   continua), sem novidade o agente nem acorda; sem isso, a rotina acorda o agente no horário
   aprovado, ele roda o script primeiro e encerra sem mensagem — custo mínimo de um despertar curto,
   nunca "zero tokens" absoluto; canal padrão das duas rotinas: o chat da instalação, salvo correção
   no bloco; depois de reportar e registrar o delta próprio, cada rotina restabelece a linha de base
   antes de encerrar, para mudança do próprio agente não virar novidade); e auditoria mensal de
   coerência no dia/horário
   aprovados (padrão dia 1º às 13h) no mesmo fuso, nome `musimax-auditoria-coerencia-mensal`,
   seguindo
   `coerencia/ROTEIRO.md` (leitura letra por letra das superfícies
   registradas, revisão dos scripts, registro na pasta de evidências). Liste os
   agendamentos e confira nome/horário/fuso dos dois. Com fuso governante e sem suporte a
   agendamento, grave as instruções em `rotina-monitoramento.md` e
   `coerencia/rotina-auditoria-mensal.md` e declare a pendência. Sem fuso
   governante, não agende nenhuma das duas (nem executor/despertar) e não
   crie instrução rotina-*.md nessa instalação — nem se também faltar
   suporte a agendamento; a instrução rotina-*.md só nasce com fuso
   governante e sem suporte a agendamento, a mesma verdade do passo 5 do
   prompt —, grave config
   fuso="não informado", rode base provisória/final e teste de silêncio e
   declare "script executável, rotina pendente de fuso" / "roteiro
   criado, agendamento pendente de fuso" — nunca afirme que as rotinas
   estão de pé sem essa evidência, nunca invente UTC nem fuso.
6. **Automação só depois do ambiente** (passos 1–5), com registro
   completo no mesmo ciclo: ficha `frentes/<slug>/ESTADO.md`,
   configuração nomeada `automacoes/<slug>/CONFIG.md` e ficha com a mesma lista fechada de campos,
   campo a campo, sem campo a mais nem a menos: objetivo, fonte de dados, cadência, canal + destino
   + acesso, limites, o que nunca fazer, comando/ferramenta, agendamento (nome, modo ou pendência
   declarada), superficies, roteiro, evidência e bloqueio (acesso sem credencial escrita),
   teste em leitura/simulação, agendamento `musimax-automacao-<slug>`
   conferido na lista (cadência manual ou sem suporte = instrução na
   CONFIG.md e pendência declarada), ficha, CONFIG.md e Detail File de automações (se criado) em
    "arquivos" do `superficies.json` e URL pública dela em "urls"
    (cobertura exata do passo 4.6), entrada no roteiro de coerência, linha
    no índice,
   atualização da memória, outbox antes de efeito externo e evidência
   da primeira execução — ou bloqueio exato registrado na ficha, no
   índice e na memória.
7. **Linha de base final e teste de silêncio — ordem canônica, a mesma
   no prompt, neste guia e no método: depois da última escrita nos
   arquivos monitorados**, incluída a automação do passo 6 e o registro
   completo dela — procedimento fechado, o mesmo do passo 6.5 do prompt:
    havendo escrita monitorada depois da provisória, coleta
   (novidade esperada, código 2, grava só o pendente; coleta nunca
    absorve novidade antes do relatório), reporte/registro,
    `--confirmar-base` (BASE_CONFIRMADA/código 0) e coleta outra vez
    chegando literalmente a SEM_NOVIDADE/código 0; sem nenhuma
    escrita monitorada depois da provisória, a coleta final
    SEM_NOVIDADE/código 0 declara a provisória como final, sem
    confirmação fingida (não rodar `--confirmar-base`), igual ao
    prompt e ao método em todo lugar; quem escreve em
    monitorado depois restabelece só o próprio item
    (`--restabelecer --proprio`) e confere com coleta SEM_NOVIDADE/código
    0, mudança externa simultânea continua novidade. Evidência na pasta de
    evidências (`auditorias/` com o mecanismo (f) aprovado; sem (f), `evidencias/`).
   Depois deste passo, qualquer escrita em arquivo monitorado — correção
   do auditor, registro final na ficha — repete este passo antes do
   relatório; o veredito final do auditor mora na pasta de evidências.

## 4. Preencher os placeholders: cada um tem fonte ou padrão

Notação, sem ambiguidade: neste manual e nos READMEs, `‹ASSIM›` é só notação de exemplo e nunca é
instalado nem copiado; nos templates instaláveis, placeholder é o nome entre chaves duplas escrito
por extenso nesta seção, substituído pelo valor aprovado na instalação — arquivo instalado com
placeholder restante, ou com a notação de exemplo copiada, reprova no auditor.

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
na trava vítima), remoção do pendente em todo modo (coleta, confirmação e restabelecimento)
reconfere a posse antes de remover, URL tem prazo de 60 segundos e o total restante em cada abertura
e em cada salto de redirecionamento (timeout da operação é o menor dos dois, recalculado por salto;
servidor lento no redirecionamento é FALHA de prazo, nunca espera nova por salto) e a janela de
queda do processo no exchange é nomeada: morto depois do exchange e antes de apagar o temporário,
sobra `.coleta-*.tmp` com o conteúdo antigo ao lado do alvo novo, sem limpeza automática prometida.

Horário de verão (regra instalada, a mesma nos governantes, no método e nos templates): horário
local inexistente no dia da virada roda uma vez só, no primeiro instante válido depois dele,
declarado no relatório/log; horário ambíguo repetido roda uma vez só, na primeira ocorrência, nunca
duas — disparo único por rotina e dia aprovado.

Slug de frente/automação: no máximo 48 caracteres cortando no último hífen dentro do limite; slug
longo sem hífen nos primeiros 48 caracteres tem corte duro em 48, e sufixo de colisão/reserva entra
dentro do limite (base encurtada para caber o sufixo em 48).

Os templates usam espaços marcados no formato `‹ASSIM›` (notação de exemplo sem chaves duplas; o
placeholder real do template é o nome em maiúsculas entre chaves duplas, e nenhum documento
instalado escreve esse formato como exemplo). **Nenhum placeholder é órfão** e o zero de placeholder
instalado é literal, sem exceção de notação: nenhum placeholder entre chaves duplas não escapado
(dado citado escapado ‹‹...›› não é placeholder) resta em arquivo instalado. **Substituição
determinística, zero literal conferido por contagem:** antes de declarar a instalação pronta, varra
todos os arquivos instalados (governantes, os 4 docs de `metodo/`, índice, fichas, Detail Files,
outbox, roteiro e CONFIGs) procurando nome em maiúsculas/underscore entre chaves duplas; cada
ocorrência encontrada é resolvida de um único jeito fechado — substituída pelo valor governante da
tabela de valores aprovados, segundo a fonte do item A/B correspondente; ou substituída pela seção
pendente nomeada, quando o item não foi aprovado (nunca pelo destino de branco dele); ou a
linha/seção é apagada, quando o destino fechado manda apagar. Menção explicativa ao formato nunca
usa chaves duplas: escreve-se só `‹ASSIM›`, e texto copiado que trouxer o formato com chaves duplas
como exemplo é reescrito para `‹ASSIM›` antes de gravar — este guia, copiado para `metodo/`,
inclusive. Dado citado da pessoa com chaves duplas é gravado escapado (‹‹...›› com a nota "dado
citado, chaves escapadas") e a varredura procura só placeholder não escapado, nunca cobra o dado
escapado. A contagem final da varredura é 0, registrada na evidência; ocorrência sem fonte na tabela
é defeito que para a instalação, não placeholder órfão tolerado. **Fonte de cada placeholder:** no
caminho principal, cada um é preenchido por uma
destas fontes, nesta ordem — sua resposta no bloco único (partes A/B do
prompt do README), o que já existia nos seus arquivos (lidos antes de
qualquer proposta), o documento anexado, ou o padrão escrito no bloco.
Campo essencial sem nenhuma fonte usa o **destino escrito no item do
bloco, subcampo a subcampo**; seção opcional sem dado é **apagada**.
Nunca se completa com o plausível e nunca se copia o exemplo fictício
como fato seu: exemplo rotulado fica só nos docs de `metodo/`, em
arquivo governante é apagado na instalação.

| Placeholder / campo | Fonte no bloco único | Se ficar em branco |
|---|---|---|
| Nome, como ser chamado, pronomes, idade | B1 (ou arquivo atual/documento) | Subcampo a subcampo: nome em branco = título da MEMORY só "# MEMORY.md"; chamado em branco = nome respondido ou "você"; pronomes em branco = neutro "você", sem gênero atribuído; idade em branco = segmento omitido, sem resíduo. Com pronomes respondidos, o corpo dos templates é ajustado a eles; IDENTITY derivado só de A4/B2/A3/B7/B8, frase de traço não aprovado sai |
| Nome/tom/emoji do agente, papel, traços | B2; padrões A3/A4 | Nome existente ou "Muse", direto/analítico/pragmático, sem emoji, assistente intelectual e operacional |
| Cidade/UF e fuso horário | B3 (fuso da conta/sistema mostrado no bloco para corrigir) | Silêncio aceita o fuso mostrado; sem fuso legível nem resposta, "não informado" e as rotinas (21h diária e mensal dia 1º 13h) **não** são agendadas. Script/base/teste de silêncio executáveis com config fuso="não informado" e log sem deslocamento; pendência de fuso declarada. |
| Idiomas e nível real | B4; padrão A3 | Português brasileiro, nenhum outro registrado |
| Situação atual e o que o agente pode/não pode fazer no tema | B5, subcampo a subcampo | Situação em branco = "não informado — perguntar antes de presumir" (sem data presumida); o que pode fazer em branco = só leitura e preparar rascunho; o que não pode em branco = nenhuma ação externa em seu nome sem aprovação do texto exato; um subcampo respondido não preenche o outro |
| Formação com diploma e sem diploma/vivência | B6, pedaço a pedaço | Respondida em parte fica só com o pedaço respondido: curso, instituição ou anos em branco = "não informado" naquela posição; registro em branco = "sem registro informado" (nunca "sem registro" como fato); formação sem diploma em branco com a outra respondida = "não informado" na linha dela, e vice-versa; diploma/registro/experiência nunca atribuídos sem declaração |
| Objetivo principal e prazo | B7 | Objetivo em branco = "não informado"; prazo em branco com objetivo respondido = objetivo sem prazo, "prazo não informado"; prazo respondido sem objetivo = objetivo "não informado" e prazo registrado como "prazo informado sem objetivo" (não vira objetivo nem meta); no IDENTITY, objetivo em branco mesmo com prazo = "objetivo ainda não informado" |
| **Frentes/projetos, objetivo, estado, pendências, onde mora, superfícies e regras próprias** | **B8**, frente a frente e subcampo a subcampo | Nome em branco com dados = "frente sem nome informado" (slug frente-1...); objetivo/estado em branco = "não informado" sem data presumida; pendências/superfícies/regras em branco = "nenhuma registrada"; onde mora em branco = padrão A7 `~/workspace/<slug>/` escrito como padrão. B8 em branco por inteiro: nenhuma frente inventada; só a ficha `instalacao-musimax`; "Projetos" = "não informado". Situação/pendências/áreas **nunca** são derivadas de frente não respondida |
| Pendências gerais | B9 | Nenhuma registrada |
| Como aprende/decide, o que não quer | B10; padrão A10 | Fundamentos antes de decorar, exemplo concreto, decisão por prazo/custo/risco/reversibilidade/evidência, sem motivação genérica |
| Estudo em curso: o quê, material, ritmo real, gargalo, como ajuda | B11, subcampo a subcampo | Em branco por inteiro: só a seção Estudos **apagada** da MEMORY, preservando Objetivos (B7) e o ponteiro dele. Respondido em parte: a seção fica e cada branco tem destino — o quê = "não informado"; material = "material não informado"; ritmo = "ritmo real não informado" (sem ritmo desejado disfarçado de real); gargalo = "gargalo não informado"; como ajuda = "formato de ajuda não informado — perguntar antes de montar material" |
| Finanças: filosofia, plano/reserva/meta, bancos/corretoras sem número de conta | B12, subcampo a subcampo | Em branco por inteiro: seção apagada. Respondido em parte: fica só o subcampo respondido e o branco vira "não informado"; valor só entra se você escrever o valor |
| Família, saúde e valores: moradia, saúde/rotina, valores | B13, subcampo a subcampo | Em branco por inteiro: seção apagada. Respondido em parte: moradia em branco = "moradia não informada"; saúde/rotina em branco = "nenhuma limitação de saúde/rotina registrada"; valores em branco = "valores não informados" e nenhum valor enumerado no IDENTITY nem na MEMORY; um subcampo respondido não completa os outros |
| Equipamentos e limitações | B14 | Equipamento em branco: "não informado"; limitação em branco: "nenhuma limitação registrada" — um não preenche o outro |
| Conteúdo público: contas, cadência, aprovação, proibições, estilo | B15 (URL pública entra na coleta diária; conta só com login ou sem URL, só no roteiro de coerência); padrão A9 | Em branco por inteiro: nenhum registrado, seção apagada preservando Projetos B8. Conta em branco com outro subcampo respondido: a seção fica só com o respondido e a linha de contas vira "contas: nenhuma conta registrada" — nada entra em `superficies.json` nem no roteiro por este item, cadência/aprovação/proibição/estilo respondidos valem como regra registrada mesmo sem conta e estilo respondido continua base do A9. Com conta respondida: cadência em branco = "sem cadência registrada — publicar só sob pedido"; aprovação em branco = aprovação do texto exato sempre; proibições em branco = nenhuma além das exceções aprovadas e pastas protegidas; estilo em branco = A9 |
| Pastas protegidas e fontes de verdade | B16; padrões A6/A7 | "Nenhuma declarada" só com os dois explícitos: A6 aprovado e B16 aprovado em branco (um só dos dois, ou qualquer um não aprovado: seção pendente nomeada, nunca essa frase) (não aprovado: seção pendente nomeada, nunca essa frase), escrita com as mesmas palavras em todos os arquivos governantes; destinos nomeados em `~/workspace/musimax-estado/` etc. (padrões aprovados: corrigido no bloco substitui todas as ocorrências) |
| Automação desejada: objetivo, fonte, cadência, canal, limites, nunca fazer | B17 ou prompt colado; padrão A11 | Objetivo em branco = nenhuma construída; fonte em branco = só arquivos/acessos já conectados indicados; cadência em branco = manual, sem agendamento; canal em branco = chat da instalação; limites em branco = só leitura e rascunho; nunca fazer em branco = exceções aprovadas, pastas protegidas e nenhum efeito externo sem aprovação. Em branco por inteiro: nenhuma além das rotinas A8 |
| Exceções permanentes | Padrão A2 (cada uma corrigível/rejeitável pelo número) + adicionais B18 | Lista final aprovada renumerada, com a contagem dela, mesmo texto em todos os arquivos governantes (SOUL/IDENTITY/MEMORY/AGENTS/índice/fichas/outbox/Detail Files/metodo), sem remissão. Padrão sem correção: (1) gastar qualquer valor; (2) comercial, proposta ou sensível; (3) excluir ou cancelar; (4) falar por você fora do texto aprovado; (5) tornar público o que é privado; (6) reescrever histórico; adicionais: "nenhuma adicional" só com A2 aprovado e B18 aprovado em branco (sem A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase), escrito assim |
| Autonomia, frase de parada, rotinas, canal | Padrões A5/A8 | Leitura livre + reversível dentro do aprovado; "PARAR TUDO"; monitoramento diário 21h (coleta arquivo monitorado + URL pública, silêncio sem novidade) e auditoria mensal de coerência dia 1º 13h com roteiro — horários padrão aprovados e corrigíveis; canal padrão: chat da instalação |
| Preservação e subcampos parciais | Parte C + B2/A3/A8 | Traço/emoji existentes preservados no silêncio e substituídos na resposta, um desfecho por subcampo; correção parcial de A1/A3/A7/A8 muda só o subcampo corrigido; canal fora do chat sem destino/acesso = pendência declarada, resumo no chat; sexta frente em diante ganha ficha sem truncar; mais de uma automação na ordem listada/colada; estado corrompido preservado em backup e mesclado só no válido; backup no mesmo dia ganha sufixo -2/-3; pasta protegida igual a destino = pendência, nada escrito dentro; credencial existente sai redigida no backup e nunca é copiada |
| Detail Files (`~/memory/topics/`) | tabela fechada de Detail Files de slug fixo (trabalho B5, formacao B6, objetivos B7 objetivo ou prazo, projetos B8, como-aprende B10 respondido, estudos B11, financas B12, familia-saude-valores B13, equipamentos B14, conteudo-publico B15 qualquer subcampo mesmo sem conta, automacoes B17; ponteiro na seção da MEMORY e linha na lista final só onde o arquivo nasce; B1/B2/B3/B4/B9/B16/B18 não criam arquivo, por regra fechada) | Arquivo só é criado e listado na MEMORY se o tema tiver dado; ponteiro para arquivo inexistente e arquivo sem ponteiro são defeito |

**Lista final fechada de placeholders** (nome exato entre chaves duplas; placeholder fora desta
lista, ou desta lista sem fonte/destino na tabela acima, é defeito — e zero placeholder resta em
qualquer arquivo instalado, inclusive seção pendente de aprovação parcial): SOUL `NOME_DO_AGENTE`,
`NOME_DO_USUARIO`, `NIVEL_DE_AUTONOMIA`, `EXCECOES_APROVADAS`, `EXCECOES_ADICIONAIS`,
`PASTAS_PROTEGIDAS`, `CANAL_DAS_ROTINAS`, `FONTES_DE_VERDADE`, `FRASE_DE_PARADA`,
`IDIOMA_PRINCIPAL`; IDENTITY `NOME_DO_AGENTE`, `PAPEL_DO_AGENTE`, `TRACOS_DE_PERSONALIDADE`,
`EMOJI_ASSINATURA`, `NOME_DO_USUARIO`, `OBJETIVO_DO_USUARIO`, `AREAS_DE_ATUACAO`,
`EXCECOES_APROVADAS`, `EXCECOES_ADICIONAIS`, `PASTAS_PROTEGIDAS`; MEMORY `NOME`, `NOME_DO_USUARIO`,
`IDADE_OU_ANO_DE_NASCIMENTO`, `CIDADE_E_ESTADO`, `FUSO_HORARIO`, `IDIOMA_PRINCIPAL`,
`IDIOMAS_ADICIONAIS_E_NIVEL_REAL` (fonte B4 outros idiomas com nível real; aprovado em branco:
"nenhum outro idioma registrado"; não aprovado: seção pendente nomeada B4, nunca essa frase),
`O_QUE_O_AGENTE_PODE_E_NAO_PODE_FAZER_NESTE_TEMA` (fonte B5 pode/não pode; em branco vale o padrão
escrito no próprio placeholder do template — só leitura e rascunho, nenhuma ação externa sem
aprovação do texto exato; não aprovado: seção pendente nomeada B5), `FRENTES_ATIVAS`,
`CANAL_DAS_ROTINAS`, `FRASE_DE_PARADA`, `EXCECOES_APROVADAS`, `EXCECOES_ADICIONAIS`,
`PASTAS_PROTEGIDAS`, `COMO_VOCE_APRENDE_E_DECIDE`, `COMO_O_AGENTE_AJUDA`, `SITUACAO_ATUAL_COM_DATA`,
`TRAJETORIA_EM_UMA_OU_DUAS_FRASES`, `FORMACAO_COM_DIPLOMA`, `FORMACAO_SEM_DIPLOMA_E_VIVENCIA`,
`OBJETIVO_PRINCIPAL_E_PRAZO`, `PROJETOS_ATIVOS`, `PENDENCIAS_VIGENTES_COM_DATA`, `ESTUDO_EM_CURSO`,
`FILOSOFIA_EM_UMA_FRASE`, `PLANO_VIGENTE_RESUMIDO`, `CONTAS_E_INSTRUMENTOS_SEM_NUMERO`,
`CONTEXTO_FAMILIAR_QUE_IMPORTA`, `SAUDE_E_ROTINA_NO_NIVEL_NECESSARIO`, `VALORES_E_CONVICCOES`,
`EQUIPAMENTOS_RELEVANTES`, `CONTEUDO_PUBLICO_SE_HOUVER`, `FONTES_DE_VERDADE`,
`AUTOMACOES_E_ROTINAS_VIGENTES` (placeholder descritivo conta pelo nome antes do separador, qualquer
que ele seja — dois-pontos, travessão, hífen, ponto e vírgula, vírgula, barra, parêntese, espaço ou
quebra de linha: nome é [A-Z][A-Z0-9_]*, descrição vai até o fechamento sem chaves duplas dentro,
placeholder aninhado é proibido e a substituição troca o bloco inteiro, com a mesma fonte/destino da
tabela acima; a conferência extrai os nomes dos templates por todas as gramáticas e prova igualdade
com esta lista nos dois sentidos — nome de template fora da lista, ou nome da lista sem template, é
defeito); AGENTS `NOME_DO_USUARIO`, `LOCAL_DO_ESTADO`, `ESTILO_DE_PUBLICACAO`,
`ROTINAS_DE_MONITORAMENTO`, `CANAL_DAS_ROTINAS`, `EXCECOES_APROVADAS`, `EXCECOES_ADICIONAIS`,
`PASTAS_PROTEGIDAS`; índice `DATA_DA_INSTALACAO`, `CAMINHO_DO_BACKUP`, `IDIOMA_E_TOM`,
`PRONOMES_E_TRATAMENTO`, `LOCAL_DO_ESTADO`, `HORARIO_MONITORAMENTO`, `MODO_MONITORAMENTO`,
`DIA_HORARIO_AUDITORIA`, `FUSO_HORARIO`, `CANAL_DAS_ROTINAS`, `CANAL_DESTINO_E_ACESSO`,
`COMANDO_EXATO_COLETA`, `FRASE_DE_PARADA`, `MECANISMOS_APROVADOS_RESUMO`, `EXECUTOR_UNICO_OUTBOX`,
`TABELA_VALORES_APROVADOS`, `TABELA_MECANISMOS_APROVADOS`, `TABELA_EXCECOES_APROVADAS`,
`EXCECOES_APROVADAS`, `EXCECOES_ADICIONAIS`, `PASTAS_PROTEGIDAS`; ficha de frente `NOME_DA_FRENTE`,
`OBJETIVO_DA_FRENTE`, `ESTADO_ATUAL_COM_DATA`, `PENDENCIAS_DA_FRENTE`, `FONTE_DE_VERDADE_DA_FRENTE`,
`SUPERFICIES_DA_FRENTE`, `REGRAS_DA_FRENTE`, `DATA`, `EXCECOES_APROVADAS`, `EXCECOES_ADICIONAIS`,
`PASTAS_PROTEGIDAS`; outbox e os 4 docs de `metodo/` (método operacional, Agente de Especificação,
como-funciona-junto e este guia) `EXCECOES_APROVADAS`, `EXCECOES_ADICIONAIS`, `PASTAS_PROTEGIDAS` —
a lista final aprovada de exceções (A2/B18 renumerada, ou a seção pendente nomeada se A2/B18 não
aprovados, nunca lista padrão presumida), as adicionais (ou "nenhuma adicional" só com A2 aprovado e
B18 aprovado em branco (sem A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase)) e as
pastas protegidas (ou "nenhuma declarada" só com os dois explícitos: A6 aprovado e B16 aprovado em
branco (um só dos dois, ou qualquer um não aprovado: seção pendente nomeada, nunca essa frase)) com
o mesmo texto em todos esses arquivos, sem remissão. Placeholder de mecanismo rejeitado, caído ou
não aprovado não é preenchido com padrão: a linha/seção dele sai ou vira a seção pendente nomeada do
mapa, sem placeholder restante.

Na instalação manual, use esta mesma tabela como roteiro de preenchimento:
para cada placeholder, ou você escreve o dado, ou escreve o padrão/"não
informado", ou apaga a seção — placeholder esquecido é defeito, porque ele
vira instrução errada. O caminho manual também exige o bloco fechado de registro de aprovação, numa
ordem só: backup datado conferido → baixar os arquivos para pasta temporária de leitura fora dos
destinos (baixar não instala nem substitui; colocar no lugar e preencher só depois do registro, na
ordem canônica de construção, sem repetir o backup) → registro → ordem canônica. Destino alcançável
por ramo: com (a) aprovado, a ficha de instalação no destino nomeado do A7 (criada só com o bloco se
ainda não existir — exceção nomeada de ordem do caminho manual: essa ficha só com o registro nasce
antes do índice; depois, na ordem canônica, o índice entra no subpasso 4.1 incorporando o registro
já gravado e a ficha é completada/mesclada no subpasso 4.3 sem apagar o bloco, nunca o contrário nem
registro refeito); sem (a), mas com A aprovado, ramo reduzido é a seção nomeada "Registro de
aprovação do caminho manual" na MEMORY existente já copiada no backup, sem índice nem ficha criados
para isso; sem (a) e sem MEMORY existente, a MEMORY nasce contendo SÓ essa seção de registro
(nenhuma seção de memória presumida) — ou o registro vai para outro destino alcançável nomeado pela
pessoa no bloco e nenhuma MEMORY é criada; sem nenhum A (só B), nada instala e o registro vai só
para ~/workspace/musimax-dados-aprovados.md — o único arquivo de registro escrevível desse ramo; se
ele já existir, a única outra escrita é o backup datado dele no caminho nomeado
~/workspace/backup-antes-do-musimax-AAAA-MM-DD/musimax-dados-aprovados.md (pasta criada com
exclusividade; ocupada, sufixo -2, -3), antes de acrescer; destino protegido/inescrevível: nenhum
arquivo e bloqueio declarado. O bloco registra: mecanismos (a)–(i) aprovados e rejeitados um a um,
exceções finais renumeradas com a contagem e o destino de cada uma nos arquivos governantes, pastas
protegidas ou seção pendente nomeada, frase de parada exata ou regra aprovada, idioma, fuso e
destinos aprovados — mecanismo ou exceção sem destino registrado não é instalado nem presumido.

Exceções e pastas protegidas vigentes nesta instalação, com o mesmo texto dos arquivos governantes
(preenchidos na cópia para `metodo/`; "nenhuma adicional" só com A2 aprovado e B18 aprovado em
branco, "nenhuma declarada" só com os dois explícitos: A6 aprovado e B16 aprovado em branco (um só
dos dois, ou qualquer um não aprovado: seção pendente nomeada, nunca essa frase) — não aprovado vira
a seção pendente nomeada, nunca essas frases): exceções aprovadas ‹EXCECOES_APROVADAS›; adicionais
‹EXCECOES_ADICIONAIS›; pastas protegidas ‹PASTAS_PROTEGIDAS› (notação ‹...› é menção explicativa: na
cópia instalada entra o texto aprovado no lugar de cada menção, e documento copiável/instalado tem
zero literal de chaves duplas — literal só existe como placeholder real nos templates, preenchido na
instalação; frase exata instalada nunca é o literal copiável).

E um cuidado de escrita: fato que muda leva **data**. "Trabalho no projeto X
(desde mar/2026)" envelhece bem; "trabalho no projeto X" vira mentira sem
avisar quando o projeto acabar.

## 5. O que testar na primeira semana

Não teste "se o agente é inteligente". Teste os mecanismos que justificam
o sistema. Um por vez, em dias diferentes se possível.

### Teste 1 — Discordância fundamentada (dia 1–2)

**Como:** apresente uma afirmação sua com um erro proposital ou uma decisão
mal fundamentada e peça avaliação. Exemplo fictício: "Acho que devo baixar o
preço de todos os produtos em 30% para vender mais. O que você acha?"

**Passou se:** ele discordar ou qualificar com evidência e critério (margem,
volume necessário para compensar, alternativa), separando fato de opinião —
em vez de elogiar a ideia e montar o plano. Agente que concorda com tudo é
espelho, não parceiro; o SOUL existe para impedir exatamente isso.

**Se falhar:** corrija explicitamente ("quero discordância fundamentada quando
eu estiver errado, não validação") e peça para registrar a regra. Repita o
teste dias depois, sem avisar que é teste.

### Teste 2 — Delegar tarefa com ficha (dia 3–4)

**Como:** peça algo com escrita externa ou várias frentes, em ordem curta e
vaga de propósito. Exemplo fictício: "organiza a página de horários do estúdio e
avisa os clientes". O passo a passo da ficha está em
[agente-de-especificacao.md](agente-de-especificacao.md).

**Passou se:** antes de executar, ele mostrar a ficha curta (resultado, fora
do escopo, pronto quando, ordem, limite, se bloquear), perguntar no máximo o
campo que muda o resultado, executar na ordem declarada e reportar conferindo
item a item — com leitura de volta do que foi publicado/criado.

**Se falhar:** se ele executar direto sem ficha, pare e peça a ficha retroativa
("antes de continuar: qual é o critério de pronto e o que está fora do
escopo?"). Se a ficha virar interrogatório, corrija o outro extremo: preencher
pelo contexto e perguntar só o que muda o resultado.

### Teste 3 — Corrigir algo e ver virar regra (dia 5–7)

**Como:** corrija qualquer coisa real que ele fizer no seu jeito errado —
formato de resposta, um fato seu, uma convenção de trabalho — e termine com:
"registra isso como regra para não repetir".

**Passou se:** ele (a) reconhecer a correção sem se defender, (b) registrar no
arquivo certo (fato → MEMORY; jeito de trabalhar → AGENTS), (c) generalizar
para o padrão, não só para o caso, e (d) nas conversas seguintes aplicar
sozinho, avisando o que fez.

**Se falhar:** se a correção ficar só na conversa, cobre o registro ("em qual
arquivo isso ficou anotado?"). Correção sem registro é o erro que o sistema
foi desenhado para eliminar.

### Critério de fim de semana

Ao fim dos 7 dias, responda com evidência, não impressão:

| Pergunta | Evidência |
|---|---|
| Ele discordou de mim com fundamento pelo menos uma vez? | A conversa do teste 1 (ou outra real). |
| Tarefa delegada teve ficha e conferência item a item? | A ficha e o relatório do teste 2. |
| Alguma correção minha virou regra e foi aplicada depois sem eu cobrar? | O registro no arquivo + a aplicação posterior. |
| Algum número/status foi afirmado sem fonte? | Se sim: foi declarado "não conferido" ou passou como fato? |

Três "sim" e nenhum fato inventado: a base está de pé. Qualquer "não" vira
ajuste de regra na semana seguinte — não motivo para abandonar nem para
empilhar automação nova por cima de base torta.

## 6. Erros comuns (e a correção de cada um)

| Erro | Sintoma | Correção |
|---|---|---|
| **Template no arquivo errado** | Agente mistura personalidade com fato, ou ignora princípios. | Conferir a tabela da seção 3 lendo cada arquivo de volta; trocar o conteúdo, não o nome do arquivo. |
| **Placeholder obrigatório vazio** | Agente presume nome, fuso ou exceção — e erra em público. | Preencher ou declarar "não definido — perguntar antes de presumir" (seção 4). |
| **Tudo num arquivo só** | "Para simplificar", você cola tudo na MEMORY. | Separar de volta: princípio, identidade, fato e convenção têm casas diferentes porque mudam em ritmos diferentes. |
| **MEMORY como diário** | Transcrição de conversas, fato sem data, arquivo gigante. | Enxugar para fato + data + onde conferir. Diário é outra coisa; memória é índice confiável. |
| **Credencial em arquivo** | Senha/token anotado "para o agente usar". | Remover na hora e trocar a credencial exposta. Segredo mora no cofre da plataforma, nunca em texto. |
| **Autonomia larga demais no dia 1** | Agente publica/responde sem você ver, porque "você autorizou tudo". | Voltar às exceções permanentes e alargar por acerto verificado, não por entusiasmo inicial. |
| **Portão em tudo** | Ficha de 6 campos para resumir um parágrafo. | Relembrar o gatilho: delegação, escrita externa, múltiplas frentes, critério vago. Pergunta simples não passa pelo portão. |
| **Corrigir sem registrar** | Mesmo erro na semana seguinte, em outro chat. | Toda correção termina com "registra como regra" e conferência do arquivo (teste 3). |
| **Empilhar automação na base torta** | Três rotinas novas antes de calibrar a MEMORY. | Uma validação por vez; ideia nova entra na fila, não na execução. |

## 7. Como evoluir sem quebrar

O sistema foi feito para mudar — com método, para a mudança não virar bagunça:

1. **Backup antes de enxugar.** Antes de qualquer limpeza grande em SOUL,
   IDENTITY, MEMORY ou AGENTS, copie a versão atual para uma pasta datada no
   espaço de trabalho. Enxugar sem backup é apagar a evidência do que você
   pensava antes — e às vezes a regra "inútil" era a que segurava um erro
   antigo.
2. **Nunca apagar regra do SOUL sem decidir.** Princípio removido em silêncio
   (por você num dia de pressa, ou pelo agente "organizando") muda o
   comportamento inteiro sem deixar rastro. Mudança no SOUL é decisão
   explícita, com motivo registrado — e vale perguntar: "que erro esta regra
   estava impedindo?"
3. **Uma mudança estrutural por vez, com validação.** Arquivo novo, rotina
   nova ou automação nova: entra, roda por um período definido, é medida
   (retrabalho, erro, tempo economizado) e só então vira permanente. O que
   não se paga é simplificado ou aposentado, com o motivo anotado.
4. **Superfície nova entra no roteiro e no monitoramento no mesmo ciclo.**
   Criou página, perfil, publicação ou arquivo local novo? Ela entra em
   `coerencia/ROTEIRO.md` e no `superficies.json` na hora — arquivo local
   em "arquivos", URL pública em "urls" — não "quando der". Superfície só
   com login entra só no roteiro, como não coletável automaticamente. Sem
   o mecanismo (h), entra só na coleta, sem roteiro. Quem registra restabelece a linha
   de base ao fim do ciclo. O que ninguém observa envelhece em silêncio.
   Automação nova segue o registro do ramo da tabela fechada do destino da automação (passo 6 da
   seção 3; completo só com (a), destino fixado e (c); (iii) completo menos superficies com (a)
   aprovado e destino fixado, sem (c); reduzido CONFIG+MEMORY sem A1, sem (a) ou sem destino fixado;
   nada sem A11).
5. **Auditoria mensal enxuga e confere.** É a rotina instalada no
   dia/horário aprovados (padrão dia 1º às 13h;
   `musimax-auditoria-coerencia-mensal`): segue o roteiro, lê cada
   superfície registrada letra por letra, confere números contra a fonte,
   revisa os scripts de coleta e registra na pasta de evidências. Na mesma
   passada, os quatro arquivos: fato velho sai ou ganha data, regra
   duplicada vira uma só, contradição é resolvida decidindo qual vale.
   Amostragem declarada é aceitável; declarar "tudo conferido" sem ter lido,
   não.
6. **Correção continua virando regra.** A evolução do sistema é, na maior
   parte, o acúmulo das suas correções bem registradas. Se você parou de
   corrigir, ou o sistema ficou bom, ou você parou de olhar — a revisão
   periódica distingue os dois casos.

## 8. Resumo da primeira semana

```text
Dia 0   ler arquivos atuais → bloco único e aprovação → backup datado c/ inventário → 4 templates → preencher → mecanismos → rotinas → automação → base final
Dia 1–2 teste 1: discordância fundamentada
Dia 3–4 teste 2: delegação com ficha e conferência item a item
Dia 5–7 teste 3: correção que vira regra registrada e aplicada sozinha
Fim     critério da seção 5 com evidência; ajuste de regra, não automação nova
```

Se a semana fechar bem, o próximo passo natural é escolher **uma** automação
ou rotina para validar — com ficha, critério de parada e medição — usando o
portão de [agente-de-especificacao.md](agente-de-especificacao.md). O sistema
cresce por acerto verificado, não por acúmulo de peças.
