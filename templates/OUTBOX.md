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

COMO USAR: copie para o outbox.md do local de estado aprovado na
instalação (padrão ~/workspace/musimax-estado/outbox.md; caminho
corrigido no bloco substitui o padrão). É o registro de intenções de
efeito externo que não pode duplicar nem sumir (publicar, responder,
candidatar, enviar). Preencha {{EXCECOES_APROVADAS}} (lista final
aprovada A2/B18, renumerada), {{EXCECOES_ADICIONAIS}} (ou "nenhuma adicional" só com A2 aprovado e
B18 aprovado em branco (sem A2 ou B18 não aprovado: seção pendente
nomeada, nunca essa frase)) e {{PASTAS_PROTEGIDAS}} ("nenhuma declarada" só com os dois explícitos:
A6 aprovado e B16 aprovado em branco (um só dos dois, ou qualquer um não aprovado: seção pendente
nomeada, nunca essa frase) (não aprovado: seção pendente nomeada, nunca essa frase)) com
o mesmo texto de todos os arquivos governantes. Arquivo GOVERNANTE:
a linha de exemplo fictício abaixo é apagada na instalação, sempre.
Apague este bloco da cópia.
-->

# Outbox — efeitos externos que não podem duplicar

Regra: **antes** do efeito, registre a intenção com chave única.
**Depois** do efeito, confirme com evidência lida de volta da
superfície real (link, recibo, leitura). Caiu no meio: releia a
superfície real — efeito lá = CONFIRMADO sem repetir; efeito ausente
= volta a PENDENTE; não deu para saber = **INCERTO** visível,
aguardando decisão da pessoa. Nunca repetição cega, nunca "tudo bem"
por omissão.

**Chave única, algoritmo exato, uma só serialização** (a mesma em
AGENTS, OUTBOX e método — divergência entre eles é defeito).
Normalize `acao` e o alvo quando ele é nome livre: Unicode NFC,
minúsculas (casefold), acentos removidos (NFD sem marcas
combinantes), qualquer sequência de espaços/quebras vira um espaço
só, pontas aparadas. Alvo que é identificador estável (URL, @perfil,
e-mail, id) **não** é fundido por essa normalização: preserva acento,
pontuação e caixa, só esquema/host de URL em minúsculas e pontas
aparadas. O **alvo canônico** é esse identificador preservado ou, sem
identificador, o nome normalizado — nunca os dois tratamentos ao
mesmo tempo; a forma original legível fica ao lado, fora da chave.
"Responder  Comentário" em "Perfil do Estúdio" e "responder
comentario" em "perfil do estudio" são a mesma intenção e geram a
mesma chave; "@Estúdio" e "@estudio" são alvos diferentes. Serialize
o objeto `{"acao": <ação normalizada>, "alvo": <alvo canônico>,
"conteudo_sha256": <sha256 hex do conteúdo exato aprovado, bytes
UTF-8, sem aparar nem normalizar — conteúdo diferente é intenção
diferente>, "discriminador": <ocorrência/data/edição/id em texto
exato aparado nas pontas; sem repetição prevista, "unico">, "frente":
<slug exato da frente>}` em JSON com chaves ordenadas, separadores
`,` e `:`, UTF-8 sem escapar acento. A chave é o sha256 hex completo
(64 caracteres) dessa serialização. Mesma chave já na tabela = mesma
intenção: não cria segunda linha nem segundo efeito; quem encontra a
chave lê o estado dela e segue a recuperação, não executa de novo.
Repetição legítima só com discriminador novo (janela de repetição
aprovada registrada na ficha/CONFIG, vencida, gera o discriminador da
janela); sem discriminador novo, mesma intenção para sempre. Célula de tabela escapa, nesta ordem:
barra invertida como `\\`, barra vertical como `\|`, crase como `` \` ``, colchetes como `\[` e
`\]`, parênteses sempre como `\(` e `\)` (sem julgamento de se formariam link), exclamação sempre
como `\!` e ênfase literal como `\*`, `\_` e `\~` (dado literal em célula nunca vira link, imagem
nem ênfase), quebra de linha como `<br>` e `<`, `>` e `&` como entidade (`&lt;`, `&gt;`, `&amp;`)
quando não é HTML pretendido, com a contagem de colunas conferida na leitura de volta.

**Reivindicação com exclusividade (um executor por linha).**
1. Antes de adquirir, confira se existe qualquer
   `outbox.lock.recuperacao-*/`: havendo reserva de recuperação,
   espere e releia, nunca transicione. Adquira a trava criando o
   diretório `outbox.lock/` ao lado deste arquivo (criação de
   diretório é atômica no mesmo sistema de arquivos: se já existe,
   outro executor está reivindicando — releia a tabela e espere;
   nunca prossiga sem a trava) e confira a reserva de novo logo
   depois de criar: se ela apareceu, remova a própria trava sem
   transicionar e espere a recuperação terminar. Sem reserva, grave
   dentro da trava recém-criada, por criação exclusiva
   (O_EXCL|O_NOFOLLOW; `dono.txt` já presente é plantado/corrida,
   nunca truncado), o `dono.txt` nas sete linhas fechadas
   `executor=` (nome do agente + chat/sessão), `chave=`,
   `versao_esperada=`, `criado_em=`, `heartbeat=`, `prazo=`
   (padrão: `criado_em=` + 30 minutos) e `token=` único de posse,
   que só existe depois de o `dono.txt` existir e ser relido
   (formato fechado abaixo).
   **Quem renova o heartbeat é o executor dono da trava**,
   reescrevendo `dono.txt` a cada no máximo 2 minutos enquanto a
   reivindicação/transição durar e antes de cada escrita no outbox.
   Heartbeat com menos de 5 minutos = trava **viva**: esperar e reler,
   nunca recuperar nem remover. Entre 5 e 15 minutos = janela de
   espera: reler a cada minuto, nunca recuperar; se o heartbeat
   renovar, a trava volta a viva. Só com heartbeat vencido há mais de
   15 minutos, sem renovação em toda a janela, a trava é órfã
   recuperável pelo procedimento abaixo. Trava viva nunca é
   recuperada.
2. Dentro da trava, releia a tabela e confira estado e versão
   esperados da linha. Sequência de versão fechada: criação =
   PENDENTE versão 1 (chave ausente, conferido dentro da trava);
   reivindicar = EXECUTANDO versão anterior +1; confirmar =
   CONFIRMADO versão anterior +1; cair sem saber = INCERTO versão
   anterior +1; efeito ausente na recuperação = volta a PENDENTE
   versão anterior +1 e pode ser reivindicado de novo (+1). Nenhuma
   transição pula número nem reusa versão; estado/versão diferentes
   do lido = outro executor mexeu: solte a trava, releia e siga a
   recuperação, nunca sobrescreva.
3. Grave a transição — estado novo, **executor** (nome do agente +
   chat/sessão), **versão** incrementada de 1 a cada transição,
   horário e, ao reivindicar, **reivindicado em**, **heartbeat** e
   **prazo** no formato fechado abaixo — escrevendo arquivo
   temporário e renomeando sobre este outbox — symlink grava no alvo
   (temporário na pasta do alvo, rename sobre o alvo, link intacto) e
   hardlink grava no mesmo inode a partir do temporário conferido,
   com fsync, nunca rename sobre o link (identidade preservada;
   nesse ramo a troca não é rename atômico, limite declarado).
   Releia de volta.
4. Solte a trava na ordem escrita (reconferir token e identidade do
   diretório, remover `dono.txt` só com a identidade da aquisição,
   reconferir o diretório e só então remover `outbox.lock/`) e só
   então execute o efeito.
5. Confirme do mesmo jeito (trava, reler, gravar CONFIRMADO com
   evidência e versão+1, reler, soltar).
Trava órfã (heartbeat vencido há mais de 15 minutos, sem renovação
na janela de 5–15; trava viva nunca entra aqui) não é removida no
escuro — procedimento fechado de recuperação:
Trava **sem dono/heartbeat legível** (sem `dono.txt`, dono ilegível ou
sem heartbeat — executor que caiu entre criar o diretório e gravar o
dono) segue critério fechado de mtime+espera, sem roubar trava viva:
a idade é a do mtime mais recente entre `outbox.lock/` e qualquer
arquivo dentro dele; mtime no futuro é trava viva (relógio divergente,
nunca recuperar). Com menos de 5 minutos, esperar e reler; entre 5 e
15, janela de espera relendo a cada minuto; só com idade maior que 15
minutos **e** duas leituras separadas por pelo menos 2 minutos com
mtime e conteúdo interno inalterados (nenhum `dono.txt` novo, nenhum
heartbeat) a trava sem dono é órfã recuperável pelo procedimento
abaixo. Depois da renomeação de reivindicação, reler dentro da trava
renomeada: se aparecer dono/heartbeat fresco (menos de 5 minutos) ou
o mtime tiver mudado desde a observação, era trava viva — não
transicionar linha nenhuma, não executar efeito, restaurar a trava
renomeando `trava/` de volta para `outbox.lock/` se ele estiver ausente
e removendo a reserva vazia; se já houver outra trava no lugar, manter
a reserva com a trava dentro como evidência,
registrar o achado na ficha e no índice e esperar a trava vigente —
nunca duas reivindicações ao mesmo tempo. Sem dono legível e sem
linha identificável, vale o passo b abaixo: nenhuma transição
inventada.
a. Reivindique a trava órfã com reserva atômica do nome de recuperação: primeiro crie o diretório
`outbox.lock.recuperacao-<AAAAMMDDTHHMMSS>-<executor-sanitizado>-<sufixo>/` com criação exclusiva
(mkdir que falha se o nome já existir, inclusive só diferindo na caixa — nome ocupado ganha `-2`,
`-3` na ordem, cada tentativa uma criação exclusiva nova, nunca conferir nome livre e depois
renomear, que é corrida), só então renomeie `outbox.lock/` para dentro da reserva como `trava/`; o
dono fica em `outbox.lock.recuperacao-.../trava/dono.txt`, restaurar é renomear `trava/` de volta
para `outbox.lock/` e remover a reserva vazia, e remover a trava recuperada é remover a reserva
inteira. A criação
   exclusiva da reserva mais a renomeação da trava para dentro dela
   é a reivindicação: só um executor de recuperação consegue; quem
   falhar porque a reserva já existe, ou porque a trava sumiu/mudou,
   relê a tabela e espera — nunca renomear sobre diretório existente
   nem para nome só conferido como livre.
   Exclusão durante toda a recuperação (a mesma em OUTBOX, AGENTS regra 15, método, guia, README e
   INDICE): executor normal, antes de criar `outbox.lock/` e de novo logo depois de criar, confere
   se existe qualquer `outbox.lock.recuperacao-*/`; havendo reserva viva, espera e relê, nunca
   transiciona — se criou a trava na janela, remove a própria trava (só com token de posse
   conferido) sem transicionar e espera. Imediatamente antes do rename/escrita de qualquer
   transição, o executor normal reconfere reserva de recuperação, token da própria trava e versão
   esperada da linha — retomado depois de pausa maior que 15 minutos, essa reconferência é
   obrigatória antes de transicionar, sem exceção: divergiu qualquer um, não transiciona, solta só a
   própria trava com token conferido, relê e espera. A reserva tem dono próprio: quem a cria grava
   nela `dono.txt` no formato fechado exato do dono, sete linhas nesta ordem: `executor=`, `chave=`,
   `versao_esperada=`, `criado_em=`, `heartbeat=`, `prazo=`, `token=` (o mesmo formato da trava, sem
   linha extra, faltante ou duplicada), renova o heartbeat a cada no máximo 2 minutos e declara
   `prazo=` (padrão: `criado_em=` + 30 minutos; maior só o registrado na ficha/CONFIG, e `prazo=`
   nunca muda na renovação); reserva sem dono legível segue idade por mtime nas mesmas janelas de
   5/15 minutos da trava. Só o recuperador que criou a reserva renomeia a trava órfã, reconferindo
   dono/heartbeat/mtime imediatamente antes da renomeação; segundo recuperador nunca renomeia trava
   viva nem reserva viva alheia, espera. Se a renomeação falhar (trava sumiu, mudou ou voltou a
   viva), o recuperador remove a própria reserva vazia — só ela, com token conferido e sem `trava/`
   dentro — antes de esperar, para reserva vazia nunca virar deadlock; reserva com `trava/` dentro
   nunca é removida nessa limpeza. Fonte da reserva, sem inventar chave/versão/sufixo: a reserva
   nasce sempre no formato fechado de sete linhas, mas com fonte nomeada quando a linha ainda não é
   identificável — dono da trava ilegível/ausente, nenhuma linha em EXECUTANDO ou mais de uma linha
   em EXECUTANDO. Nesses casos o recuperador gera o token, deriva a chave provisória como o sha256
   hex de `musimax-reserva-provisoria` + token (64 hex, formato fechado válido, nunca chave de linha
   inventada), grava `versao_esperada=0` — o zero nomeado de antes da v1, nenhuma linha identificada
   ainda, nunca versão de linha presumida — e o sufixo do nome sai dessa chave provisória + executor
   + data/hora, pela mesma fórmula. Identificada a linha dentro da trava renomeada, o recuperador
   atualiza, com token conferido, só as linhas `chave=` e `versao_esperada=` do dono da reserva para
   a chave e a versão reais da linha, antes de transicionar — as duas linhas juntas, atomicamente
   (arquivo temporário na mesma pasta da reserva + rename, nunca estado intermediário com chave real
   e versao_esperada=0 nem o inverso); com mais de uma linha em EXECUTANDO, a reserva fica
   provisória (versao_esperada=0) até cada linha ser identificada, e a cada linha identificada o par
   chave=/versao_esperada= é atualizado atomicamente para ela antes da transição dela, uma por vez,
   sem chave única inventada para o conjunto e sem reusar a versão da linha anterior; sem linha
   identificável, a provisória permanece até o registro na ficha e no índice e a limpeza. Linha já
   identificável antes da reserva usa a chave/versão reais desde o nascimento. Múltiplas reservas
   abandonadas coexistindo: ordem escrita uma por vez, da mais antiga para a mais nova por
   `criado_em=` do dono ou, sem dono legível, por mtime (empate: nome em ordem lexicográfica); cada
   uma segue a ordem composta inteira na própria reserva do recuperador, nunca duas reservas
   abandonadas renomeadas para dentro da mesma reserva, e a seguinte só começa depois de a anterior
   transicionar/registrar e limpar. Corrida renomear trava/reserva que voltou viva, em todo ramo
   (trava simples, reserva abandonada, aninhada): depois de cada renomeação, reconferir
   dono/heartbeat/mtime dentro do destino renomeado (`trava/`, `reserva-anterior/`,
   `reserva-anterior/reserva-anterior/trava/`); aparecendo dono/heartbeat fresco (menos de 5
   minutos) ou mtime mudado desde a observação, era viva — não transicionar nem executar, restaurar
   renomeando de volta ao nome original se ele estiver ausente (`trava/` para `outbox.lock/`,
   `reserva-anterior/` para o nome original da reserva) e remover só a própria reserva vazia; nome
   original ocupado por outra trava/reserva viva: manter o renomeado como evidência dentro da
   própria reserva, registrar na ficha e no índice e esperar — nunca duas reivindicações ao mesmo
   tempo nem remoção de dono fresco. Reserva abandonada (heartbeat vencido há mais de 15 minutos e
   prazo vencido, sem renovação na janela, ou mtime equivalente sem dono legível) é recuperável pelo
   segundo recuperador sob a mesma exclusão: ele cria a própria reserva por criação exclusiva e
   segue a ordem composta escrita do crash duplo (reserva abandonada e trava nova órfã do primeiro
   recuperador coexistindo): primeiro renomeia a `outbox.lock/` órfã vigente para dentro da própria
   reserva como `trava/`, depois renomeia a reserva abandonada para dentro da própria como
   `reserva-anterior/`, e só então adquire a trava nova própria e transiciona sob ela; sem trava
   vigente, renomeia só a reserva abandonada como `reserva-anterior/` e trata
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
   recuperador sobrescreve transição feita sob a trava nova de outro.
b. Dentro da trava renomeada (`outbox.lock.recuperacao-.../trava/`), leia `dono.txt` se existir
(executor,
   chave, versão esperada, data/hora do executor que caiu) e releia
   a tabela: identifique a linha pela chave do dono ou, sem dono
   legível, pela linha em EXECUTANDO/PENDENTE cuja versão bate com
   o achado — sem linha identificável, nenhuma transição de versão é
   inventada: registre o achado na ficha da frente e no índice, remova
   a reserva de recuperação inteira depois do registro e nenhuma linha muda de estado;
   com mais de uma linha em EXECUTANDO, cada uma é conferida na
   superfície e transiciona com a própria versão+1.
c. Com a reserva e a trava nova de pé, confira a superfície real:
   efeito presente = CONFIRMADO com a
   evidência lida; efeito ausente = PENDENTE; não deu para saber =
   INCERTO. Grave essa transição do mesmo jeito da reivindicação
   normal (temporário renomeado sobre o alvo, symlink preservado;
   hardlink gravado no mesmo inode, nunca rename sobre o link), com
   **executor** = executor de recuperação identificado, **versão**
   = versão anterior da linha +1 (sem pular nem reusar) e a
   evidência citando a trava órfã (dono, data/hora, achado na
   superfície), relendo a versão da linha imediatamente antes da
   escrita (versão mudou = outro executor transicionou sob trava
   legítima: não sobrescrever, reler e seguir a recuperação).
   Releia de volta.
d. Só depois da gravação conferida, remova a reserva de recuperação
   inteira `outbox.lock.recuperacao-.../` (com a `trava/` dentro) e
   por último solte a trava nova `outbox.lock/`. A linha INCERTO continua visível
   aguardando decisão da pessoa ou evidência que resolva — a trava
   sai porque o estado já está gravado, não porque o caso fechou;
   decisão/evidência posterior transiciona a linha de novo
   (versão +1, executor de quem resolveu) pelo procedimento normal.
Nunca remover trava órfã antes de gravar e reler o estado, nunca
executar o efeito de novo a partir da recuperação. Onde a
plataforma/sistema de arquivos não garante a atomicidade da trava, a
promessa reduz por escrito no índice: executor único designado,
reivindicação paralela proibida — Markdown sozinho não garante
exclusividade entre executores simultâneos.

**EXECUTANDO sem trava, heartbeat e prazo — formato fechado** (o mesmo em OUTBOX, AGENTS regra 15 e
método seção 7). A linha em `EXECUTANDO` carrega, além de executor e versão: **reivindicado em**,
**heartbeat** e **prazo**, todos em ISO 8601 com deslocamento e nome do fuso aprovado ao lado (ex.:
`2026-01-10T21:00:00-03:00 America/Sao_Paulo`); sem fuso governante, leitura do relógio local sem
deslocamento com `tz=not-informed` ao lado, e a idade é calculada nesse mesmo relógio, declarado.
`dono.txt` da trava e da reserva tem exatamente uma linha por campo, nesta ordem: `executor=`,
`chave=`, `versao_esperada=`, `criado_em=`, `heartbeat=`, `prazo=`, `token=`, com os mesmos formatos
de data/hora. Heartbeat ilegível, sem deslocamento fora do ramo sem fuso, ou no futuro é trava/linha
**viva** por divergência de relógio: esperar e reler, nunca recuperar automaticamente, e a
divergência é declarada; a saída fechada do heartbeat futuro é corrigir o relógio e reler, ou
decisão expressa registrada da pessoa nomeando a trava/linha — sem uma das duas, a pendência fica
nomeada e visível, nunca recuperação por idade presumida nem espera sem saída declarada. Quem
executa o efeito depois de soltar a trava renova o heartbeat da linha adquirindo a trava por
instantes a cada no máximo 2 minutos, ou declara antes de soltar um prazo fechado de efeito longo
(padrão: reivindicado em + 30 minutos; prazo maior só o registrado na ficha/CONFIG da frente) — sem
renovação e sem prazo declarado, vale o padrão de 30 minutos. Linha em `EXECUTANDO` encontrada **sem
trava** não fica órfã para sempre: heartbeat com menos de 5 minutos, esperar e reler; entre 5 e 15,
janela de espera relendo a cada minuto; heartbeat vencido há mais de 15 minutos **e** prazo vencido,
a recuperação roda mesmo sem trava órfã — adquirir a trava (conferindo reserva de recuperação antes
e depois de criar, como na reivindicação normal), reler a linha, conferir a superfície real e
transicionar com versão +1 (efeito presente `CONFIRMADO` com evidência, ausente `PENDENTE`, não deu
para saber `INCERTO`), nunca executar de novo a partir da recuperação. Prazo ainda não vencido com
heartbeat velho: esperar até o prazo, porque o executor pode estar numa chamada longa declarada.
Linha legada sem heartbeat/prazo legível: idade pelo mtime do arquivo do outbox, mesmas janelas de
5/15 minutos e duas leituras separadas por pelo menos 2 minutos inalteradas antes de recuperar. Nome
da trava de recuperação, sanitizado e único:
`outbox.lock.recuperacao-<AAAAMMDDTHHMMSS>-<executor-sanitizado>-<sufixo>/`, onde a data/hora é a do
fuso aprovado (sem fuso governante, relógio local declarado), executor-sanitizado é o executor em
Unicode NFC, minúsculas, sem acentos, qualquer sequência fora de `[a-z0-9]` virando um `-`, pontas
aparadas, cortado em 32 caracteres com hífen final do corte removido, vazio virando `executor`, e
sufixo são exatamente os 8 primeiros hex do sha256 de chave+executor+data/hora; o nome é reservado
por criação exclusiva do diretório (mkdir que falha se já existir, inclusive só diferindo na caixa):
nome ocupado acrescenta `-2`, `-3` na ordem, cada tentativa uma criação exclusiva nova — nunca
conferir nome livre e depois renomear (corrida nome livre→renomear), nunca renomear sobre diretório
existente; reservado o nome, `outbox.lock/` é renomeado para dentro dele como `trava/`, o dono fica
em `outbox.lock.recuperacao-.../trava/dono.txt`, restaurar é renomear `trava/` de volta e remover a
reserva vazia, e remover a trava recuperada é remover a reserva inteira. `outbox.lock/` existente
como symlink, arquivo comum ou FIFO não é trava: é pendência nomeada, nunca seguido, removido nem
escrito através; `dono.txt` symlink dentro da trava é dono ilegível, nunca seguido. Formato fechado
do `dono.txt` (trava e reserva, o mesmo): exatamente sete linhas na ordem acima, sem linha extra,
faltante ou duplicada (divergiu = dono ilegível); `chave=` é o sha256 hex de 64 caracteres,
`versao_esperada=` é inteiro decimal sem sinal (0 só na reserva provisória antes de identificar a
linha, o zero nomeado de antes da v1; linha identificada é 1 ou mais), `token=` é hex de 32
caracteres gerado na aquisição, `prazo=` é ISO 8601 no mesmo formato das outras datas (padrão:
`criado_em=` + 30 minutos; maior só o registrado na ficha/CONFIG da frente), e `executor=` escapa,
nesta ordem, barra invertida como `\\`, quebra de linha como `\n`, retorno como `\r` e `=` como `\=`
— quebra de linha ou `=` cru nunca entra no valor, a leitura desfaz o escape e rejeita escape
desconhecido. Renovar heartbeat reescreve só a linha `heartbeat=`, com as outras seis byte a byte
iguais (a versão esperada e o `prazo=` nunca mudam na renovação) e o token conferido antes de
escrever; soltar a trava exige o mesmo token e a identidade do diretório da aquisição. Corte do nome
de recuperação fechado: colisão acrescenta `-2`, `-3` depois do sufixo de 8 hex, sem recortar
executor nem sufixo. Transição gravada preserva symlink e hardlink do outbox: symlink grava no alvo
(temporário na pasta do alvo, rename sobre o alvo, link intacto); hardlink grava no mesmo inode a
partir do temporário conferido, com fsync, nunca rename sobre o link — nesse ramo a troca não é
rename atômico, limite declarado.

Efeito que cai numa exceção permanente aprovada não entra aqui sem
decisão expressa da pessoa — exceções aprovadas:
{{EXCECOES_APROVADAS}}. Adicionais: {{EXCECOES_ADICIONAIS}}. Pastas
protegidas: {{PASTAS_PROTEGIDAS}}. O mesmo texto em todos os arquivos
governantes, sem remissão no lugar do texto. O outbox impede
duplicar; ele não autoriza.

| Chave única (sha256) | Frente | Ação | Alvo | Estado | Executor | Versão | Evidência (link/recibo/leitura) | Criado em | Reivindicado em | Heartbeat | Prazo | Confirmado em |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (exemplo fictício) 9f2c…(64 hex) | atendimento | responder comentário | perfil do estúdio | CONFIRMADO | agente-exemplo/chat-exemplo | 3 | link da resposta lido de volta | 2026-01-10T21:00:00-03:00 America/Sao_Paulo | 2026-01-10T21:00:10-03:00 America/Sao_Paulo | 2026-01-10T21:01:00-03:00 America/Sao_Paulo | 2026-01-10T21:30:10-03:00 America/Sao_Paulo | 2026-01-10T21:02:00-03:00 America/Sao_Paulo |

Estados possíveis (tokens técnicos do protocolo, iguais em qualquer
idioma da instalação): `PENDENTE` (registrado, ainda não executado) ·
`EXECUTANDO` (reivindicado por um executor, com executor e versão na
linha) · `CONFIRMADO` (evidência lida de volta) · `INCERTO` (não se
sabe se aconteceu; decisão da pessoa).
