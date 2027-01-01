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

COMO USAR: copie para `~/workspace/musimax-estado/frentes/<slug-da-frente>/ESTADO.md`
uma vez por frente respondida no bloco único da instalação (e uma ficha
"instalacao-musimax" sempre, mesmo se nenhuma frente for respondida;
instalacao-musimax é slug reservado alocado antes das frentes —
frente ou automação que normaliza para ele, ou colide com frente,
ganha sufixo -2, -3 com ficha separada).
Preencha cada placeholder entre chaves duplas com o dado respondido no item B8 do bloco único
(objetivo, estado, pendências, onde mora/fonte, superfícies com URL
pública se houver e regras próprias da frente), com o que já existia
nos arquivos da pessoa ou com o documento anexado. Destino de cada subcampo em branco:
objetivo/estado "não informado"
(sem data presumida); pendência sub-subcampo a sub-subcampo ("o que" em branco =
"pendência sem descrição informada"; aguardando quem em branco =
"aguardando: não informado"; desde quando em branco = "desde:
data não informada", sem presumir); superfícies/regras "nenhuma
registrada" (regras: "nenhuma registrada além das regras gerais e
das exceções aprovadas"); onde mora/fonte padrão A7 escrito como
padrão. Preencha {{EXCECOES_APROVADAS}} (lista final A2/B18
renumerada), {{EXCECOES_ADICIONAIS}} (ou "nenhuma adicional" só com A2 aprovado e B18 aprovado em
branco (sem A2 ou B18 não aprovado: seção pendente nomeada, nunca essa frase)) e
{{PASTAS_PROTEGIDAS}} ("nenhuma declarada" só com os dois explícitos: A6 aprovado e B16 aprovado em
branco (um só dos dois, ou qualquer um não aprovado: seção pendente nomeada, nunca essa frase) (não
aprovado: seção pendente nomeada, nunca essa frase)) com o mesmo texto
de todos os arquivos governantes. Arquivo GOVERNANTE e monitorado:
exemplo fictício é apagado na instalação, e quem escreve aqui
restabelece a linha de base da coleta ao fim do ciclo. Na ficha instalacao-musimax, registre também
o ramo de fuso: com fuso governante, os agendamentos conferidos; sem fuso governante, config
fuso="não informado", base provisória/final e teste de silêncio executados, nenhum agendamento A8
criado e pendência de fuso declarada. Apague este
bloco de instrução da cópia instalada. Sem o mecanismo (a), esta
ficha não existe: o registro reduzido mora na MEMORY e nenhuma ficha
é criada. Sem o mecanismo (e), a seção de delta abaixo é removida inteira; sem (c), todo parágrafo
de linha de base/restabelecimento é removido; sem (f), nenhuma menção a auditor sobra (autochecagem
declarada); sem (d), delta registra correção aplicada no caso, sem regra nova.
-->

# Ficha da frente — {{NOME_DA_FRENTE}}

- **Objetivo (uma frase verificável):** {{OBJETIVO_DA_FRENTE}}
- **Estado atual (com data):** {{ESTADO_ATUAL_COM_DATA}}
- **Pendências (o que, aguardando quem, desde quando):** {{PENDENCIAS_DA_FRENTE}}
- **Fonte de verdade desta frente (onde conferir número/status):** {{FONTE_DE_VERDADE_DA_FRENTE}}
- **Superfícies (páginas/perfis/publicações desta frente):** {{SUPERFICIES_DA_FRENTE}}
- **Regras próprias desta frente:** {{REGRAS_DA_FRENTE}}
- **Exceções permanentes aprovadas (sempre decisão da pessoa, o mesmo texto em todos os arquivos
  governantes, sem remissão):** {{EXCECOES_APROVADAS}}. Adicionais: {{EXCECOES_ADICIONAIS}}. Pastas
  protegidas: {{PASTAS_PROTEGIDAS}}.

## Automação (só quando esta frente é uma automação; senão, esta seção sai inteira)

Mesma lista fechada de campos da CONFIG.md, do índice e do passo 6, campo a campo, sem campo a mais
nem a menos: objetivo, fonte de dados, cadência, canal + destino + acesso, limites, o que nunca
fazer, comando/ferramenta, agendamento (nome, modo ou pendência declarada), superficies, roteiro,
evidência e bloqueio. Subcampo em branco usa o padrão do B17; agendamento só é declarado com nome
conferido na lista — cadência manual, plataforma sem agendamento ou cadência dependente de fuso sem
fuso governante é pendência declarada aqui e na CONFIG.md, nunca agendamento fingido.

## Registro (delta) — mais recente primeiro

Antes de declarar qualquer entrega desta frente pronta, grave aqui um delta
curto: o que foi criado/alterado e como; decisões e alternativas descartadas;
números-fonte e onde conferir; erros e a regra que nasceu deles (sem o mecanismo (d) aprovado: erros
e a correção aplicada no caso, sem regra nova); auditoria
separada e resultado (ou "não auditado e pendente"; sem o mecanismo
(f): evidência de autochecagem do executor, sem promessa de
auditoria); estado antes × depois;
pendências com dono e próxima ação; como desfazer. Item que não se aplica se
marca "não se aplica" — nunca omissão silenciosa. Ao fim do ciclo,
quem escreveu nesta ficha monitorada restabelece só este item
(`--restabelecer --proprio '<item desta ficha>'`, evidência na pasta de
evidências: `auditorias/` com (f) aprovado, `evidencias/` sem (f)) —
registro próprio não vira novidade e mudança externa simultânea
continua novidade, nunca absorvida. Depois da base final da
instalação, qualquer escrita nova nesta ficha repete esse
restabelecimento antes do relatório; o veredito final (do auditor
com (f); sem (f), a evidência de autochecagem do executor) mora na
pasta de evidências (não monitorada), nunca só aqui depois da base
final. Sem (c), este parágrafo é removido; sem (e), a seção de delta
inteira é removida.

### {{DATA}} — instalação do MusiMax

- Ficha criada na instalação a partir do bloco único aprovado.
- Estado inicial registrado acima; pendências sem fonte marcadas como
  "não informado", nenhuma inventada.
