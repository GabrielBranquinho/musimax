#!/usr/bin/env python3
"""Coleta mecânica do MusiMax — script na frente do agente.

PT: confere, sem julgamento, se os itens de superficies.json mudaram desde
a linha de base confirmada. Arquivo local: sha256 do conteúdo. URL pública
(http/https, sem credencial embutida, sem token/segredo na query, host
público): baixa o corpo sem login e assina status HTTP de sucesso +
tamanho lido + sha256 do corpo + URL final mascarada após
redirecionamentos validados + truncado sim/não (assinatura gravada
com tokens neutros status=/size=/sha256=/final_url=/truncated=yes|no).

EN: mechanically checks whether the items in superficies.json changed
since the confirmed baseline. Local file: content sha256. Public URL
(http/https, no embedded credential, no token/secret in the query,
public host): fetches the body with no login and signs success HTTP
status + bytes read + body sha256 + masked final URL after validated
redirects + truncated yes/no.

IDIOMA E EXCEÇÕES TÉCNICAS (critério único, o mesmo no cabeçalho do prompt de instalação, nos arquivos do passo 1 e no auditor): a prosa instalada vai no idioma aprovado (A3/B4; corrigir o idioma traduz fielmente templates/docs, que estão em português); as exceções técnicas nomeadas ficam exatamente como escritas em qualquer idioma, nunca traduzidas nem apagadas, item a item: SOUL.md, IDENTITY.md, MEMORY.md, AGENTS.md, ESTADO-FRENTE.md, OUTBOX.md, INDICE-ESTADO.md, metodo-operacional.md, agente-de-especificacao.md, como-funciona-junto.md, instalacao-e-primeira-semana.md, evidencias.md, musimax-estado/, INDICE.md, frentes/<slug>/ESTADO.md, metodo/, coerencia/ROTEIRO.md, auditorias/, evidencias/, outbox.md, superficies.json, scripts/coleta_estado.py, scripts/coleta-config.json, estado-coleta.json, estado-coleta.json.pendente.json, estado-coleta.json.lock/, coleta-disparos.log, INVENTARIO.md, automacoes/<slug>/CONFIG.md, outbox.lock/, outbox.lock.recuperacao-<AAAAMMDDTHHMMSS>-<executor-sanitizado>-<sufixo>/, musimax-metodo/, musimax-auditorias/, musimax-evidencias/, musimax-dados-aprovados.md, backup-antes-do-musimax-AAAA-MM-DD/, rotina-monitoramento.md, coerencia/rotina-auditoria-mensal.md, evidencias-teste/arquivo-teste-executor.md, dono.txt, frente-<n>, instalacao-musimax, automacao-<posição>, "arquivos", "urls", musimax-monitoramento-diario, musimax-auditoria-coerencia-mensal, musimax-coleta-diaria, musimax-automacao-<slug>, musimax-vigia-<slug>, trabalho, formacao, objetivos, projetos, como-aprende, estudos, financas, familia-saude-valores, equipamentos, conteudo-publico, automacoes, superficies, base, raiz_estado, log, fuso, --superficies, --base, --raiz-estado, --log, --fuso, --config, --confirmar-base, --restabelecer, --proprio, SEM_NOVIDADE, NOVIDADE, FALHA, BASE_CONFIRMADA, BASE_RESTABELECIDA, reason=, item=, detail=, tz=, mode=, exit=, output=, file:, url: e os valores do script para esse campo, mais os valores neutros de mode=/reason= enumerados na docstring do script e o campo token= do dono.txt (exceção técnica declarada, fora da contagem de tokens; glosa traduzível, fora dos tokens), PENDENTE, EXECUTANDO, CONFIRMADO, INCERTO, acao, alvo, conteudo_sha256, discriminador, frente, "não informado", .corrompido-<data>, unico, "atual", "removidos", chave, versao_esperada, criado_em, heartbeat, executor, pid=, start=, heartbeat= — mais os nomes de placeholder entre chaves duplas, a docstring bilíngue do script e os comentários e as docstrings internas em português do script copiado verbatim (scripts/coleta_estado.py não se traduz na instalação em outro idioma: traduzir o código quebraria a cópia conferida e monitorada por hash; a exceção cobre só comentários e docstrings internas, nunca saída, log nem nome de campo, que seguem os tokens neutros desta lista). Fora dessa lista, do dado citado da pessoa e de nome próprio/URL, português restante em instalação em outro idioma é defeito que o auditor aponta; os estados do outbox e o valor literal "não informado" da chave fuso são glossados uma vez, no idioma aprovado, onde aparecerem primeiro. Sem A aprovado ("só B", "só B1–B8" ou B/C sem A), este arquivo não é instalado nem copiado: o único arquivo escrevível desse ramo é ~/workspace/musimax-dados-aprovados.md, e nenhum template, mecanismo, exceção, tabela ou fusão entra. 

Protocolo de saída (tokens neutros, iguais em qualquer idioma da
instalação — a decisão é pelo CÓDIGO, nunca pelo texto; nenhuma
mensagem de saída/log em português fora da lista de exceções: o
detalhe é reason=<código neutro> e, quando há item/valor, item=/detail=
com texto JSON entre aspas numa linha só, escapando espaço, aspas e
quebra de linha do caminho/item — dado citado da pessoa pode ir nesse
campo, mascarado se for credencial/token):
- código 0, "SEM_NOVIDADE": conferiu e nada mudou contra a base.
- código 0, "BASE_CONFIRMADA" / "BASE_RESTABELECIDA": a base foi
  gravada pelo modo de confirmação/restabelecimento (abaixo).
- código 2, uma linha "NOVIDADE reason=new_item|changed|removed_item|
  changed_since_pending|external_not_absorbed|own_not_absorbed item=..." ou
  "FALHA `reason=<código>` ..." por item: mudou, é item novo/removido, ou
  a leitura não aconteceu. Falha nunca vira "tudo bem" por omissão.
  Códigos de FALHA (52 enumerados: 51 nomeados +
  unexpected_error): unknown_argument, missing_value,
  repeated_parameter, duplicate_json_key, exclusive_modes,
  restore_requires_own, own_requires_restore, invalid_config,
  unknown_config_key, invalid_config_value, incomplete_destinations,
  coincident_destinations, destination_inside_lock, root_is_lock,
  destination_is_directory, root_missing, missing_timezone,
  invalid_timezone, invalid_surfaces, unknown_surfaces_key,
  missing_surfaces_key, surfaces_not_list, surfaces_bad_item,
  surfaces_duplicate_item, surfaces_empty, invalid_baseline,
  invalid_pending, invalid_state_file, self_referential_item,
  duplicate_resolved_item, unreadable_file, url_not_collected,
  url_scheme, url_embedded_credential, url_sensitive_parameter,
  url_missing_host, url_invalid_port, url_private_host, lock_held,
  lock_stale, lock_owner_unwritable, pending_write_failed, baseline_write_failed,
  confirm_blocked_by_failure, confirm_no_pending,
  own_item_not_monitored, log_self_referential,
  log_protected_unenumerable, log_write_failed,
  not_regular_file, file_too_large, unexpected_error. Pendente válido tem exatamente as chaves "atual" e
  "removidos" (as duas obrigatórias; faltante ou extra é
  invalid_pending). Chave de item na base: file:<item> / url:<url
  mascarada> (base antiga com arquivo: aparece uma vez como item
  removido+novo e se confirma depois do relatório).
- Nenhum outro código de saída: argumento/config inválido, JSON
  estruturalmente errado, exceção inesperada e falha ao gravar
  base/log também saem como "FALHA reason=..." com código 2, sem
  traceback e sem texto de exceção do sistema operacional (só o tipo
  e o errno, quando houver, em detail=).

A base NUNCA absorve novidade antes do relatório (três modos):
- coleta (padrão, sem flag): só compara. Havendo novidade/falha, grava
  a assinatura atual no arquivo pendente (<base>.pendente.json, ao lado
  da base) e sai código 2 SEM tocar a base — se o agente cair antes de
  reportar, a próxima coleta repete a novidade, não cala.
- --confirmar-base: depois de reportar, o agente roda este modo; ele
  recoleta e só promove a base se a assinatura atual ainda for igual
  à pendente e não houver falha. Mudou de novo no meio: código 2,
  pendente atualizado, base intacta. Falha ao gravar o pendente
  na confirmação ou no restabelecimento nunca é engolida: sai
  FALHA reason=pending_write_failed na saída, junto do resto.
  Sucesso: "BASE_CONFIRMADA" 0.
  Sem arquivo pendente, retorno fechado: sem novidade nem falha,
  "SEM_NOVIDADE" código 0, base intacta e nada confirmado (confirmar
  de novo é idempotente, não é BASE_CONFIRMADA); com novidade,
  "FALHA reason=confirm_no_pending" código 2 — rode a coleta, reporte
  e só então confirme.
- --restabelecer `--proprio '<item>'` [`--proprio '<item>'` ...]: quem escreveu
  num arquivo monitorado restabelece SÓ os itens que declara ter
  escrito (o item exatamente como está em "arquivos" ou em
  "urls" — URL própria também restabelece pelo --proprio).
  Mudança
  externa em qualquer outro item continua NOVIDADE código 2 e NÃO é
  absorvida. Sucesso só com itens próprios: "BASE_RESTABELECIDA" 0.
  Sucesso sem problema nem novidade externa apaga o arquivo pendente
  antigo, se existir — pendente de relatório já absorvido não sobra
  para uma confirmação posterior. Limite declarado: dentro de um item
  declarado próprio, o script não
  distingue byte do agente de byte externo simultâneo — por isso o
  restabelecimento é imediato após a escrita e a leitura de volta.

Destinos configuráveis por parâmetro/config (nunca presos ao padrão):
--superficies, --base, --raiz-estado, --log, --fuso <IANA ou o literal "não informado">, ou
--config <coleta-config.json> com as chaves superficies/base/
raiz_estado/log/fuso (parâmetro vence config). Parâmetro repetido é
"FALHA reason=repeated_parameter" código 2 — única exceção --proprio,
que acumula itens (item repetido conta uma vez); flag repetida
também é FALHA. Chave JSON duplicada em config/superficies/base/
pendente é "FALHA reason=duplicate_json_key", nunca o último valor em
silêncio — regra do log, uma só: duplicada na config ou em
superficies.json, nenhuma linha de log é escrita (caso 5 dos cinco
casos sem linha abaixo); duplicada na base ou no pendente, a linha
de log é escrita normalmente com essa FALHA e base/pendente ficam
intactos, salvo se outro dos cinco casos se aplicar. Valor também pode ir na forma `--parâmetro=<valor>` (um
argumento só, aceita valor começando com --); na forma com espaço,
valor que começa com -- é aceito (ex.: --proprio '--algo' e
`--proprio '--confirmar-base=<valor>'`), e só token EXATAMENTE igual a
parâmetro/flag conhecido (--fuso, --confirmar-base e os demais nomes
reservados, sem "=valor") conta como valor ausente
(reason=missing_value) nessa forma. Comando literal aprovado:
cada valor substituído é UM argumento — em shell POSIX, aspas
simples em volta de cada valor, com cada aspas simples interna
trocada por '\'' (espaço, aspas duplas, $, ;, &, |, <, >, crase e
quebra de linha dentro das aspas simples são literais, sem expansão
nem comando novo; o mesmo vale para `--proprio '<item>'` e para
--fuso 'não informado'); executor sem shell POSIX recebe a lista de
argumentos (argv) ou o --config, nunca o texto colado sem aspas. Valor começando
com -- na forma com espaço (--proprio '--algo') é aceito pelo parser; só token
exatamente igual a parâmetro/flag conhecido (--fuso, --confirmar-base e os
demais nomes reservados) conta como valor ausente nessa forma e usa a forma
`--proprio='<item>'`, que aceita qualquer valor não vazio, inclusive espaços nas
pontas e quebra de linha. A instalação CRIA o
coleta-config.json aprovado e o comando exato aprovado usa caminhos
ABSOLUTOS. Regra de caminho relativo, fechada: valor relativo na
config resolve contra a pasta REAL do arquivo de config (symlink de arquivo ou de pasta resolvido, nunca a pasta do link); parâmetro
relativo resolve contra a pasta de trabalho do executor (por isso o
comando aprovado é absoluto); caminho relativo em "arquivos" resolve
contra --raiz-estado. Corrigir no bloco qualquer destino — script,
superficies, base, raiz_estado, log, fuso, config, pasta de
evidências, raiz — muda o
parâmetro/config correspondente em comando, agendamento, índice,
regras e docs, e a propagação se testa executando no destino novo.

Log de todo disparo: com --log ou log na config, TODO disparo
acrescenta uma linha ao log (data/hora no --fuso aprovado — ou, no ramo
sem fuso governante, leitura do relógio local sem deslocamento rotulada
tz=not-informed —, mode=collect|confirm|restore (modos exclusivos juntos: mode=invalid, nunca confirm), exit= e output= com a
saída integral mascarada e escapada numa linha só), inclusive código 0, erro de
argumento e erro de config — o destino do log é extraído dos
argumentos/config mesmo quando outro argumento é inválido, e a pasta
do log é criada se não existir. Enumeração única e completa dos
cinco casos sem linha de log, a mesma em todo lugar que os cita:
(1) nenhum destino de log dado nem extraível (sem --log e config
ausente/ilegível sem log); (2) --log sem valor (nunca cai para o
log da config); (3) log em destino sem permissão de escrita ou não
regular (log_write_failed); (4) log em destino protegido
(log_self_referential); (5) lista de protegidos não enumerável por
completo — superficies ilegível, destino de
base/superficies/raiz não extraível (sem
--superficies/--base/--raiz-estado, item relativo sem raiz, ou
config incompleta sem base/superficies/raiz) ou ambiguidade de
invocação
(parâmetro/flag repetido, chave duplicada na config, argumento
desconhecido, valor ausente) — (log_protected_unenumerable); nos
casos (4) e (5) o protegido fica intacto e nenhuma linha é escrita
em lugar nenhum; em todos os cinco, a saída é
"FALHA ..." código 2 (a falha acorda o agente; silêncio falso
nunca) e é ela a evidência. O destino do log é validado contra os
protegidos ANTES de qualquer efeito (trava, pendente ou base):
log protegido ou protegidos não enumeráveis abortam a rodada
antes de executar, sem gravar pendente nem base. Fuso ausente ou inválido (qualquer valor
que não seja IANA válido nem o literal "não informado") também é FALHA
código 2, com a linha de log carimbada sem deslocamento, rotulada
tz=missing ou com o fuso inválido nomeado em tz=, com todo
caractere fora de [A-Za-z0-9_+./-] escapado em %XX (o delimitador
= do formato de log nunca aparece cru dentro do rótulo, nem
espaço, aspas ou quebra de linha) — nunca em UTC inventado.
Exceção nomeada, ramo sem-tzdata: fuso com forma IANA válida num
sistema sem base de fusos local (ZoneInfo sem tzdata — comum em
Windows sem o pacote tzdata) NÃO é FALHA permanente: coleta, base e
log funcionam, o carimbo sai pela leitura do relógio local sem
deslocamento, rotulado tz=<fuso>-no-tzdata, e a pendência de
instalar tzdata/corrigir o ambiente fica declarada nesse rótulo. Com
tzdata presente e o nome ausente dela, continua FALHA de fuso
inválido; sem tzdata, nome sem forma IANA também é FALHA.
Limite explícito do ramo: sem a base local não dá para
distinguir nome inventado com forma IANA (ex.: Foo/Bar)
de nome válido — ele entra no ramo rotulado -no-tzdata,
que é pendência declarada, nunca validação do nome; com
tzdata instalada, nome inventado volta a ser FALHA. Forma IANA
sem barra também vale sem tzdata, só para os nomes de um segmento da
base tz: CET, CST6CDT, EET, EST, EST5EDT, Factory, GMT, GMT+0, GMT-0,
GMT0, Greenwich, HST, MET, MST, MST7MDT, PST8PDT, UCT, UTC, Universal,
WET, Zulu (nome de um segmento fora dessa lista, sem tzdata, é FALHA
reason=invalid_timezone). O
literal "não informado" não é falha: é o ramo fechado sem fuso
governante (B3 não legível e sem resposta, B3 não aprovado, ou fuso
respondido não-IANA citado como pendente na instalação); com ele a
coleta, a confirmação e o restabelecimento da base funcionam
normalmente, e só as rotinas agendadas ficam pendentes de fuso.

Concorrência: a trava é o diretório <base>.lock/ ao lado da base
(criação atômica, dono.txt com pid/modo/data-hora). Disparo que
encontra a trava sai FALHA código 2 sem tocar base/pendente — nunca
duas coletas gravando ao mesmo tempo. Trava com mais de 15 minutos sem heartbeat fresco é
declarada obsoleta na FALHA, mas NÃO é roubada pelo script: quem
recupera é o agente, conferindo se há coleta viva. Perda de posse detectada pelo
heartbeat (token/identidade divergentes) é reconferida
imediatamente antes de cada escrita de pendente/base e de
cada remoção de pendente, em todo modo (coleta,
confirmação e restabelecimento): posse perdida, nenhuma
escrita nem remoção sai. A trava nasce como pasta
temporária única no pai fixado, com o dono criado dentro
do diretório fixado, e só então é renomeada sem
substituir para o nome da trava; dono é criado, renovado
e removido só por dir_fd fixado na aquisição (pasta pai e
diretório da trava fixados, identidade conferida na
aquisição e em cada uso): identidade divergente na
aquisição ou depois é falha declarada sem efeito na
trava vítima — nunca escreve nem remove dono/trava
alheia pelo caminho trocado. Limite dir_fd/Windows
declarado: dir_fd fixado é mecanismo POSIX (Linux/macOS);
o Python no Windows não suporta dir_fd, então lá o script
sai FALHA declarada (unexpected_error com detail
dir_fd_unsupported_platform) sem prometer trava nem
escrita atômica — promessa igual ao mecanismo; a prova de
caixa, que não usa dir_fd, roda igual nos três sistemas. Janela de queda nomeada:
morto antes do rename, sobra a pasta temporária
.lock.tmp-* com o dono ao lado da base, sem limpeza
automática prometida.
A idade é
pelo mtime mais recente entre o diretório da trava e o
dono.txt (heartbeat renova o dono a cada 30 s): coleta longa
de até 900 s com dono fresco nunca parece obsoleta só pelo
mtime do diretório. Trava sem
dono/heartbeat legível (caiu entre criar o diretório e gravar o dono)
segue o mesmo critério do outbox, mtime+espera: idade pelo mtime mais
recente entre a trava e qualquer arquivo dentro dela, mtime no futuro
é trava viva; menos de 5 minutos espera, 5–15 é janela de espera
relendo a cada minuto, e só com mais de 15 minutos e duas leituras
separadas por pelo menos 2 minutos com mtime/conteúdo inalterados o
agente recupera — dono/heartbeat fresco ou mtime mudado depois da
renomeação significa trava viva: não recuperar, restaurar se o lugar
estiver livre ou registrar a evidência e esperar a vigente. Gravação de
base/pendente usa arquivo temporário único na mesma pasta + rename
atômico, nunca um .tmp fixo compartilhado. O dono.txt inicial da
trava é criado com exclusividade (O_EXCL|O_NOFOLLOW) dentro do
diretório recém-criado: dono.txt já presente ali é plantado/corrida,
nunca truncado nem escrito através — a aquisição falha declarada e
o token só existe depois de o dono.txt existir; renovar/soltar
conferem token e identidade do diretório e do dono.txt antes de
cada escrita/remoção.

Credencial/token nunca em texto puro: URL com usuário:senha@, com
parâmetro sensível na query ou no fragmento, ou com token/segredo no
caminho (path) — segmento forte (token, secret, password, credential,
session, jwt, bearer, auth, authorization, oauth, api_key, access_token e compostos) seguido do
valor (/token/<valor>), nome=valor ou nome:valor num segmento, ou
valor em formato JWT — é rejeitada como FALHA sem baixar nada, em
cada redirecionamento também; qualquer nome cujo
segmento (separado por não-alfanumérico ou camelCase, decodificado)
seja token, secret, password, passwd, pwd, auth, authorization,
credential, session, cookie, key, sig, signature, jwt, bearer, otp,
code ou private, ou composto como api_key/access_token/client_secret
(query/fragmento; no caminho valem os nomes fortes acima — auth,
authorization e oauth incluídos: /auth/<valor> e /oauth/<valor> são
rejeitados e mascarados como token, mesmo que uma página pública
/auth/login também caia na regra; /code/<id> não é token; em texto,
Authorization de qualquer esquema (Digest/Hawk/AWS4/Basic/
Bearer/Token, com parâmetros nome=valor) mascara a linha inteira
depois de "Authorization:", cabeçalho da família de credencial
(Proxy-Authorization, Proxy-Authenticate, WWW-Authenticate,
Cookie, Set-Cookie, X-Api-Key, authenticate/authentication e
afins) idem, "password:"/"password=" e equivalentes mascaram a
frase inteira até o fim da linha, nunca só a primeira palavra,
forma JSON/aspas ({"password": ...}, {"Authorization": ...},
'password': ..., chave com espaço dentro das aspas) idem, nome
em qualquer encoding decodificado em camadas antes de conferir
(percent simples/duplo, escape JSON unicode no nome, entidade
HTML, unicode com acento como o nome espanhol, largura total)
e mascarado com a frase, separador percent em camadas idem,
passphrase/pass/passcode/secretkey e equivalentes em URL e
texto, access_token=/secret= mascarando a frase inteira, Basic
curto e Basic usuário:senha minúsculo solto mascarados, e
continuação de cabeçalho dobrado (linha seguinte indentada)
mascarada inteira, valor na primeira linha não vazia seguinte sem
indentação (linhas em branco entre não quebram; limite
explícito: só essa linha, as seguintes não) quando a
linha da credencial termina no separador sem valor,
nome sem aspas com entidade HTML numérica/nomeada em texto e
em pares de URL (query/fragmento/caminho, o & e o ; da
entidade não quebram o par), separador nomeado &colon;/
&equals;, escape \x3a/\x3d e dois-pontos/igual de largura
total, XML <password>valor</password> e equivalentes
(senha/api_key/Authorization e afins, namespace incluído:
<ns:password>, atributo sensível em tag comum e
ns:password=), homóglifo maiúsculo/minúsculo
(cirílico/grego, normalizado antes da conferência em
texto, URL e arquivo) e leetspeak no nome (p4ssword,
passw0rd, pa55word, s3cret) e arquivo password-<segredo>,
password.<segredo> e secret.<segredo> por composição
invertida: prefixo sensível seguido de qualquer separador
não-alfanumérico (não só -_.+~ =:) mascara tudo depois do
primeiro separador em todo componente do caminho e da URL,
preservando só a extensão final conhecida da lista sem
valor (password.txt sem valor fica; password.txt.<segredo>,
segredo curto como extensão final e extensão desconhecida
mascaram), espaço em texto solto vale igual a chave
(password <frase> e secret.txt <frase> mascaram a frase
inteira, sobremáscara de caminho/prosa declarada:
password-policy.txt vira password-***.txt e a identidade
fica pelo hash), nome sensível com mais de 80 caracteres
mascara igual, XML com dois-pontos em qualquer posição da
tag/atributo mascara, tabela de homóglifos completa para a
família (Σ e demais gregos/cirílicos que imitam letra
latina normalizados antes da conferência), mascarado em
saída/log e na
chave file: da
base/pendente com sufixo de hash do item — identidade e
duplicado preservados, segredo nunca gravado;
author/monkey/passaporte preservados, porque o segmento
inteiro não é sensível. Limite declarado: segredo opaco sem
nome sensível reconhecível (nem entidade/XML/homóglifo/
leetspeak), valor repartido por mais linhas além da seguinte
ao separador vazio e nome inventado fora da família não são
distinguíveis de dado público e não são mascarados)
— é rejeitada como FALHA sem baixar nada, e o valor nunca é gravado
em base, pendente, log nem saída: saída, log, chave da base e URL
final são mascarados antes de qualquer gravação, inclusive o valor
depois de nome forte no caminho. O agente também
nunca grava URL assim em superficies.json/roteiro/ficha: rejeita e
mascara antes de gravar (regra nos arquivos governantes).

Validação de entrada (tudo que não passa é FALHA código 2):
- superficies.json: objeto JSON com exatamente "arquivos" e "urls",
  cada uma lista de textos não vazios, sem duplicados e com ao menos
  um item no total. Vazio, incompleto ou outro formato é FALHA código
  2, nunca silêncio, sem gravar base nova. Limite fechado de itens:
  arquivos+urls até 10.000; acima, FALHA reason=invalid_surfaces
  detail="too_many_items" sem coletar nenhum item — e o limite
  vale ANTES de enumerar os protegidos do log (acima dele, a
  enumeração é fail-closed sem linha, sem lista enorme).
  Prova de distinção de caixa lê a pasta pai por scandir
  limitado (5.000 entradas e prazo interno curto; acima
  disso, sem prova, fail-closed) — pasta pai enorme não
  vira lista enorme nem espera sem limite. Duplicado
  resolvido é conferido em tempo linear por
  identidade (dev+inode) e caminho real em tabela hash, caixa
  só nos representantes de mesmo casefold, nunca par a par.
  URL: prazo de 60 segundos desde o início dela e o total
  restante valem em cada abertura e em cada salto de
  redirecionamento — o timeout de cada operação é o menor
  dos dois, recalculado por salto; servidor lento no
  redirecionamento é FALHA de prazo, nunca espera nova por
  salto nem soma de timeouts além do prazo. Prazo total
  fechado de 900 segundos desde o DISPARO do
  processo (main), cobrindo resolução de destinos, enumeração
  dos protegidos do log, trava, leitura de base/pendente,
  duplicado, assinatura de arquivo, DNS/open/leitura de URL e
  as escritas de pendente/base; cada URL no máximo 60 segundos desde o seu início e
  nunca além do prazo total; vencido, item restante é FALHA
  declarada detail="collection_deadline" sem coletar — coleta
  enorme sempre termina, nunca pendura.
- config/destinos: superficies, base, raiz_estado, log e fuso são
  obrigatórios e explícitos. Sem --config, os cinco parâmetros são
  obrigatórios. Com --config, a config tem de trazer as cinco chaves
  ela mesma: config vazia/incompleta é FALHA código 2 MESMO que
  parâmetros completassem os destinos (parâmetro só vence o valor de
  chave presente na config completa, nunca completa config
  incompleta). Destino ausente, destinos de
  arquivo coincidentes ou raiz inexistente são FALHA código 2. Os
  destinos derivados da base — pendente (<base>.pendente.json), trava
  (<base>.lock/) e dono.txt dentro dela — também são destinos: precisam
  ser distintos de superficies/base/log/config e não conter nenhum
  deles; log, superficies ou config dentro da trava é FALHA. Toda
  comparação de destino é pelo caminho real resolvido (realpath):
  symlink, .., pasta pai symlinkada ou grafia diferente que resolve
  para o mesmo arquivo/pasta conta como o mesmo destino — destinos
  coincidentes por symlink, log symlink para base/pendente/trava e
  raiz symlink para a trava são FALHA, nunca escrita pelo apelido.
  Arquivo monitorado que resolve (realpath, symlink incluído) para
  base, pendente, log, trava ou dono.txt dentro dela — ou que é o
  mesmo arquivo que qualquer derivado (pendente, base, log, trava,
  dono.txt) por hardlink (mesmo dev+inode), symlink ou caixa — é
  autorreferência e sai FALHA código 2 nomeando o item; dois itens que resolvem para o
  mesmo arquivo real, symlink/hardlink incluídos, são duplicado
  FALHA — base, pendente, log, trava e dono.txt nunca entram em
  "arquivos" (mudam a cada
  disparo e gerariam novidade perpétua); superficies.json, a config e
  o próprio script podem ser monitorados. Nenhum
  destino padrão silencioso, nenhum log omitido por omissão, nenhum
  fuso local presumido: fuso ausente/inválido é FALHA com carimbo sem
  deslocamento (nunca UTC inventado); o literal "não informado" é
  valor explícito válido desse ramo e coleta normalmente.
- identidade de destino/item é pelo arquivo, não pela grafia:
  symlink, hardlink, .., pasta pai symlinkada e grafia que só
  difere na caixa contam como o mesmo arquivo por fail-closed em
  qualquer sistema ou pasta (macOS, Windows e Linux, inclusive
  mount que não distingue caixa — exFAT/vfat em /media ou /mnt —,
  pasta vazia, pasta só de dígitos/símbolos e raiz), inclusive
  destino ainda inexistente diferindo só na caixa de um protegido.
  A única exceção é prova de que a pasta distingue caixa, e a prova
  roda igual em macOS, Windows e Linux (sem corte por
  sistema: promessa igual ao mecanismo; identidade
  dev+inode não confiável no sistema é sem prova,
  fail-closed) e é estreita: entrada existente DENTRO da pasta que contém o nome
  cuja grafia trocada é involução ASCII de mesmo comprimento e
  mesmo casefold (só letras ASCII trocam; straße com ß, ligatura ﬀ,
  İ, ı, K e qualquer nome não-ASCII NÃO provam nada, porque a troca
  deles não é a distinção A/a) e cujo lstat (dev+inode, sem seguir
  symlink — symlink quebrado Link.md não prova) difere do lstat da
  grafia trocada ou a grafia trocada não existe; ou os dois arquivos
  existindo como inodes distintos — aí são arquivos distintos. A
  contenção na trava usa a prova da pasta pai do componente que
  difere só na caixa, para irmã legítima em pasta que distingue não
  virar falso positivo por a trava estar vazia/inexistente.
  Sem prova (pasta vazia, sem entrada ASCII que prove,
  indeterminável), diferir só na caixa é o mesmo destino: falso
  positivo vira pendência/FALHA declarada, falso negativo
  corromperia protegido. Log que resolve
  para superficies, config, qualquer arquivo monitorado, base,
  pendente, trava/dono ou o próprio script NUNCA recebe a linha —
  e nenhum destino de escrita (superficies, base, pendente, trava,
  dono, log, config) pode ser o próprio script, por caminho,
  symlink, hardlink ou caixa: base apontando para o script é
  FALHA coincident_destinations, nunca destruição do script pela
  gravação da base; o script só pode ser MONITORADO (leitura).
  Fail-closed do log: se a lista de protegidos não puder ser
  enumerada por completo (superficies ilegível, JSON quebrado,
  FIFO, acima do limite, "arquivos" não-lista ou item não-texto,
  destino de base/superficies/raiz não extraível (sem
  --superficies/--base/--raiz-estado, item relativo sem raiz, ou
  config incompleta sem base/superficies/raiz)), NENHUMA linha de log é escrita nessa
  rodada — sai FALHA reason=log_protected_unenumerable código 2
  e a saída é a evidência. Enumerar o protegido falhou = não
  escrever, nunca escrever sem conferir. Ambiguidade de
  invocação é o mesmo fail-closed: parâmetro repetido qualquer
  (única exceção --proprio, que acumula), flag repetida, chave
  JSON duplicada qualquer na config, argumento desconhecido ou
  valor ausente tornam a enumeração impossível (a segunda
  ocorrência poderia apontar para um protegido que a primeira
  não mostra) — nenhuma linha é escrita em destino nenhum, nem
  na primeira ocorrência de --log/config, e a saída traz
  FALHA reason=log_protected_unenumerable junto da falha
  original (repeated_parameter, duplicate_json_key,
  unknown_argument ou missing_value). --log sem valor é valor
  ausente: nunca cai para o log da config nem escreve linha.
  Log em destino protegido nunca recebe a linha, nem quando outro
  argumento é inválido e é essa FALHA que seria logada: sai FALHA
  reason=log_self_referential código 2 e o destino protegido fica
  intacto. E a conferência log × protegidos (monitorados
  incluídos) acontece antes de qualquer efeito: com destinos
  resolvidos, log protegido ou protegidos não enumeráveis abortam
  antes de executar — nenhum pendente/base é gravado nessa rodada.
  Gravação de base/pendente não
  quebra symlink (grava o alvo, inclusive pendurado, e o link
  fica) nem hardlink (conteúdo novo no mesmo inode; nesse ramo a
  troca é escrita no lugar a partir do temporário conferido, não
  rename atômico — limite declarado). O alvo do symlink é
  conferido contra os destinos aprovados/protegidos conhecidos do
  script (superficies, config, log, o outro derivado, trava e
  dono.txt, o próprio script) e contra contenção na trava: alvo
  protegido ou dentro da trava é FALHA sem escrever; pasta
  protegida declarada pela pessoa é regra do agente nos arquivos
  governantes, que o script não conhece. No log, a identidade
  (dev+inode) do fd aberto é conferida contra a identidade de
  todos os protegidos antes de escrever: hardlink plantado na
  corrida conferência→open (inclusive alvo de symlink pendurado
  que vira hardlink de protegido) é FALHA sem nenhuma linha no
  protegido. Pasta pai inexistente só é criada componente a componente
  por dir_fd DEPOIS de fixar e conferir cada ancestral
  existente contra os proibidos — makedirs nunca cria pasta
  dentro da trava nem de destino proibido, no log, na
  gravação atômica e na aquisição da trava. Contenção do log
  e da gravação de base/pendente é pela IDENTIDADE do pai
  fixado por fd (dir_fd), não pelo caminho:
  pai symlink para a trava/pasta protegida, pai renomeado para
  dentro da trava depois da fixação e alvo ainda inexistente
  dentro dela são FALHA sem criar nada; temporário e rename
  acontecem dentro do pai fixado, nenhum passo reabre por
  caminho. Todo open de pasta é O_NONBLOCK + fstat de
  diretório: pai FIFO nunca pendura. A linha do log é escrita
  até completar (escrita curta continua; write 0 é FALHA
  declarada) com fsync do arquivo e da pasta; arquivo de log
  criado pela rodada nunca é apagado em caminho de erro
  (apagar poderia levar linha alheia ou a própria já
  durável) — vazio criado fica, com fsync da pasta. Limite
  declarado: escrita parcial do sistema pode intercalar com
  linha de outro processo — fsync é durabilidade, não
  atomicidade da linha. Janela residual declarada, promessa
  igual ao mecanismo: identidade/contenção são reconferidas
  no último instante antes de truncar/escrever/trocar e o
  temporário é conferido pelo fd (chmod/chown/xattr pelo fd,
  troca por link/exchange atômico onde o sistema oferece —
  janela de queda do processo nomeada: morto depois do
  exchange e antes de apagar o temporário, sobra
  .coleta-*.tmp com o conteúdo antigo ao lado do alvo
  novo, sem limpeza automática prometida —,
  identidade do alvo conferida depois); adversário com
  escrita na pasta pai pode renomear o pai ou trocar nome na
  janela final em sistema sem troca atômica — aí a rodada
  falha declarada na conferência seguinte, sem promessa de
  impossibilidade absoluta. Sem /proc (não-Linux), pai cuja
  identidade não confere com o caminho conhecido é
  fail-closed: nada é criado nem escrito. Remoção do pendente que falha nunca é
  engolida atrás de SEM_NOVIDADE: sai FALHA declarada. Trava com
  mtime/heartbeat no futuro é trava viva por divergência de
  relógio, nunca obsoleta automática: a saída fechada é esperar
  e reler, corrigir o relógio ou decisão expressa registrada
  da pessoa — o script nunca rouba a trava.
- arquivo não regular (FIFO, dispositivo, socket, diretório) em
  destino, monitorado, config, superficies, base, pendente, log
  ou dono.txt nunca bloqueia: toda abertura de caminho conferido
  usa O_NONBLOCK e confere o tipo pelo fstat do fd antes de ler
  ou escrever (abrir FIFO sem O_NONBLOCK penduraria; com ele, o
  fstat reprova e nada é lido/escrito): FALHA
  reason=not_regular_file código 2, inclusive na corrida em que o
  caminho conferido vira FIFO entre a conferência e a abertura. Tamanho declarado: monitorado
  acima de 100.000.000 de bytes e JSON (config/superficies/base/
  pendente) acima de 10.000.000 são FALHA reason=file_too_large
  sem ler inteiro; URL tem prazo total de 60 s além do timeout de
  socket. Coleta longa renova o heartbeat da trava a cada 30 s.
- linha de base/pendente, se existir: objeto JSON texto->texto
  (pendente: {"atual": {...}, "removidos": [...]}). Ilegível ou
  estruturalmente errado: FALHA e o arquivo NÃO é sobrescrito.
- host privado/local rejeitado: localhost, *.localhost, *.local, IP
  privado/loopback/link-local/reservado/multicast/não especificado,
  inclusive resolvido por DNS e em cada redirecionamento. Limite
  declarado: a validação resolve o nome e a abertura da conexão
  resolve de novo — não é garantia contra DNS rebinding com TTL zero
  entre a checagem e a conexão; por isso a coleta é só de URL que a
  pessoa registrou como superfície pública (ver Limites honestos).
- erro HTTP (4xx/5xx), DNS, timeout e esquema não-http são FALHA do
  item, com a base anterior do item preservada.

Custo honesto, sem absoluto: este script sozinho não acorda nem deixa
de acordar agente nenhum. O modo "executor conferido" só existe com o
executor agendado musimax-coleta-diaria definido no método (disparo
no horário aprovado sem acordar o agente, comando exato aprovado,
código 0 não acorda ninguém, código 2 entrega a saída integral ao
agente, teste negativo e positivo com espera/timeout e evidência, ou
log do primeiro disparo agendado promovendo o modo e removendo a
rotina de despertar temporária). Sem esse executor conferido, a
rotina diária acorda o agente no horário, ele roda este script
primeiro e, com código 0, encerra sem mensagem — custo mínimo de um
despertar curto, nunca "zero tokens" absoluto. A frase de parada
aprovada suspende execuções e agendamentos pelo agente (desativa
coleta-diaria/vigia/automações); o script não conhece a frase — se um
disparo já agendado rodar depois dela, a linha fica no log e nenhum
relatório/ação sai dele até a pessoa mandar retomar.

Como usar (instalação): copie para o scripts/ do local de estado
aprovado (padrão ~/workspace/musimax-estado/scripts/coleta_estado.py;
destino corrigido substitui o padrão), crie superficies.json e
coleta-config.json no local aprovado. Ordem canônica da linha de base
(a mesma no prompt, no guia e no método): a primeira coleta é teste
(item sem base sai NOVIDADE código 2, esperado) seguida de
--confirmar-base (base PROVISÓRIA) e de uma coleta SEM_NOVIDADE 0. A
base FINAL é confirmada no passo 6.5, depois da última escrita nos
arquivos monitorados, incluída a automação, e conferida por coleta
SEM_NOVIDADE 0. Ramo sem escrita: sem nenhuma escrita monitorada
depois da provisória, a coleta final SEM_NOVIDADE/código 0 declara
a provisória como final, sem confirmação fingida; havendo escrita
monitorada depois da provisória, coleta NOVIDADE, confirma e
coleta SEM_NOVIDADE de novo. Quem escreve em monitorado depois restabelece só o
próprio item (--restabelecer --proprio) ao fim do ciclo; a rotina que
reporta novidade confirma a base (--confirmar-base) depois do
relatório e do registro próprio, e roda a coleta de novo esperando 0.

Limites honestos (o que este script NÃO coleta):
- Só o corpo que o servidor devolve sem login. Comentário, número ou
  estado atrás de login ou renderizado por JavaScript NÃO está nesse
  corpo; superfície assim entra no roteiro como "não coletável
  automaticamente" e é lida pelo agente na auditoria mensal.
- Hash detecta mudança de byte, não significado: página dinâmica pode
  gerar NOVIDADE frequente. Quem julga é o agente, quando chamado.
- Corpo lido até 5.000.000 de bytes por URL; acima disso a assinatura
  cobre esse prefixo e marca truncated=yes na assinatura.
- A checagem de host público resolve o nome e valida cada
  redirecionamento; não é garantia contra rebinding com TTL zero —
  coleta é só de URL que a pessoa registrou como superfície pública.
- Proxy do ambiente (http_proxy/https_proxy) nunca é usado: a
  abertura desliga proxy explicitamente, para ele não furar a
  validação de host público nem receber a URL.
- Token opaco sem nome é limite declarado: segmento de caminho ou
  valor sem nome sensível e fora do formato JWT (ex.: um código
  aleatório sozinho em /<codigo>) não é distinguível de id público
  e não é rejeitado nem mascarado; URL assim não deve ser
  registrada como superfície — quem registra declara que ela é
  pública sem credencial.
- Só biblioteca padrão do Python 3; nenhuma credencial é lida,
  enviada ou guardada; nenhum dado pessoal.
"""

import contextlib
import html
import datetime
import hashlib
import io
import ipaddress
import json
import os
import re
import secrets
import socket
import stat
import sys
import threading
import time
import tempfile
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

LIMITE_BYTES_URL = 5_000_000
LIMITE_BYTES_ARQUIVO = 100_000_000
LIMITE_BYTES_JSON = 10_000_000
TIMEOUT_SEGUNDOS = 15
PRAZO_URL_SEGUNDOS = 60
LIMITE_ITENS_SUPERFICIES = 10_000
LIMITE_ENTRADAS_PASTA = 5_000
_PRAZO_DISPARO = None


def _conferir_prazo_disparo():
    if _PRAZO_DISPARO is not None and \
            time.monotonic() > _PRAZO_DISPARO:
        raise ErroColeta("unreadable_file", "collection_deadline")
PRAZO_COLETA_SEGUNDOS = 900
TRAVA_OBSOLETA_SEGUNDOS = 900
CHAVES_SUPERFICIES = {"arquivos", "urls"}
CHAVES_CONFIG = {"superficies", "base", "raiz_estado", "log", "fuso"}
PARAMETROS_VALOR = {"--superficies": "superficies", "--base": "base",
                    "--raiz-estado": "raiz_estado", "--log": "log",
                    "--fuso": "fuso", "--config": "config",
                    "--proprio": "proprio"}
PARAMETROS_FLAG = {"--confirmar-base": "confirmar",
                   "--restabelecer": "restabelecer"}
_SEGMENTOS_SENSIVEIS = {
    "token", "secret", "password", "passwd", "pwd", "auth",
    "authorization", "credential", "credentials", "session", "cookie",
    "key", "sig", "signature", "jwt", "bearer", "otp", "code",
    "private", "apikey", "accesskey", "clientsecret", "accesstoken",
    "oauth", "oauth2", "senha", "senhas", "clave", "contrasena",
    "passwort", "parola", "palavrapasse", "motdepasse",
    "passphrase", "pass", "passcode", "secretkey", "secretphrase",
    "wachtwoord", "pin",
    "refreshtoken", "idtoken", "privatekey", "sessionid", "authkey",
    "nonce", "cnonce",
}
_PADRAO_SEGREDO = re.compile(
    r"((?<![A-Za-z0-9_-])(?:token|access_token|refresh_token|id_token|api[_-]?key|"
    r"access[_-]?key|auth[_-]?key|private[_-]?key|secret|client_secret|"
    r"password|passwd|pwd|passphrase|passcode|pass|secret[_-]?key|"
    r"senha|senhas|clave|contrase(?:n|\u00f1)a|wachtwoord|"
    r"passwort|parola|palavra[-_ ]?passe|mot[-_ ]de[-_ ]passe|"
    r"signature|sig|auth|authorization|oauth2?|credential|"
    r"session|cookie|jwt|bearer|otp|code|key|nonce|cnonce)"
    r"\s*[=:]\s*)(?:\"[^\"]*\"|'[^']*'|[^\s&;\"']+)",
    re.IGNORECASE)
# Nomes fortes para token no caminho (path): /token/<valor>,
# /auth/<valor>, /oauth/<valor> e /oauth2/<valor> rejeitam e
# mascaram (auth/authorization/oauth/oauth2 são fortes, mesmo
# que /auth/login também caia); /code/<id> não é token.
_SEGMENTOS_FORTES = {
    "token", "secret", "password", "passwd", "pwd", "credential",
    "credentials", "session", "cookie", "jwt", "bearer", "otp",
    "private", "signature", "sig", "apikey", "accesskey", "authkey",
    "auth", "authorization", "oauth", "oauth2", "senha", "senhas",
    "clave", "contrasena", "passwort", "parola", "palavrapasse",
    "motdepasse", "passphrase", "pass", "passcode", "secretkey",
    "secretphrase", "wachtwoord",
    "privatekey", "clientsecret", "accesstoken", "refreshtoken",
    "idtoken", "sessionid",
}
_PADRAO_JWT = re.compile(r"^eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
                         r"\.[A-Za-z0-9_-]{8,}$")
# JWT aninhado: em valor de query/fragmento de QUALQUER chave
# (next=, redirect=, state=...), em qualquer posição do valor
# decodificado, rejeita sem baixar e mascara.
_PADRAO_JWT_EMBUTIDO = re.compile(
    r"eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}")
# Nomes IANA de um segmento só (base tz), válidos mesmo sem tzdata.
_FUSOS_SEM_BARRA = {
    "CET", "CST6CDT", "EET", "EST", "EST5EDT", "Factory", "GMT",
    "GMT+0", "GMT-0", "GMT0", "Greenwich", "HST", "MET", "MST",
    "MST7MDT", "PST8PDT", "UCT", "UTC", "Universal", "WET", "Zulu",
}


class ErroColeta(ValueError):
    """Erro com código neutro de saída (nunca prosa em português)."""

    def __init__(self, codigo, detalhe=None):
        super().__init__(codigo)
        self.codigo = codigo
        self.detalhe = detalhe

    def linha(self):
        texto = f"FALHA reason={self.codigo}"
        if self.detalhe is not None:
            texto += f" detail={_q(self.detalhe)}"
        return texto


def _q(valor):
    """Valor como texto JSON de uma linha só, mascarado."""
    return json.dumps(sanitizar(str(valor)), ensure_ascii=False)


def _detalhe_excecao(exc):
    errno = getattr(exc, "errno", None)
    return f"{type(exc).__name__}:{errno}" if errno else type(exc).__name__


def _nfc(texto):
    return unicodedata.normalize("NFC", str(texto))


def _real(caminho):
    return os.path.realpath(caminho)


def _identidade(caminho, seguir=True):
    """(dev, inode) por stat (segue symlink) ou lstat, ou None."""
    try:
        info = os.stat(caminho) if seguir else os.lstat(caminho)
    except OSError:
        return None
    return (info.st_dev, info.st_ino)


def _mesmo_arquivo(a, b):
    """Mesmo arquivo por identidade, nunca samefile: stat dev+inode
    (hardlink e symlink para o mesmo alvo) ou, se o alvo não existe
    (symlink quebrado), lstat dev+inode do próprio link."""
    ida, idb = _identidade(a), _identidade(b)
    if ida is not None and idb is not None:
        return ida == idb
    ida, idb = _identidade(a, seguir=False), _identidade(b, seguir=False)
    return ida is not None and ida == idb


_CACHE_PASTA_DISTINQUE_CAIXA = {}


def _pasta_distinque_caixa(pasta):
    """True só com PROVA estreita de que a pasta distingue caixa.

    Sondagem somente leitura das entradas DENTRO de pasta (a pasta
    que contém o nome em questão; quem chama passa a pasta pai do
    componente que difere só na caixa). Só prova entrada cuja troca
    de caixa é involução ASCII de mesmo comprimento e mesmo
    casefold: straße (ß), ligatura ﬀ, İ, ı, K e qualquer nome
    não-ASCII não provam distinção A/a. A comparação é por lstat
    dev+inode, sem seguir symlink: symlink quebrado Link.md cuja
    grafia trocada resolve para o mesmo link em mount que não
    distingue caixa não prova nada. Grafia trocada inexistente ou
    com lstat distinto prova; mesmo lstat não prova. Sem entrada
    que prove (pasta vazia, só dígitos/símbolos/não-ASCII) é
    indeterminável: False, e quem chama trata diferir só na caixa
    como o mesmo destino (fail-closed)."""
    # Sem corte por sistema: a prova roda igual em macOS,
    # Windows e Linux (promessa igual ao mecanismo). Em
    # mount que nao distingue caixa, a grafia trocada resolve
    # para o mesmo dev+inode e nada prova; identidade nao
    # confiavel (dev+inode iguais para arquivos distintos)
    # tambem nao prova — fail-closed nos dois casos.
    pasta = os.path.abspath(pasta)
    while pasta and not os.path.isdir(pasta):
        pai = os.path.dirname(pasta)
        if pai == pasta:
            return False
        pasta = pai
    if pasta in _CACHE_PASTA_DISTINQUE_CAIXA:
        return _CACHE_PASTA_DISTINQUE_CAIXA[pasta]
    resultado = False
    # scandir limitado em entradas e prazo interno: pasta pai
    # enorme nao vira lista enorme na memoria nem espera sem
    # limite; sem prova dentro do limite, fail-closed (False).
    prazo_interno = time.monotonic() + 2
    if _PRAZO_DISPARO is not None:
        prazo_interno = min(prazo_interno, _PRAZO_DISPARO)
    try:
        iterador = os.scandir(pasta)
    except OSError:
        iterador = iter(())
    entradas = []
    try:
        for entrada in iterador:
            if len(entradas) >= LIMITE_ENTRADAS_PASTA or \
                    time.monotonic() > prazo_interno:
                break
            entradas.append(entrada.name)
    except OSError:
        pass
    finally:
        fechar = getattr(iterador, "close", None)
        if fechar is not None:
            fechar()
    for nome in entradas:
        if not nome.isascii():
            continue
        trocado = nome.swapcase()
        if trocado == nome or len(trocado) != len(nome) \
                or trocado.casefold() != nome.casefold() \
                or trocado.swapcase() != nome:
            continue
        id_nome = _identidade(os.path.join(pasta, nome), seguir=False)
        if id_nome is None:
            continue
        id_trocado = _identidade(os.path.join(pasta, trocado),
                                 seguir=False)
        if id_trocado is None or id_trocado != id_nome:
            resultado = True
            break
    _CACHE_PASTA_DISTINQUE_CAIXA[pasta] = resultado
    return resultado


def _prova_distincao_entre(a_real, b_real):
    """Prova da pasta pai do primeiro componente que difere só na
    caixa entre dois caminhos reais de mesmo casefold (NFC)."""
    comp_a = _nfc(a_real).split(os.sep)
    comp_b = _nfc(b_real).split(os.sep)
    for i, (ca, cb) in enumerate(zip(comp_a, comp_b)):
        if ca != cb and ca.casefold() == cb.casefold():
            pai = os.sep.join(comp_a[:i]) or os.sep
            return _pasta_distinque_caixa(pai)
    return False


def _dentro(caminho_real, pasta_real):
    # Contenção em NFC: grafia NFD dentro de pasta NFC (e o
    # inverso) é dentro, fail-closed — mount que não distingue
    # normalização (APFS e afins) trataria como o mesmo destino;
    # sem prova de distinção de normalização, nunca "fora".
    caminho_nfc, pasta_nfc = _nfc(caminho_real), _nfc(pasta_real)
    if caminho_nfc == pasta_nfc or caminho_nfc.startswith(
            pasta_nfc + os.sep):
        return True
    # Contenção diferindo só na caixa: fail-closed, salvo prova da
    # pasta pai do componente que difere (irmã legítima em pasta
    # que distingue não é falso positivo por a trava estar vazia).
    dobrado = caminho_nfc.casefold()
    pasta_dobrada = pasta_nfc.casefold()
    if dobrado == pasta_dobrada or dobrado.startswith(
            pasta_dobrada + os.sep):
        return not _prova_distincao_entre(caminho_real, pasta_real)
    return False


def _mesmo_destino(a, b):
    """Mesmo arquivo por qualquer apelido: symlink, hardlink, ..,
    pasta pai symlinkada e grafia que só difere na caixa — esta
    por fail-closed em qualquer sistema ou pasta (macOS, Windows
    e Linux, inclusive mount que não distingue caixa, pasta
    vazia, pasta só de dígitos/símbolos e raiz), inclusive
    destino ainda inexistente diferindo só na caixa de um
    protegido. Só não é o mesmo destino com prova estreita de
    distinção (involução ASCII, lstat dev+inode): os dois
    existindo como inodes distintos, ou pasta pai do componente
    que difere comprovadamente distinguindo caixa. Sem prova,
    diferir só na caixa é o mesmo destino."""
    if _real(a) == _real(b):
        return True
    if _mesmo_arquivo(a, b):
        return True
    # NFC × NFD do mesmo nome: mesmo destino fail-closed (mount
    # insensível a normalização funde os dois; vale para log,
    # monitorado e destino corrigido, que passam por aqui).
    if _nfc(_real(a)) == _nfc(_real(b)):
        return True
    if _nfc(_real(a)).casefold() == _nfc(_real(b)).casefold():
        if os.path.lexists(a) and os.path.lexists(b):
            return False
        return not _prova_distincao_entre(_real(a), _real(b))
    return False


def _algum_mesmo(caminho, outros):
    return any(_mesmo_destino(caminho, outro) for outro in outros)


def _abrir_pasta(caminho):
    """Abre diretorio sem bloquear e confere o tipo pelo fd:
    pai FIFO/dispositivo plantado na corrida nunca pendura
    (O_NONBLOCK + fstat S_ISDIR antes de qualquer uso). Todo
    open de pasta do script passa por aqui ou pelo mesmo par
    O_NONBLOCK+fstat."""
    fd = os.open(caminho, os.O_RDONLY
                 | getattr(os, "O_NONBLOCK", 0)
                 | getattr(os, "O_DIRECTORY", 0))
    try:
        if not stat.S_ISDIR(os.fstat(fd).st_mode):
            raise OSError("not_a_directory")
    except BaseException:
        os.close(fd)
        raise
    return fd


def _identidade_fd(fd):
    info = os.fstat(fd)
    return (info.st_dev, info.st_ino)


def _fd_dentro_de(fd_pasta, pasta_proibida, caminho_pai=None):
    """Contencao por IDENTIDADE do pai fixado, nao por caminho:
    sobe de ".." em ".." a partir do fd fixado comparando
    dev+inode com a pasta proibida (a trava). Pai renomeado
    para dentro da trava depois da fixacao continua dentro —
    o caminho mudou, a identidade nao. Proibida inexistente:
    vale o caminho real do pai pelo /proc (Linux) ou, sem
    /proc, o caminho conhecido SO se a identidade do fd ainda
    conferir com ele; nao conferindo (renomeado, nao-Linux),
    fail-closed True — nunca "fora" por nao conseguir ver."""
    identidade_proibida = _identidade(pasta_proibida)
    if identidade_proibida is None:
        try:
            pai_real = os.readlink(f"/proc/self/fd/{fd_pasta}")
        except OSError:
            pai_real = None
        if pai_real is None:
            if caminho_pai is None or \
                    _identidade(caminho_pai) != \
                    _identidade_fd(fd_pasta):
                return True
            pai_real = _real(caminho_pai)
        return _dentro(_nfc(pai_real), _real(pasta_proibida))
    atual = os.dup(fd_pasta)
    try:
        for _ in range(256):
            if _identidade_fd(atual) == identidade_proibida:
                return True
            pai = os.open("..", os.O_RDONLY
                          | getattr(os, "O_NONBLOCK", 0)
                          | getattr(os, "O_DIRECTORY", 0),
                          dir_fd=atual)
            if _identidade_fd(pai) == _identidade_fd(atual):
                os.close(pai)
                return False
            os.close(atual)
            atual = pai
        return True  # profundidade absurda: fail-closed
    finally:
        os.close(atual)


def _exigir_dir_fd():
    """dir_fd fixado e mecanismo POSIX (Linux/macOS): o
    Python no Windows nao suporta dir_fd em os.open/stat/
    rename, entao a promessa nao vale la — limite declarado,
    FALHA declarada sem prometer trava nem escrita atomica
    no Windows (promessa igual ao mecanismo)."""
    if os.open not in getattr(os, "supports_dir_fd", set()) \
            or os.stat not in getattr(os, "supports_dir_fd",
                                      set()):
        raise ErroColeta("unexpected_error",
                         "dir_fd_unsupported_platform")


def _criar_pasta_fixada(pasta, proibidos=()):
    """Cria a pasta componente a componente por dir_fd, so
    DEPOIS de fixar/conferir cada ancestral existente contra
    os proibidos: makedirs nunca cria dentro da trava nem de
    destino proibido. Devolve o fd da pasta fixada."""
    _exigir_dir_fd()
    pasta = os.path.abspath(pasta)
    proibidos = list(proibidos or [])
    # Caminho rapido: pasta existente fixa num open so e
    # confere contencao pela identidade; componente a
    # componente so quando falta criar algum ancestral.
    try:
        fd_existente = _abrir_pasta(pasta)
    except OSError:
        fd_existente = None
    if fd_existente is not None:
        try:
            for proibido in proibidos:
                if _fd_dentro_de(fd_existente, proibido, pasta) or \
                        _dentro(_real(pasta), _real(proibido)):
                    raise ErroColeta(
                        "coincident_destinations", pasta)
        except BaseException:
            os.close(fd_existente)
            raise
        return fd_existente
    componentes = [c for c in pasta.split(os.sep) if c]
    fd_atual = _abrir_pasta(os.sep)
    caminho_atual = os.sep
    try:
        for componente in componentes:
            for proibido in proibidos:
                if _fd_dentro_de(fd_atual, proibido,
                                 caminho_atual):
                    raise ErroColeta(
                        "coincident_destinations", pasta)
            destino = os.path.join(caminho_atual, componente)
            try:
                fd_novo = os.open(
                    componente, os.O_RDONLY
                    | getattr(os, "O_NONBLOCK", 0)
                    | getattr(os, "O_DIRECTORY", 0),
                    dir_fd=fd_atual)
            except FileNotFoundError:
                # Antes de criar: destino lexica/real dentro de
                # proibido nunca nasce.
                for proibido in proibidos:
                    if _dentro(_real(destino), _real(proibido)):
                        raise ErroColeta(
                            "coincident_destinations", pasta)
                os.mkdir(componente, 0o755, dir_fd=fd_atual)
                _fsync_pasta(fd_atual)
                fd_novo = os.open(
                    componente, os.O_RDONLY
                    | getattr(os, "O_NONBLOCK", 0)
                    | getattr(os, "O_DIRECTORY", 0),
                    dir_fd=fd_atual)
            if not stat.S_ISDIR(os.fstat(fd_novo).st_mode):
                os.close(fd_novo)
                raise OSError("not_a_directory")
            os.close(fd_atual)
            fd_atual = fd_novo
            caminho_atual = destino
            for proibido in proibidos:
                if _fd_dentro_de(fd_atual, proibido,
                                 caminho_atual):
                    raise ErroColeta(
                        "coincident_destinations", pasta)
        return fd_atual
    except BaseException:
        os.close(fd_atual)
        raise


def _algum_mesmo_rapido(caminho, outros):
    """_algum_mesmo sem par-a-par caro: identidade e caminho
    real NFC em tabela hash; caixa so confirma com
    _mesmo_destino nos candidatos de mesmo casefold."""
    identidade = _identidade(caminho)
    chave = _nfc(_real(caminho))
    for outro in outros:
        if _nfc(_real(outro)) == chave:
            return True
        if identidade is not None and \
                _identidade(outro) == identidade:
            return True
    for outro in outros:
        if _nfc(_real(outro)).casefold() == chave.casefold() \
                and _mesmo_destino(caminho, outro):
            return True
    return False


def _regular(caminho):
    """True/False/None: arquivo regular / existe e não é regular
    (FIFO, dispositivo, socket, diretório) / não existe. Nunca abre:
    abrir FIFO pendura esperando escritor."""
    try:
        return stat.S_ISREG(os.stat(caminho).st_mode)
    except FileNotFoundError:
        return None
    except OSError:
        return False


def _abrir_regular(caminho, flags, modo=0o644, dir_fd=None):
    """Abre sem nunca bloquear e confere o tipo pelo fd.

    O_NONBLOCK em toda abertura de caminho conferido: FIFO
    plantado na corrida conferência→open abre na hora e o fstat
    reprova antes de qualquer leitura/escrita — não-regular
    nunca pendura nem é lido/escrito. Com dir_fd, abre só
    dentro da pasta fixada, nunca pelo caminho trocado.
    Devolve (fd, fstat)."""
    if dir_fd is not None:
        fd = os.open(caminho,
                     flags | getattr(os, "O_NONBLOCK", 0), modo,
                     dir_fd=dir_fd)
    else:
        fd = os.open(caminho,
                     flags | getattr(os, "O_NONBLOCK", 0), modo)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode):
            raise OSError("not_regular_file")
    except BaseException:
        os.close(fd)
        raise
    return fd, info


def _ler_bytes_limitado(caminho, limite):
    """Bytes de arquivo regular até o limite, pelo fd conferido."""
    try:
        fd, info = _abrir_regular(caminho, os.O_RDONLY)
    except FileNotFoundError:
        raise ErroColeta("not_regular_file", caminho)
    except OSError:
        raise ErroColeta("not_regular_file", caminho)
    if info.st_size > limite:
        os.close(fd)
        raise ErroColeta("file_too_large", caminho)
    with os.fdopen(fd, "rb") as f:
        bruto = f.read(limite + 1)
    if len(bruto) > limite:
        raise ErroColeta("file_too_large", caminho)
    return bruto


def _ler_json_limitado(caminho):
    """JSON de arquivo regular até o limite; FIFO/enorme é FALHA
    sem bloquear nem carregar inteiro na memória."""
    bruto = _ler_bytes_limitado(caminho, LIMITE_BYTES_JSON)
    return json.loads(bruto.decode("utf-8"),
                      object_pairs_hook=_sem_duplicadas)


def _decodificar_nome(texto):
    """Nome de credencial em qualquer encoding, decodificado em
    camadas antes de conferir: percent simples e duplo (e mais),
    escape JSON unicode, escape hexadecimal, entidade HTML
    (&#112;/&#x70;) e caracteres de largura zero removidos.
    Familia inteira: o nome vale pelo que ele decodifica, nunca
    pela grafia crua — \\u0070assword, %2570assword e
    contrase\\u00f1a sao o mesmo nome sensivel."""
    texto = str(texto or "")
    for _ in range(5):
        antes = texto
        texto = urllib.parse.unquote_plus(texto)
        # Entidade HTML nomeada e numerica, com ou sem ponto e
        # virgula: &colon; &equals; &acirc; &#119; sao o
        # caractere que codificam, no nome e no separador.
        texto = html.unescape(texto)
        texto = re.sub(
            r"&#(\d{1,7})(?!;|\d)",
            lambda m: chr(int(m.group(1)))
            if int(m.group(1)) <= 0x10FFFF else m.group(0), texto)
        texto = re.sub(
            r"&#x([0-9A-Fa-f]{1,6})(?!;|[0-9A-Fa-f])",
            lambda m: chr(int(m.group(1), 16))
            if int(m.group(1), 16) <= 0x10FFFF else m.group(0),
            texto, flags=re.IGNORECASE)
        texto = re.sub(
            r"\\u([0-9A-Fa-f]{4})",
            lambda m: chr(int(m.group(1), 16)), texto)
        texto = re.sub(
            r"\\U([0-9A-Fa-f]{8})",
            lambda m: chr(int(m.group(1), 16))
            if int(m.group(1), 16) <= 0x10FFFF else m.group(0),
            texto)
        texto = re.sub(
            r"\\x([0-9A-Fa-f]{2})",
            lambda m: chr(int(m.group(1), 16)), texto)
        texto = re.sub(
            r"&#(\d{1,7});",
            lambda m: chr(int(m.group(1)))
            if int(m.group(1)) <= 0x10FFFF else m.group(0), texto)
        texto = re.sub(
            r"&#[xX]([0-9A-Fa-f]{1,6});",
            lambda m: chr(int(m.group(1), 16))
            if int(m.group(1), 16) <= 0x10FFFF else m.group(0),
            texto)
        texto = "".join(c for c in texto
                        if c not in "\u200b\u200c\u200d\ufeff\u00ad")
        if texto == antes:
            break
    return texto


def _segmentos(nome):
    texto = _decodificar_nome(nome)
    # NFKD: largura total (ｐａｓｓｗｏｒｄ) e ligatura viram ASCII;
    # acento removido: contrasena com til vira contrasena.
    texto = "".join(c for c in unicodedata.normalize("NFKD", texto)
                    if not unicodedata.combining(c))
    # Homoglifo cirilico/grego e leetspeak valem pela letra que
    # imitam: p4ssword, passw0rd, pa55word, s3cret e o nome com
    # "a" cirilico sao o nome sensivel; author, monkey e
    # passaporte nao viram sensiveis (segmento inteiro).
    # Maiusculo e minusculo: a normalizacao vem ANTES da
    # tabela de conferência em texto, URL e arquivo —
    # P\u0410SSWORD, \u0420\u0410SSWORD e S\u0415CRET valem
    # pelo nome latino que imitam, igual ao minusculo.
    texto = texto.translate(str.maketrans({
        "\u0430": "a", "\u0435": "e", "\u043e": "o",
        "\u0440": "p", "\u0441": "c", "\u0445": "x",
        "\u0443": "y", "\u0456": "i", "\u0458": "j",
        "\u0455": "s", "\u04bb": "h", "\u03b1": "a",
        "\u03b5": "e", "\u03bf": "o", "\u03c1": "p",
        "\u03c4": "t", "\u03c7": "x", "\u03c5": "u",
        "\u03c9": "w", "\u0131": "i", "\u043a": "k",
        "\u043c": "m", "\u043d": "h", "\u0442": "t",
        "\u03ba": "k", "\u03bd": "v",
        "\u0410": "A", "\u0412": "B", "\u0415": "E",
        "\u041a": "K", "\u041c": "M", "\u041d": "H",
        "\u041e": "O", "\u0420": "P", "\u0421": "C",
        "\u0422": "T", "\u0425": "X", "\u0423": "Y",
        "\u0406": "I", "\u0408": "J", "\u0405": "S",
        "\u04ba": "H", "\u0391": "A", "\u0392": "B",
        "\u0395": "E", "\u0397": "H", "\u0399": "I",
        "\u039a": "K", "\u039c": "M", "\u039d": "N",
        "\u039f": "O", "\u03a1": "P", "\u03a4": "T",
        "\u03a7": "X", "\u03a5": "Y", "\u03a9": "W",
        "\u0396": "Z",
        # Tabela completa da familia: Sigma e demais gregos/
        # cirilicos que imitam letra latina (S\u03a3CRET e
        # \u03a3ECRET valem pelo nome latino; lunate sigma
        # vale c/C, eta vale n, beta vale b, gama vale y,
        # pi vale n, sigma final vale c, ve/ka/em/en/te/
        # u cirilicos minusculos valem b/k/m/h/t/y).
        "\u03a3": "E", "\u03c3": "o", "\u03c2": "c",
        "\u03f2": "c", "\u03f9": "C", "\u03f5": "e",
        "\u03b7": "n", "\u03b2": "b", "\u03b3": "y",
        "\u03c0": "n", "\u03b8": "o", "\u03d1": "o",
        "\u03c6": "o", "\u03d5": "o", "\u03b4": "o",
        "\u03bb": "l", "\u03be": "x", "\u03c8": "y",
        "\u0393": "r", "\u0394": "D", "\u0398": "O",
        "\u039b": "L", "\u039e": "X", "\u03a0": "n",
        "\u03a6": "O", "\u03a8": "Y",
        "\u0432": "b", "\u043a": "k", "\u043c": "m",
        "\u043d": "h", "\u0442": "t", "\u0443": "y",
        "\u0433": "r", "\u0434": "d", "\u0437": "3",
        "\u043b": "l", "\u043f": "n", "\u0444": "o",
        "\u0446": "u", "\u0447": "4", "\u0448": "w",
        "\u0449": "w", "\u044d": "e", "\u044e": "o",
        "\u044f": "r", "\u0454": "e", "\u0457": "i",
        "\u0454": "e", "\u04bb": "h", "\u0456": "i",
        "\u0404": "E", "\u0407": "I", "\u0402": "B",
        "\u0403": "r", "\u0405": "S", "\u0406": "I",
        "\u0408": "J", "\u0409": "H", "\u040a": "H",
        "\u040b": "K", "\u040c": "K", "\u040f": "Y",
        "\u0413": "r", "\u0414": "D", "\u0417": "3",
        "\u041b": "L", "\u041f": "n", "\u0424": "O",
        "\u0426": "U", "\u0427": "4", "\u0428": "W",
        "\u0429": "W", "\u042d": "E", "\u042e": "O",
        "\u042f": "R", "\u04ba": "H", "\u04c0": "I",
        "\u2113": "l", "\u210f": "h", "\u212e": "e",
        "4": "a", "0": "o", "1": "i", "3": "e", "5": "s",
        "7": "t", "@": "a", "$": "s",
    }))
    texto = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", texto)
    segmentos = [s for s in re.split(r"[^A-Za-z0-9]+",
                                    texto.lower()) if s]
    # Sigma inicial imitando S: SigmaECRET vira 'ecret' pela
    # tabela (Sigma=E); segmento sem vogal inicial que so
    # existe como resto de nome sensivel volta a forma cheia.
    _resto_sigma = {"ecret": "secret", "eecret": "secret",
                    "eecretkey": "secretkey",
                    "ecretkey": "secretkey",
                    "ecretphrase": "secretphrase",
                    "ession": "session", "essionid": "sessionid",
                    "eession": "session",
                    "eessionid": "sessionid",
                    "enha": "senha", "enhas": "senhas",
                    "eenha": "senha", "eenhas": "senhas",
                    "ignature": "signature",
                    "eignature": "signature"}
    return [_resto_sigma.get(s, s) for s in segmentos]


def _nome_forte(nome):
    segmentos = _segmentos(nome)
    return any(s in _SEGMENTOS_FORTES for s in segmentos) or \
        "".join(segmentos) in _SEGMENTOS_FORTES



_ENTIDADE_RE = re.compile(
    r"&(?:#\d{1,7}|#[xX][0-9A-Fa-f]{1,6}|"
    r"[A-Za-z][A-Za-z0-9]{1,31});")


def _dividir_respeitando_entidade(texto, separadores):
    """Divide por separadores sem quebrar entidade HTML: o &
    e o ; de pass&#119;ord / &colon; nao sao separador de par
    de URL nem de trecho — nome sem aspas com entidade em
    texto e em pares de URL vale inteiro."""
    partes, atual, i = [], [], 0
    texto = texto or ""
    while i < len(texto):
        m = _ENTIDADE_RE.match(texto, i)
        if m:
            atual.append(m.group(0))
            i = m.end()
            continue
        c = texto[i]
        if c in separadores:
            partes.append("".join(atual))
            partes.append(c)
            atual = []
        else:
            atual.append(c)
        i += 1
    partes.append("".join(atual))
    return partes


def _mascarar_xml(texto):
    """<password>valor</password> e equivalentes (senha,
    api_key, Authorization, nome com entidade/homoglifo/
    leetspeak, namespace <ns:password>, dois-pontos em
    qualquer posicao da tag/atributo (<:password>,
    <a:password:b>, password:b=) e atributo sensivel
    em tag comum ou com namespace ns:password=): conteudo
    da tag sensivel e valor de atributo sensivel mascarados,
    tag fica. Tag sensivel sem fechamento mascara ate o fim
    da linha."""
    def _sensivel(nome):
        # Namespace: vale qualquer parte do nome qualificado
        # (prefixo ou nome local) — ns:password e
        # password:config sao sensiveis.
        partes = str(nome).split(":")
        return any(_chave_sensivel(parte) or _nome_forte(parte)
                   for parte in partes if parte)
    def _atributos(tag_inteira, nome):
        tag_sensivel = _sensivel(nome)
        def _trocar(m):
            if tag_sensivel or _sensivel(m.group(2)):
                return m.group(1) + m.group(2) + m.group(3) + "***"
            return m.group(0)
        return re.sub(
            r'(\s+)([A-Za-z0-9_.\-:&;#]+)(\s*=\s*)'
            r'("[^"]*"|' + "'[^']*'" + r'|[^\s>]+)',
            _trocar, tag_inteira)
    nome_tag = r"[A-Za-z0-9_.\-&;#:]+"
    def _par(m):
        abertura = _atributos(m.group(1), m.group(2))
        if not _sensivel(m.group(2)):
            return abertura + m.group(3) + m.group(4)
        return abertura + "***" + m.group(4)
    texto = re.sub(
        r"(<\s*(" + nome_tag + r")(?:\s[^>]*)?>)"
        r"(.*?)"
        r"(</\s*\2\s*>)",
        _par, texto, flags=re.DOTALL | re.IGNORECASE)
    def _auto(m):
        return _atributos(m.group(1), m.group(2))
    texto = re.sub(
        r"(<\s*(" + nome_tag + r")(?:\s[^>]*)?/>)",
        _auto, texto, flags=re.IGNORECASE)
    def _solto(m):
        abertura = _atributos(m.group(1), m.group(2))
        if not _sensivel(m.group(2)):
            return abertura + m.group(3)
        return abertura + "***"
    texto = re.sub(
        r"(<\s*(" + nome_tag + r")(?:\s[^>]*[^/>])?>)"
        r"([^<\n]*)",
        _solto, texto, flags=re.IGNORECASE)
    return texto


def _contem_xml_sensivel(texto):
    nome_tag = r"[A-Za-z0-9_.\-&;#:]+"
    for m in re.finditer(
            r"<\s*(" + nome_tag + r")((?:\s[^>]*)?)>",
            texto or ""):
        partes = m.group(1).split(":")
        if any(_chave_sensivel(parte) or _nome_forte(parte)
               for parte in partes if parte):
            return True
        # Atributo sensivel em tag comum ou com namespace.
        for atributo in re.finditer(
                r"\s+([A-Za-z0-9_.\-:&;#]+)\s*=", m.group(2)):
            partes = atributo.group(1).split(":")
            if any(_chave_sensivel(parte) or _nome_forte(parte)
                   for parte in partes if parte):
                return True
    return False


_EXTENSOES_SEM_VALOR = {
    "txt", "md", "json", "py", "js", "ts", "html", "xml",
    "csv", "log", "key", "pem", "crt", "der", "p12", "pdf",
    "doc", "docx", "xls", "xlsx", "zip", "tar", "gz", "png",
    "jpg", "jpeg", "gif", "svg", "mp3", "mp4", "wav", "ini",
    "cfg", "conf", "yaml", "yml", "toml", "env", "sh", "bat",
    "ps1", "dll", "exe", "bin", "dat", "db", "sqlite",
}


def _mascarar_componente_arquivo(componente):
    """Composicao invertida: prefixo sensivel seguido de
    QUALQUER separador nao-alfanumerico (nao so -_.+~ =:)
    mascara TUDO depois do primeiro separador, preservando
    so a extensao final conhecida da lista sem valor.
    password.txt sem valor fica; password.txt.<segredo>,
    password.<segredo>.txt, password#<segredo>,
    password@<segredo> e segredo curto como extensao final
    (password.foo.<curto>) mascaram, e extensao desconhecida
    nunca fica. Sobremascara declarada: sufixo inocente
    depois de nome sensivel tambem mascara
    (password-policy.txt vira password-***.txt); a
    identidade fica pelo hash da chave. author-/monkey-/
    passaporte- nao mascaram (segmento inteiro)."""
    if not componente or componente in (".", ".."):
        return componente
    for m in re.finditer(r"[^A-Za-z0-9]", componente):
        prefixo = componente[:m.start()]
        resto = componente[m.end():]
        if not prefixo or not resto or resto.startswith("***"):
            continue
        if not (_chave_sensivel(prefixo)
                or _nome_forte(prefixo)):
            continue
        # Pontuacao final de prosa nao e segredo nem extensao.
        pontuacao = ""
        while resto and resto[-1] in ".,;:!?":
            pontuacao = resto[-1] + pontuacao
            resto = resto[:-1]
        if not resto:
            continue
        if m.group(0) == "." and "." not in resto and \
                resto.lower() in _EXTENSOES_SEM_VALOR:
            return componente
        base, ponto, extensao = resto.rpartition(".")
        if ponto and base and \
                extensao.lower() in _EXTENSOES_SEM_VALOR:
            return (prefixo + m.group(0) + "***." + extensao
                    + pontuacao)
        return prefixo + m.group(0) + "***" + pontuacao
    return componente


def _mascarar_caminho_item(item):
    partes = re.split(r"([/\\])", str(item))
    return "".join(
        parte if parte in ("/", "\\")
        else _mascarar_componente_arquivo(parte)
        for parte in partes)


def _chave_arquivo(item):
    """Chave file: da base/pendente: item com credencial no
    nome entra mascarado com hash do item inteiro — segredo
    nunca gravado, identidade estavel e duplicado distinto
    (dois segredos diferentes, duas chaves diferentes)."""
    mascarado = _mascarar_caminho_item(item)
    if mascarado == item and sanitizar(item) == item:
        return f"file:{item}"
    if mascarado == item:
        mascarado = sanitizar(item)
    resumo = hashlib.sha256(
        str(item).encode("utf-8")).hexdigest()[:16]
    return f"file:{mascarado}#{resumo}"


def _trecho_sensivel(trecho):
    """Token/segredo em trecho de caminho/fragmento/query em forma de
    caminho: nome forte seguido de valor, nome=valor/nome:valor ou JWT."""
    if _contem_xml_sensivel(_decodificar_nome(trecho or "")):
        return True
    partes = [p for p in _dividir_respeitando_entidade(
        trecho or "", "/&;") if p and p not in ("/", "&", ";")]
    for i, parte in enumerate(partes):
        decodificada = parte
        for _ in range(3):
            nova = urllib.parse.unquote(decodificada)
            if nova == decodificada:
                break
            decodificada = nova
        if _PADRAO_JWT_EMBUTIDO.search(decodificada):
            return True
        if "=" in decodificada or ":" in decodificada:
            m = re.match(r"^([^=:]+)[=:](.*)$", decodificada)
            if m and m.group(2) and _chave_sensivel(m.group(1)):
                return True
            continue
        if _mascarar_componente_arquivo(decodificada) != \
                decodificada:
            return True
        if _nome_forte(decodificada):
            if i + 1 < len(partes):
                return True
            # nome forte colado ao valor: token-<valor longo>
            segmentos = _segmentos(decodificada)
            if len(segmentos) > 1 and len(decodificada) >= 14:
                return True
    return False


def _chave_sensivel(nome):
    """Nome de parametro sensivel, por segmento decodificado em
    qualquer encoding (percent em camadas, escape JSON, entidade
    HTML, unicode com acento, largura total).

    "auth", "key", "api_key", "x-api-key", "accessToken",
    "%61uth", "\\u0070assword", "passphrase", "pass",
    "secretkey" e o nome espanhol com til sao sensiveis;
    "author" e "monkey" nao sao (segmento inteiro).
    """
    segmentos = _segmentos(nome)
    return any(s in _SEGMENTOS_SENSIVEIS for s in segmentos) or \
        "".join(segmentos) in _SEGMENTOS_SENSIVEIS


def mascarar_url(url):
    """URL sem credencial/token, para saída, log e chave da base."""
    # Entidade crua em URL: o # de &#119; viraria fragmento e
    # partiria o nome; se a URL inteira mascara como texto,
    # ela sai mascarada inteira, sem vazar o valor no fragmento.
    if _ENTIDADE_RE.search(str(url)):
        mascarada = sanitizar(str(url))
        if mascarada != str(url):
            return mascarada
    try:
        partes = urllib.parse.urlsplit(url)
    except Exception:
        return "<unreadable-url>"
    netloc = partes.netloc
    if partes.username or partes.password:
        host = partes.hostname or ""
        if ":" in host and not host.startswith("["):
            host = f"[{host}]"
        try:
            porta = f":{partes.port}" if partes.port else ""
        except ValueError:
            porta = ""
        netloc = f"***@{host}{porta}"
    def mascarar_pares(texto):
        pares = []
        for par in [x for x in _dividir_respeitando_entidade(
                texto, "&;") if x not in ("&", ";")]:
            if "=" in par:
                nome, valor = par.split("=", 1)
                decodificado = valor
                for _ in range(3):
                    nova = urllib.parse.unquote(decodificado)
                    if nova == decodificado:
                        break
                    decodificado = nova
                if _chave_sensivel(nome) or \
                        _PADRAO_JWT_EMBUTIDO.search(decodificado):
                    valor = "***"
                pares.append(f"{nome}={valor}")
            elif par and _chave_sensivel(par):
                pares.append(f"{par}=***")
            else:
                pares.append(par)
        return "&".join(pares)

    # Nome sensivel como ultimo segmento do caminho com
    # query/fragmento atras de separador fora da lista
    # (password#<segredo>, password?<segredo>): o valor e o
    # fragmento/query inteiro, mascarado.
    ultimo_segmento = partes.path.rstrip("/").rsplit("/", 1)[-1]
    caminho_sensivel = bool(ultimo_segmento) and \
        (_chave_sensivel(ultimo_segmento)
         or _nome_forte(ultimo_segmento)
         or _mascarar_componente_arquivo(ultimo_segmento)
         != ultimo_segmento)
    query = mascarar_pares(partes.query) if partes.query else ""
    if caminho_sensivel and query:
        query = "***"
    query = _mascarar_xml(_mascarar_trecho(query))
    caminho = _mascarar_xml(_mascarar_trecho(partes.path))
    fragmento = partes.fragment or ""
    if caminho_sensivel and fragmento:
        fragmento = "***"
    if "=" in fragmento:
        fragmento = mascarar_pares(fragmento)
    fragmento = _mascarar_trecho(fragmento)
    fragmento = _mascarar_xml(
        _PADRAO_SEGREDO.sub(r"\1***", fragmento))
    return urllib.parse.urlunsplit(
        (partes.scheme, netloc, caminho, query, fragmento))


def _mascarar_trecho(trecho):
    """Mascara valor depois de nome forte e nome=valor sensível."""
    if not trecho:
        return trecho
    separadores = _dividir_respeitando_entidade(trecho, "/&;")
    saida = []
    mascarar_proxima = False
    for parte in separadores:
        if parte in ("/", "&", ";"):
            saida.append(parte)
            continue
        if not parte:
            continue
        if mascarar_proxima:
            saida.append("***")
            mascarar_proxima = False
            continue
        decodificada = parte
        for _ in range(3):
            nova = urllib.parse.unquote(decodificada)
            if nova == decodificada:
                break
            decodificada = nova
        if _PADRAO_JWT_EMBUTIDO.search(decodificada):
            m = re.match(r"^([^=:]+)([=:])(.*)$", parte)
            if m:
                saida.append(f"{m.group(1)}{m.group(2)}***")
            else:
                saida.append("***")
            continue
        m = re.match(r"^([^=:]+)([=:])(.*)$", parte)
        if m and m.group(3) and _chave_sensivel(m.group(1)):
            saida.append(f"{m.group(1)}{m.group(2)}***")
            continue
        # Separador percent em camadas (password%253Dvalor,
        # password%3Dab): o valor nao vaza por ser curto.
        m2 = re.match(r"^(.+?)(%25253[adAD]|%253[adAD]|%3[adAD])"
                      r"(.+)$", parte)
        if m2 and _chave_sensivel(m2.group(1)):
            saida.append(f"{m2.group(1)}{m2.group(2)}***")
            continue
        mascarado_comp = _mascarar_componente_arquivo(parte)
        if mascarado_comp != parte:
            saida.append(mascarado_comp)
            continue
        if _nome_forte(decodificada) and "=" not in parte \
                and ":" not in parte:
            segmentos = _segmentos(decodificada)
            if len(segmentos) > 1 and len(decodificada) >= 14:
                saida.append("***")
                continue
            saida.append(parte)
            mascarar_proxima = True
            continue
        saida.append(_PADRAO_SEGREDO.sub(r"\1***", parte))
    return "".join(saida)


def _segmentos_nome(nome):
    return _segmentos(nome)


# Segmentos que, com ":" ou "=", mascaram a FRASE INTEIRA ate o
# fim da linha (familia de credencial em qualquer forma: literal,
# percent-codificada, entre aspas, JSON, "=" ou ":").
_SEGMENTOS_LINHA_INTEIRA = _SEGMENTOS_SENSIVEIS | {
    "authenticate", "authentication", "phrase", "passe",
}
_SEGMENTOS_CABECALHO = _SEGMENTOS_SENSIVEIS | {
    "authenticate", "authentication", "proxy"}


def _mascarar_linha_credencial(linha):
    """(linha, mascarou) — nome da familia de credencial em
    qualquer forma real, mascara tudo depois do separador ate o
    fim da linha: literal unicode (nome espanhol com til),
    percent-codificado em camadas, escape JSON no nome
    ({"\\u0070assword": ...}), entidade HTML, entre aspas
    simples/duplas com espaco dentro das aspas
    ({" password ": ...}, {"password" : ...}), JSON ou texto,
    separador ":", "=", percent simples (%3A/%3D), percent
    duplo (%253A/%253D), escape JSON do separador ou largura
    total. Com ":" vale qualquer segmento sensivel de
    cabecalho (Cookie, X-Api-Key, WWW-Authenticate,
    Proxy-Authenticate); com "=" vale a familia sensivel
    inteira (password=, access_token= e secret= mascaram a
    FRASE inteira, nunca so a primeira palavra). Nome sem
    segmento sensivel ("author:", "monkey:") fica intacto."""
    separador = (r"(?:%25253[ad]|%25253D|%253[ad]|%253D|%3[ad]|%3D"
                 r"|\\u00(?:3a|3d|3A|3D)|&#(?:58|61);?"
                 r"|&#[xX]3[adAD];?|&colon;?|&equals;?"
                 r"|\\x3[adAD]|:|=|\uff1a|\uff1d)")
    padrao = re.compile(
        r"(?<![\w%./\\-])"
        r"(?:([\"'])\s*([^\"'=:]+?)\s*\1"
        r"|((?:[^\s=:&;\"<>]"
        r"|&(?!(?:colon|equals)\b)"
        r"(?:#\d{1,7}|#[xX][0-9A-Fa-f]{1,6}|"
        r"[A-Za-z][A-Za-z0-9]{1,31});?)+?))"
        r"\s*" + separador, re.IGNORECASE)
    for m in padrao.finditer(linha):
        nome = m.group(2) if m.group(2) is not None else m.group(3)
        segmentos = _segmentos_nome(nome)
        if not segmentos:
            continue
        sep = m.group(0)[len(m.group(0).rstrip()):]
        texto_sep = m.group(0)
        eh_colon = bool(re.search(
            r"(?::|%3a|%253a|%25253a|\\u003a|&#58;?|&#[xX]3a;?"
            r"|&colon;?|\\x3a|\uff1a)\s*$",
            texto_sep, re.IGNORECASE))
        if eh_colon:
            sensivel = any(x in _SEGMENTOS_CABECALHO
                           for x in segmentos) or \
                "".join(segmentos) in _SEGMENTOS_SENSIVEIS
            if segmentos == ["proxy"]:
                sensivel = False
        else:
            sensivel = any(x in _SEGMENTOS_LINHA_INTEIRA
                           for x in segmentos) or \
                "".join(segmentos) in _SEGMENTOS_LINHA_INTEIRA
            if segmentos == ["proxy"]:
                sensivel = False
        if sensivel:
            return linha[:m.end()] + " ***", True
    return linha, False


def _mascarar_espaco_solto(linha):
    """(linha, mascarou) — nome sensivel seguido de espaco em
    texto solto vale igual a chave com : ou =: mascara a
    frase inteira ate o fim da linha (password <frase>,
    secret.txt <frase> com extensao antes do segredo,
    api-key <frase>). Sobremascara declarada igual a do
    caminho. Nome citado entre aspas ou depois de :/= nao e
    texto solto (item="file:password.txt" detail= fica)."""
    for m in re.finditer(r"[^\s=:&;\"'<>]+", linha):
        anterior = linha[m.start() - 1] if m.start() > 0 else ""
        if anterior and (anterior.isalnum()
                         or anterior in "_%./\\-:=\"'"):
            continue
        resto = linha[m.end():]
        if not re.match(r"[ \t]+\S", resto):
            continue
        segmentos = _segmentos_nome(m.group(0))
        if not segmentos:
            continue
        ultimo = segmentos[-1]
        sensivel = ultimo in _SEGMENTOS_LINHA_INTEIRA or \
            "".join(segmentos) in _SEGMENTOS_LINHA_INTEIRA or \
            (len(segmentos) >= 2
             and ultimo in _EXTENSOES_SEM_VALOR
             and any(s in _SEGMENTOS_SENSIVEIS
                     for s in segmentos[:-1]))
        if sensivel:
            return linha[:m.end()] + " ***", True
    return linha, False


def _nome_solto_sem_valor(linha):
    """Linha so com nome sensivel (ou nome.extensao conhecida):
    o valor e a primeira linha nao vazia seguinte."""
    token = linha.strip()
    if not token or any(c.isspace() for c in token):
        return False
    segmentos = _segmentos_nome(token)
    if not segmentos:
        return False
    return segmentos[-1] in _SEGMENTOS_LINHA_INTEIRA or \
        "".join(segmentos) in _SEGMENTOS_LINHA_INTEIRA or \
        (len(segmentos) >= 2
         and segmentos[-1] in _EXTENSOES_SEM_VALOR
         and any(s in _SEGMENTOS_SENSIVEIS
                 for s in segmentos[:-1]))


def sanitizar(texto):
    """Mascara credencial/token em qualquer texto antes de imprimir/gravar.

    Familia inteira, em toda forma real: Authorization de
    QUALQUER esquema (Digest/Hawk/AWS4/Basic/Token/Bearer/... ou
    sem esquema, com parametros nome=valor) mascara a LINHA
    INTEIRA depois de "Authorization:"; cabecalho da familia
    (Proxy-Authorization, Proxy-Authenticate, WWW-Authenticate,
    Cookie, Set-Cookie, X-Api-Key, X-Auth-Token, authenticate/
    authentication e qualquer nome com segmento sensivel) idem;
    "password:"/"password=" e equivalentes mascaram a frase
    inteira ate o fim da linha; forma JSON/aspas
    ({"password": ...}, {"Authorization": "Basic ..."},
    'password': ...) idem; nome percent-codificado
    (Authorization/password/oauth) e decodificado antes de
    conferir e mascara com a frase; continuacao de cabecalho
    dobrado (linha seguinte indentada com espaco/tab) e
    mascarada inteira; Bearer/Token/Basic soltos mascaram o
    valor; senha= e equivalentes (clave/contrasena/passwort/
    parola/palavra-passe) mascaram. Nome sem segmento sensivel
    ("author:", "monkey:") nao e mascarado. Composicao
invertida no arquivo: qualquer separador nao-alfanumerico
depois de prefixo sensivel mascara tudo, so a extensao
final conhecida fica; espaco em texto solto igual a chave;
nome com mais de 80 caracteres igual; sobremascara
declarada.
    """
    texto = str(texto)
    texto = _mascarar_xml(texto)
    texto = re.sub(r"([a-zA-Z][a-zA-Z0-9+.-]*://)[^/@\s]+@",
                   r"\1***@", texto)
    # Linha a linha: cabecalho/JSON/percent e continuacao dobrada.
    linhas_saida = []
    anterior_mascarada = False
    anterior_sem_valor = False
    for linha in texto.split("\n"):
        if anterior_mascarada and linha[:1] in (" ", "\t") \
                and linha.strip():
            # Continuacao dobrada do cabecalho mascarado.
            indentacao = linha[:len(linha) - len(linha.lstrip())]
            linhas_saida.append(indentacao + "***")
            anterior_sem_valor = False
            continue
        if anterior_sem_valor and not linha.strip():
            # Linha em branco entre o separador sem valor e o
            # valor nao quebra: o valor e a primeira linha nao
            # vazia seguinte (limite explicito: so ela).
            linhas_saida.append(linha)
            continue
        if anterior_sem_valor and linha.strip():
            # Valor na linha seguinte SEM indentacao: a linha da
            # credencial terminou no separador sem valor, a
            # proxima linha nao vazia e o valor, mascarada
            # inteira. Linha seguinte a credencial COM valor
            # fica intacta (author/monkey e prosa preservados).
            linhas_saida.append("***")
            anterior_mascarada = False
            anterior_sem_valor = False
            continue
        nova_linha, mascarou = _mascarar_linha_credencial(linha)
        if not mascarou:
            nova_linha, mascarou = _mascarar_espaco_solto(linha)
        linhas_saida.append(nova_linha)
        anterior_mascarada = mascarou
        anterior_sem_valor = _nome_solto_sem_valor(linha) or \
            (mascarou and bool(re.search(
            r"(?:[:=]|&colon;?|&equals;?|\\x3[adAD]|\uff1a|"
            r"\uff1d)[\"']?\s*$", linha, re.IGNORECASE)))
    texto = "\n".join(linhas_saida)
    # Esquema com parametros solto, sem o nome do cabecalho:
    # Digest username="...", response="..." / Hawk id="...", mac=
    texto = re.sub(
        r"(?i)\b(digest|hawk|aws4-hmac-sha256)(\s+)"
        r"[A-Za-z][A-Za-z0-9_-]*=[^\n]*",
        r"\1\2***", texto)
    texto = re.sub(
        r"(?i)\b(bearer|token)\s+"
        r"(?:\"[^\"]*\"|'[^']*'|[^\s,;]+)",
        r"\1 ***", texto)
    # Basic solto: valor curto (dTpw), com preenchimento
    # (YQ==) e usuario:senha minusculo solto (Basic
    # usuario:senha) sao credencial e mascaram; palavra comum
    # depois de Basic (curso, nivel) nao e valor de credencial.
    def _basic_repl(m):
        valor = m.group(2)
        if ":" in valor or "=" in valor or \
                any(c.isdigit() for c in valor) or \
                any(c in "+/_-" for c in valor) or \
                (any(c.isupper() for c in valor)
                 and any(c.islower() for c in valor)) or \
                (len(valor) >= 12
                 and re.fullmatch(r"[A-Za-z0-9+/=_-]+", valor)):
            return m.group(1) + " ***"
        return m.group(0)
    texto = re.sub(
        r"(?i)\b(basic)\s+([^\s,;\"']+)", _basic_repl, texto)
    # Nome sensivel percent-codificado seguido de /valor ou
    # =valor/:valor: decodifica o nome antes de conferir.
    # Varredura sem consumir o valor de nome nao sensivel: em
    # exemplo.com/%6f%61uth/<valor>, o nome sensivel e o segundo
    # segmento, nao o host.
    padrao_par = re.compile(
        r"((?:[^\s/=:&;\"'<>]"
        r"|&(?!(?:colon|equals)\b)"
        r"(?:#\d{1,7}|#[xX][0-9A-Fa-f]{1,6}|"
        r"[A-Za-z][A-Za-z0-9]{1,31});?)+?)"
        r"(/|=|:|%253[adAD]|%253D|%3[adAD]|%3D"
        r"|&colon;?|&equals;?|\\x3[adAD]|\uff1a|\uff1d)"
        r"(?:\"[^\"]*\"|'[^']*'|[^/\s&;\"']+)")
    saida, pos = [], 0
    while True:
        m = padrao_par.search(texto, pos)
        if not m:
            saida.append(texto[pos:])
            break
        decodificado = _decodificar_nome(m.group(1))
        if _nome_forte(decodificado) or \
                _chave_sensivel(decodificado):
            saida.append(texto[pos:m.start()])
            saida.append(m.group(1) + m.group(2) + "***")
            pos = m.end()
        else:
            saida.append(texto[pos:m.start() + len(m.group(1))])
            pos = m.start() + len(m.group(1))
    texto = "".join(saida)
    texto = _PADRAO_SEGREDO.sub(r"\1***", texto)
    # token no caminho em texto solto: nome forte/<valor>
    texto = re.sub(
        r"((?<![A-Za-z0-9_-])(?:token|secret|password|passwd|pwd|"
        r"passphrase|passcode|pass|secret[_-]?key|senha|clave|"
        r"credential|session|cookie|jwt|bearer|otp|auth|"
        r"authorization|oauth2?|api[_-]?key|access[_-]?token|"
        r"refresh[_-]?token|client[_-]?secret|private[_-]?key)/)"
        r"[^/\s&;\"']+",
        r"\1***", texto, flags=re.IGNORECASE)
    # Arquivo password-<segredo> e equivalentes em texto solto
    # (saida/log): componente a componente, sem mascarar
    # author-/monkey-/passaporte- nem o *** ja mascarado.
    texto = re.sub(
        r"[^\s/\\\"']+",
        lambda m: _mascarar_componente_arquivo(m.group(0)),
        texto)
    texto = _PADRAO_JWT_EMBUTIDO.sub("***", texto)
    return texto

def host_publico(host, prazo=None):
    """True só para host público: nome que resolve só para IP
    público. Com prazo, o DNS roda em fio com espera limitada
    pelo prazo: DNS pendurado nao fura o prazo da URL nem o
    total da coleta."""
    if not host:
        return False
    nome = host.rstrip(".").lower()
    if nome == "localhost" or nome.endswith(".localhost") \
            or nome.endswith(".local"):
        return False
    try:
        return ipaddress.ip_address(nome).is_global
    except ValueError:
        pass
    if prazo is not None:
        resultado = {}

        def _resolver():
            try:
                resultado["infos"] = socket.getaddrinfo(
                    nome, None, proto=socket.IPPROTO_TCP)
            except Exception:
                resultado["infos"] = None
        fio = threading.Thread(target=_resolver, daemon=True)
        fio.start()
        fio.join(max(0.0, prazo - time.monotonic()))
        if fio.is_alive():
            raise TimeoutError("dns_deadline")
        infos = resultado.get("infos")
        if not infos:
            return False
    else:
        try:
            infos = socket.getaddrinfo(nome, None,
                                       proto=socket.IPPROTO_TCP)
        except Exception:
            return False
    if not infos:
        return False
    for info in infos:
        try:
            if not ipaddress.ip_address(info[4][0]).is_global:
                return False
        except ValueError:
            return False
    return True


def validar_url(url, prazo=None):
    """Levanta ValueError com motivo seguro se a URL não é coletável."""
    partes = urllib.parse.urlsplit(url)
    if partes.scheme not in ("http", "https"):
        raise ErroColeta("url_scheme")
    if partes.username or partes.password:
        raise ErroColeta("url_embedded_credential")
    for trecho in (partes.query, partes.fragment):
        for nome, valor in urllib.parse.parse_qsl(
                trecho.replace(";", "&"), keep_blank_values=True):
            if _chave_sensivel(nome):
                raise ErroColeta("url_sensitive_parameter")
            # JWT aninhado no valor de qualquer chave (next=,
            # redirect=, state=...), mesmo percent-codificado
            # em camadas: rejeita sem baixar.
            decodificado = valor
            for _ in range(3):
                nova = urllib.parse.unquote(decodificado)
                if nova == decodificado:
                    break
                decodificado = nova
            if _PADRAO_JWT_EMBUTIDO.search(decodificado):
                raise ErroColeta("url_sensitive_parameter")
        for par in [x for x in _dividir_respeitando_entidade(
                trecho, "&;") if x not in ("&", ";")]:
            if par and "=" not in par and _chave_sensivel(par):
                raise ErroColeta("url_sensitive_parameter")
        if _trecho_sensivel(trecho):
            raise ErroColeta("url_sensitive_parameter")
    if _trecho_sensivel(partes.path):
        raise ErroColeta("url_sensitive_parameter")
    ultimo_segmento = partes.path.rstrip("/").rsplit("/", 1)[-1]
    if ultimo_segmento and (partes.query or partes.fragment) \
            and (_chave_sensivel(ultimo_segmento)
                 or _nome_forte(ultimo_segmento)):
        # password#<segredo> / password?<segredo>: separador
        # fora da lista nao esconde o valor atras do nome.
        raise ErroColeta("url_sensitive_parameter")
    decodificada = _decodificar_nome(url)
    if _contem_xml_sensivel(decodificada) or \
            _mascarar_linha_credencial(decodificada)[1] or \
            _mascarar_caminho_item(
                urllib.parse.urlsplit(decodificada).path) != \
            urllib.parse.urlsplit(decodificada).path:
        raise ErroColeta("url_sensitive_parameter")
    if not partes.hostname:
        raise ErroColeta("url_missing_host")
    try:
        _ = partes.port
    except ValueError:
        raise ErroColeta("url_invalid_port")
    if not host_publico(partes.hostname, prazo):
        raise ErroColeta("url_private_host")


class RedirecionamentoValidado(urllib.request.HTTPRedirectHandler):
    """Cada redirecionamento passa pela mesma validacao da URL
    inicial, dentro do mesmo prazo total da URL."""

    prazo = None

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Cada salto recalcula o timeout da operacao pelo
        # prazo de 60 s da URL e pelo total restante: salto
        # lento nao ganha espera nova alem do prazo.
        if self.prazo is not None and \
                time.monotonic() > self.prazo:
            raise TimeoutError("url_deadline")
        validar_url(newurl, self.prazo)
        novo = super().redirect_request(
            req, fp, code, msg, headers, newurl)
        if novo is not None and self.prazo is not None:
            restante = self.prazo - time.monotonic()
            if restante <= 0:
                raise TimeoutError("url_deadline")
            try:
                novo.timeout = max(0.1, min(
                    TIMEOUT_SEGUNDOS, restante))
            except Exception:
                pass
        return novo


def assinatura_arquivo(caminho, prazo=None):
    # FIFO/dispositivo/socket/diretório nunca bloqueia: abertura
    # O_NONBLOCK + fstat do fd reprova não-regular antes de ler,
    # inclusive FIFO plantado na corrida conferência→open.
    # Arquivo enorme acima do limite declarado é FALHA sem ler.
    # Symlink para arquivo regular assina o alvo.
    try:
        fd, info = _abrir_regular(caminho, os.O_RDONLY)
    except OSError:
        raise ErroColeta("not_regular_file")
    if info.st_size > LIMITE_BYTES_ARQUIVO:
        os.close(fd)
        raise ErroColeta("file_too_large")
    h = hashlib.sha256()
    lidos = 0
    with os.fdopen(fd, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            if prazo is not None and time.monotonic() > prazo:
                raise ErroColeta("unreadable_file",
                                 "collection_deadline")
            lidos += len(bloco)
            if lidos > LIMITE_BYTES_ARQUIVO:
                raise ErroColeta("file_too_large")
            h.update(bloco)
    return h.hexdigest()


def assinatura_url(url, prazo_total=None):
    # Prazo da URL: 60 s desde o INICIO (validacao + DNS +
    # open + redirecionamentos + leitura), nunca alem do prazo
    # total da coleta. Cada etapa recebe so o tempo restante.
    prazo = time.monotonic() + PRAZO_URL_SEGUNDOS
    if prazo_total is not None:
        prazo = min(prazo, prazo_total)
    validar_url(url, prazo)
    pedido = urllib.request.Request(
        url, headers={"User-Agent": "MusiMax-collect/1.0"})
    # Proxy do ambiente NUNCA é usado: ProxyHandler vazio desliga
    # http_proxy/https_proxy, que furariam a validação de host
    # público e vazariam a URL para o proxy.
    redirecionamento = RedirecionamentoValidado()
    redirecionamento.prazo = prazo
    abridor = urllib.request.build_opener(
        redirecionamento, urllib.request.ProxyHandler({}))
    restante = prazo - time.monotonic()
    if restante <= 0:
        raise TimeoutError("url_deadline")
    # Abertura (com redirecionamentos) em fio com espera
    # limitada pelo prazo: servidor lento/trickle no
    # redirecionamento nao fura os 60 s nem o total — o
    # timeout de cada operacao e o menor entre o limite por
    # operacao e o restante, recalculado a cada salto pelo
    # handler, e a espera total nunca passa do prazo.
    resultado = {}
    def _abrir():
        try:
            resultado["resposta"] = abridor.open(
                pedido, timeout=max(0.1, min(
                    TIMEOUT_SEGUNDOS,
                    prazo - time.monotonic())))
        except BaseException as exc:  # entregue ao chamador
            resultado["erro"] = exc
    fio = threading.Thread(target=_abrir, daemon=True)
    fio.start()
    fio.join(max(0.0, prazo - time.monotonic()))
    if fio.is_alive():
        raise TimeoutError("url_deadline")
    if "erro" in resultado:
        raise resultado["erro"]
    resposta_aberta = resultado["resposta"]
    if time.monotonic() > prazo:
        resposta_aberta.close()
        raise TimeoutError("url_deadline")
    with resposta_aberta as resposta:
        validar_url(resposta.geturl(), prazo)
        partes_corpo = []
        total = 0
        while total <= LIMITE_BYTES_URL:
            restante = prazo - time.monotonic()
            if restante <= 0:
                raise TimeoutError("url_deadline")
            # Socket com o tempo restante: leitura pendurada
            # nao passa do prazo.
            try:
                sock = resposta.fp.raw._sock
                sock.settimeout(max(0.1, restante))
            except Exception:
                pass
            bloco = resposta.read(min(65536,
                                      LIMITE_BYTES_URL + 1 - total))
            if not bloco:
                break
            partes_corpo.append(bloco)
            total += len(bloco)
        corpo = b"".join(partes_corpo)
        truncado = len(corpo) > LIMITE_BYTES_URL
        corpo = corpo[:LIMITE_BYTES_URL]
        return (f"status={resposta.status} size={len(corpo)} "
                f"sha256={hashlib.sha256(corpo).hexdigest()} "
                f"final_url={mascarar_url(resposta.geturl())} "
                f"truncated={'yes' if truncado else 'no'}")


def validar_superficies(config):
    if not isinstance(config, dict):
        raise ErroColeta("invalid_surfaces")
    desconhecidas = sorted(set(config) - CHAVES_SUPERFICIES)
    if desconhecidas:
        raise ErroColeta("unknown_surfaces_key",
                         ",".join(desconhecidas))
    faltantes = sorted(CHAVES_SUPERFICIES - set(config))
    if faltantes:
        raise ErroColeta("missing_surfaces_key", ",".join(faltantes))
    listas = {}
    for chave in ("arquivos", "urls"):
        valor = config[chave]
        if not isinstance(valor, list):
            raise ErroColeta("surfaces_not_list", chave)
        for item in valor:
            if not isinstance(item, str) or item == "":
                raise ErroColeta("surfaces_bad_item", chave)
        if len(set(valor)) != len(valor) or \
                len({_nfc(v) for v in valor}) != len(valor):
            raise ErroColeta("surfaces_duplicate_item", chave)
        listas[chave] = list(valor)
    if not listas["arquivos"] and not listas["urls"]:
        raise ErroColeta("surfaces_empty")
    # Superficies enorme nao pendura a coleta: limite fechado de
    # itens (arquivos+urls), declarado na docstring; acima dele
    # e FALHA sem coletar nenhum item.
    if len(listas["arquivos"]) + len(listas["urls"]) > \
            LIMITE_ITENS_SUPERFICIES:
        raise ErroColeta("invalid_surfaces", "too_many_items")
    return listas["arquivos"], listas["urls"]


def validar_base(anterior):
    if not isinstance(anterior, dict):
        raise ErroColeta("invalid_baseline")
    for chave, valor in anterior.items():
        if not isinstance(chave, str) or not isinstance(valor, str):
            raise ErroColeta("invalid_baseline")
    return anterior


def validar_pendente(pendente):
    if not isinstance(pendente, dict) \
            or set(pendente) != {"atual", "removidos"}:
        # As duas chaves sao obrigatorias, sem extra:
        # pendente parcial nao vira base por omissao.
        raise ErroColeta("invalid_pending")
    atual = validar_base(pendente["atual"])
    removidos = pendente["removidos"]
    if not isinstance(removidos, list) or not all(
            isinstance(x, str) for x in removidos):
        raise ErroColeta("invalid_pending")
    return {"atual": atual, "removidos": removidos}


def _sem_duplicadas(pares):
    objeto = {}
    for chave, valor in pares:
        if chave in objeto:
            raise ErroColeta("duplicate_json_key", chave)
        objeto[chave] = valor
    return objeto


def _carregar_json(arquivo):
    return json.load(arquivo, object_pairs_hook=_sem_duplicadas)


def _absoluto(valor, base_relativa):
    return valor if os.path.isabs(valor) else os.path.normpath(
        os.path.join(base_relativa, valor))


def _reservado(token):
    # Só token EXATAMENTE igual a parâmetro/flag conhecido conta
    # como valor ausente na forma com espaço; "--confirmar-base=<v>"
    # como valor de --proprio é item aceito, não reservado.
    return token in PARAMETROS_VALOR or token in PARAMETROS_FLAG


def resolver_destinos(argv):
    """Parâmetros/config -> destinos. ValueError vira FALHA código 2."""
    destinos = {"superficies": None, "base": None, "raiz_estado": None,
                "log": None, "fuso": None,
                "confirmar": False, "restabelecer": False, "proprio": []}
    explicitos = set()
    valores = {}
    vistos = set()
    i = 0
    while i < len(argv):
        bruto = argv[i]
        nome, igual, valor_igual = bruto.partition("=")
        if nome in PARAMETROS_FLAG and not igual:
            if nome in vistos:
                raise ErroColeta("repeated_parameter", nome)
            vistos.add(nome)
            destinos[PARAMETROS_FLAG[nome]] = True
            i += 1
            continue
        if nome not in PARAMETROS_VALOR:
            detalhe = nome if re.fullmatch(r"--[A-Za-z0-9-]{1,64}", nome) \
                else None
            raise ErroColeta("unknown_argument", detalhe)
        if nome != "--proprio" and nome in vistos:
            raise ErroColeta("repeated_parameter", nome)
        vistos.add(nome)
        if igual:
            valor = valor_igual
            i += 1
        else:
            # Forma mandada (`--proprio '<item>'`) funciona para item
            # começando com -- (ex.: --algo): só token exatamente
            # igual a parâmetro/flag conhecido é valor ausente;
            # esse caso raro usa a forma `--proprio='<item>'`.
            if i + 1 >= len(argv) or argv[i + 1] == "" or \
                    _reservado(argv[i + 1]):
                raise ErroColeta("missing_value", nome)
            valor = argv[i + 1]
            i += 2
        if valor == "":
            raise ErroColeta("missing_value", nome)
        chave = PARAMETROS_VALOR[nome]
        if chave == "proprio":
            if valor not in destinos["proprio"]:
                destinos["proprio"].append(valor)
        else:
            valores[chave] = valor
    if destinos["confirmar"] and destinos["restabelecer"]:
        raise ErroColeta("exclusive_modes")
    if destinos["restabelecer"] and not destinos["proprio"]:
        raise ErroColeta("restore_requires_own")
    if destinos["proprio"] and not destinos["restabelecer"]:
        raise ErroColeta("own_requires_restore")
    if "config" in valores:
        caminho_config = _absoluto(valores["config"], os.getcwd())
        config = _ler_json_limitado(caminho_config)
        if not isinstance(config, dict):
            raise ErroColeta("invalid_config")
        desconhecidas = sorted(set(config) - CHAVES_CONFIG)
        if desconhecidas:
            raise ErroColeta("unknown_config_key",
                             ",".join(desconhecidas))
        # Config declarada incompleta é FALHA mesmo com parâmetros
        # completando: parâmetro vence valor, nunca completa config.
        faltam_na_config = sorted(CHAVES_CONFIG - set(config))
        if faltam_na_config:
            raise ErroColeta("incomplete_destinations",
                             ",".join(faltam_na_config))
        # Relativo na config resolve contra a pasta REAL do
        # arquivo de config (symlink de arquivo ou de pasta
        # resolvido), nunca contra a pasta do link.
        pasta_config = os.path.dirname(
            os.path.realpath(caminho_config))
        for chave, valor in config.items():
            if not isinstance(valor, str) or valor == "":
                raise ErroColeta("invalid_config_value", chave)
            destinos[chave] = valor if chave == "fuso" else _absoluto(
                valor, pasta_config)
            explicitos.add(chave)
    for chave in ("superficies", "base", "raiz_estado", "log", "fuso"):
        if chave in valores:  # parâmetro vence config
            destinos[chave] = valores[chave] if chave == "fuso" else _absoluto(
                valores[chave], os.getcwd())
            explicitos.add(chave)
    faltantes = sorted(CHAVES_CONFIG - explicitos)
    if faltantes:
        raise ErroColeta("incomplete_destinations",
                         ",".join(faltantes))
    destinos["config"] = (_absoluto(valores["config"], os.getcwd())
                          if "config" in valores else None)
    # Destinos derivados da base também são destinos: pendente, trava e
    # dono.txt precisam ser distintos dos demais e não conter nenhum.
    pendente = destinos["base"] + ".pendente.json"
    trava = destinos["base"] + ".lock"
    dono = os.path.join(trava, "dono.txt")
    arquivos_destino = [destinos[c] for c in ("superficies", "base", "log")]
    if destinos["config"]:
        arquivos_destino.append(destinos["config"])
    arquivos_destino += [pendente, dono, trava,
                         os.path.abspath(__file__)]
    # Comparação pelo caminho real: symlink/.. /pai symlinkado que
    # resolve para o mesmo destino conta como o mesmo destino.
    _conferir_prazo_disparo()
    reais = [_real(c) for c in arquivos_destino]
    for i_a in range(len(arquivos_destino)):
        for i_b in range(i_a + 1, len(arquivos_destino)):
            if _mesmo_destino(arquivos_destino[i_a],
                              arquivos_destino[i_b]):
                raise ErroColeta("coincident_destinations")
    trava_real = _real(trava)
    dono_real = _real(dono)
    for caminho in reais:
        if _dentro(caminho, trava_real) and caminho != dono_real \
                and caminho != trava_real:
            raise ErroColeta("destination_inside_lock", caminho)
    if _dentro(_real(destinos["raiz_estado"]), trava_real) or \
            _mesmo_destino(destinos["raiz_estado"], trava):
        raise ErroColeta("root_is_lock", destinos["raiz_estado"])
    for chave in ("superficies", "base", "log"):
        if os.path.isdir(destinos[chave]):
            raise ErroColeta("destination_is_directory", chave)
        if _regular(destinos[chave]) is False:
            # FIFO/dispositivo/socket existente: nunca abrir.
            raise ErroColeta("not_regular_file", chave)
    if destinos["config"] and _regular(destinos["config"]) is False:
        raise ErroColeta("not_regular_file", "config")
    if not os.path.isdir(destinos["raiz_estado"]):
        raise ErroColeta("root_missing", destinos["raiz_estado"])
    return destinos


def _primeiro_valor(argv, parametro):
    for i, bruto in enumerate(argv):
        nome, igual, valor = bruto.partition("=")
        if nome != parametro:
            continue
        if igual:
            return valor if valor != "" else None
        if i + 1 < len(argv) and argv[i + 1] != "" and \
                not _reservado(argv[i + 1]):
            return argv[i + 1]
        return None
    return None


def _primeiro_da_config(argv, chave):
    caminho_config = _primeiro_valor(argv, "--config")
    if not caminho_config:
        return None, None
    try:
        caminho = _absoluto(caminho_config, os.getcwd())
        bruto = _ler_bytes_limitado(caminho, LIMITE_BYTES_JSON)
        pares = json.loads(bruto.decode("utf-8"),
                           object_pairs_hook=lambda p: p)
        if isinstance(pares, list):
            for nome, valor in pares:
                if nome == chave and isinstance(valor, str) \
                        and valor != "":
                    return valor, caminho
    except Exception:
        return None, None
    return None, None


def extrair_fuso(argv):
    valor = _primeiro_valor(argv, "--fuso")
    if valor:
        return valor
    valor, _caminho = _primeiro_da_config(argv, "fuso")
    return valor


def extrair_log(argv):
    """Destino do log mesmo com argumento/config inválido (best-effort).

    Só extrai o destino candidato; quem decide se pode escrever é
    main: ambiguidade de invocação (repetido, duplicada,
    desconhecido, valor ausente) é fail-closed e nenhuma linha é
    escrita, nem neste destino. --log sem valor nunca cai para o
    log da config: main trata como valor ausente antes daqui.
    """
    valor = _primeiro_valor(argv, "--log")
    if valor:
        return _absoluto(valor, os.getcwd())
    valor, caminho = _primeiro_da_config(argv, "log")
    if valor:
        return _absoluto(valor, os.path.dirname(
            os.path.realpath(caminho)))
    return None


def extrair_base(argv):
    """Destino da base mesmo com argumento/config inválido (best-effort)."""
    valor = _primeiro_valor(argv, "--base")
    if valor:
        return _absoluto(valor, os.getcwd())
    valor, caminho = _primeiro_da_config(argv, "base")
    if valor:
        return _absoluto(valor, os.path.dirname(
            os.path.realpath(caminho)))
    return None


FUSO_NAO_INFORMADO = "não informado"


def _rotulo(valor):
    # Rótulo de tz= no log/dono: nenhum delimitador do formato
    # (espaço, =, aspas, quebra) aparece cru — fora de
    # [A-Za-z0-9_+./-], cada caractere vira %XX (UTF-8).
    texto = re.sub(r"\s+", "_", sanitizar(str(valor)))
    return "".join(
        c if re.fullmatch(r"[A-Za-z0-9_+./-]", c)
        else "".join(f"%{b:02X}" for b in c.encode("utf-8"))
        for c in texto)


def carimbo(destinos):
    """(iso, rótulo do fuso, erro) no fuso aprovado.

    O literal "não informado" é o ramo fechado sem fuso governante:
    leitura do relógio local sem deslocamento, rótulo não-informado,
    sem erro — nunca UTC nem IANA presumido. Ausente/inválido é erro
    com carimbo sem deslocamento, também nunca UTC inventado.
    """
    fuso = destinos.get("fuso") if destinos else None
    if fuso == FUSO_NAO_INFORMADO:
        return (datetime.datetime.now().isoformat(timespec="seconds"),
                "not-informed", None)
    if not fuso:
        return (datetime.datetime.now().isoformat(timespec="seconds"),
                "missing", ErroColeta("missing_timezone"))
    try:
        from zoneinfo import ZoneInfo
        zona = ZoneInfo(fuso)
    except Exception:
        # Ramo nomeado sem-tzdata: sistema sem base de fusos local não
        # transforma fuso IANA válido em FALHA permanente. Com tzdata
        # presente e nome ausente dela, é fuso inválido de verdade.
        zonas = set()
        try:
            from zoneinfo import available_timezones
            zonas = available_timezones()
        except Exception:
            zonas = set()
        forma_iana = bool(re.fullmatch(
            r"[A-Za-z][A-Za-z0-9_+-]*(/[A-Za-z0-9_+-]+)+", fuso)) \
            or fuso in _FUSOS_SEM_BARRA
        if forma_iana and (not zonas or fuso in zonas):
            return (datetime.datetime.now().isoformat(timespec="seconds"),
                    f"{_rotulo(fuso)}-no-tzdata", None)
        return (datetime.datetime.now().isoformat(timespec="seconds"),
                _rotulo(fuso),
                ErroColeta("invalid_timezone", fuso))
    return (datetime.datetime.now(zona).isoformat(timespec="seconds"),
            fuso, None)


def _fsync_pasta(pasta):
    # Durabilidade do rename/criacao: fsync do diretorio depois
    # da troca; sistema que nao permite e limite declarado na
    # docstring, nunca promessa maior que a escrita. A abertura
    # da pasta e O_NONBLOCK + fstat de diretorio: pai FIFO
    # plantado nunca pendura o fsync. Aceita fd ja fixado.
    if isinstance(pasta, int):
        try:
            os.fsync(pasta)
        except OSError:
            pass
        return
    try:
        fd_pasta = _abrir_pasta(pasta)
    except OSError:
        return
    try:
        os.fsync(fd_pasta)
    except OSError:
        pass
    finally:
        os.close(fd_pasta)


def _trocar_temporario(fd_pasta, temporario, nome_alvo, info,
                       identidade_temp):
    """Troca temporario->alvo conferindo identidade pelo fd:
    alvo novo por link exclusivo (falha se nascer outro no
    meio), alvo existente por exchange atomico renameat2 onde
    o sistema oferece, senao replace com limite declarado na
    docstring. Identidade do alvo conferida depois; divergiu,
    desfaz o que der e falha declarada."""
    if info is None:
        os.link(temporario, nome_alvo, src_dir_fd=fd_pasta,
                dst_dir_fd=fd_pasta)
        atual = os.stat(nome_alvo, dir_fd=fd_pasta,
                        follow_symlinks=False)
        if (atual.st_dev, atual.st_ino) != identidade_temp:
            try:
                os.unlink(nome_alvo, dir_fd=fd_pasta)
            except OSError:
                pass
            raise ErroColeta("coincident_destinations", nome_alvo)
        nome_temp = os.stat(temporario, dir_fd=fd_pasta,
                            follow_symlinks=False)
        if (nome_temp.st_dev, nome_temp.st_ino) == \
                identidade_temp:
            os.unlink(temporario, dir_fd=fd_pasta)
        return
    trocou = False
    try:
        import ctypes
        libc = ctypes.CDLL(None, use_errno=True)
        renameat2 = getattr(libc, "renameat2", None)
        if renameat2 is not None:
            renameat2.argtypes = [ctypes.c_int, ctypes.c_char_p,
                                  ctypes.c_int, ctypes.c_char_p,
                                  ctypes.c_uint]
            resultado = renameat2(
                fd_pasta, os.fsencode(temporario),
                fd_pasta, os.fsencode(nome_alvo), 2)
            trocou = resultado == 0
    except Exception:
        trocou = False
    if not trocou:
        os.replace(temporario, nome_alvo,
                   src_dir_fd=fd_pasta, dst_dir_fd=fd_pasta)
        atual = os.stat(nome_alvo, dir_fd=fd_pasta,
                        follow_symlinks=False)
        if (atual.st_dev, atual.st_ino) != identidade_temp:
            raise ErroColeta("coincident_destinations", nome_alvo)
        return
    atual = os.stat(nome_alvo, dir_fd=fd_pasta,
                    follow_symlinks=False)
    antigo = os.stat(temporario, dir_fd=fd_pasta,
                     follow_symlinks=False)
    if (atual.st_dev, atual.st_ino) != identidade_temp or \
            (antigo.st_dev, antigo.st_ino) != \
            (info.st_dev, info.st_ino):
        # Troca com nome trocado na janela: desfaz o exchange.
        try:
            import ctypes
            libc = ctypes.CDLL(None, use_errno=True)
            libc.renameat2(fd_pasta, os.fsencode(temporario),
                           fd_pasta, os.fsencode(nome_alvo), 2)
        except Exception:
            pass
        raise ErroColeta("coincident_destinations", nome_alvo)
    os.unlink(temporario, dir_fd=fd_pasta)


def gravar_atomico(caminho, objeto, proibidos=None, trava=None):
    """Grava sem quebrar symlink nem hardlink, com o pai
    FIXADO por fd (dir_fd) do inicio ao fim.

    Pasta pai inexistente so nasce componente a componente
    por dir_fd depois de fixar/conferir cada ancestral contra
    os proibidos — nunca dentro da trava/proibido. Symlink
    (inclusive pendurado): o alvo e gravado e o link fica.
    Temporario nasce O_EXCL no pai fixado e fica aberto:
    chmod/chown/xattr pelo FD, identidade do nome conferida
    contra o fd antes da troca, troca por link/exchange
    atomico onde o sistema oferece (replace e o limite
    declarado onde nao oferece), identidade do alvo
    conferida depois. Alvo com hardlink: conteudo novo no
    mesmo inode, contencao e identidade reconferidas
    imediatamente antes de truncar — escrita no lugar com
    fsync, limite declarado. Posse da trava, quando dada, e
    reconferida imediatamente antes de truncar/trocar."""
    _conferir_prazo_disparo()
    alvo = os.path.realpath(caminho) if os.path.islink(caminho) \
        else caminho
    proibidos = list(proibidos or [])
    for proibido in proibidos:
        if _mesmo_destino(alvo, proibido) or \
                _dentro(_real(alvo), _real(proibido)):
            raise ErroColeta("coincident_destinations", caminho)
    if _regular(alvo) is False:
        raise ErroColeta("not_regular_file", caminho)
    pasta = os.path.dirname(os.path.abspath(alvo))
    nome_alvo = os.path.basename(alvo)
    try:
        fd_pasta = _criar_pasta_fixada(pasta, proibidos)
    except ErroColeta:
        raise
    except OSError as exc:
        raise ErroColeta("not_regular_file", caminho) from exc
    temporario = None
    fd_temp = None
    identidade_temp = None
    try:
        for proibido in proibidos:
            if _fd_dentro_de(fd_pasta, proibido, pasta):
                raise ErroColeta("coincident_destinations",
                                 caminho)
            pai_proibido = os.path.dirname(
                os.path.abspath(_real(proibido)))
            if os.path.basename(_real(proibido)).casefold() == \
                    nome_alvo.casefold() and \
                    _identidade(pai_proibido) == \
                    _identidade_fd(fd_pasta):
                raise ErroColeta("coincident_destinations",
                                 caminho)
        dados = json.dumps(objeto, ensure_ascii=False, indent=1,
                           sort_keys=True).encode("utf-8")
        for _tentativa in range(100):
            temporario = ".coleta-" + secrets.token_hex(8) + ".tmp"
            try:
                fd_temp = os.open(
                    temporario,
                    os.O_RDWR | os.O_CREAT | os.O_EXCL
                    | getattr(os, "O_NOFOLLOW", 0)
                    | getattr(os, "O_NONBLOCK", 0),
                    0o600, dir_fd=fd_pasta)
                break
            except FileExistsError:
                continue
        else:
            raise ErroColeta("pending_write_failed", caminho)
        info_temp = os.fstat(fd_temp)
        if not stat.S_ISREG(info_temp.st_mode):
            raise ErroColeta("not_regular_file", caminho)
        identidade_temp = (info_temp.st_dev, info_temp.st_ino)
        escritos = 0
        while escritos < len(dados):
            n = os.write(fd_temp, dados[escritos:])
            if not n:
                raise OSError("short write")
            escritos += n
        os.fsync(fd_temp)
        try:
            info = os.stat(nome_alvo, dir_fd=fd_pasta,
                           follow_symlinks=False)
        except OSError:
            info = None
        if info is not None and stat.S_ISLNK(info.st_mode):
            raise ErroColeta("coincident_destinations", caminho)
        if info is not None and not stat.S_ISREG(info.st_mode):
            raise ErroColeta("not_regular_file", caminho)
        if info is not None and info.st_nlink > 1:
            fd_destino = os.open(
                nome_alvo, os.O_RDWR
                | getattr(os, "O_NOFOLLOW", 0)
                | getattr(os, "O_NONBLOCK", 0),
                dir_fd=fd_pasta)
            try:
                info_destino = os.fstat(fd_destino)
                identidades_proibidas = {
                    _identidade(p) for p in proibidos}
                # Reconferir contencao, identidade e posse no
                # ultimo instante antes de truncar.
                for proibido in proibidos:
                    if _fd_dentro_de(fd_pasta, proibido, pasta):
                        raise ErroColeta(
                            "coincident_destinations", caminho)
                if trava is not None and \
                        not trava._posse_conferida():
                    raise ErroColeta("lock_held", caminho)
                _conferir_prazo_disparo()
                if (info_destino.st_dev, info_destino.st_ino) != \
                        (info.st_dev, info.st_ino) or \
                        (info_destino.st_dev,
                         info_destino.st_ino) in \
                        identidades_proibidas:
                    raise ErroColeta(
                        "coincident_destinations", caminho)
                os.lseek(fd_temp, 0, os.SEEK_SET)
                os.lseek(fd_destino, 0, os.SEEK_SET)
                while True:
                    bloco = os.read(fd_temp, 65536)
                    if not bloco:
                        break
                    escritos = 0
                    while escritos < len(bloco):
                        n = os.write(fd_destino, bloco[escritos:])
                        if not n:
                            raise OSError("short write")
                        escritos += n
                os.ftruncate(fd_destino, len(dados))
                os.fsync(fd_destino)
            finally:
                os.close(fd_destino)
            nome_temp = os.stat(temporario, dir_fd=fd_pasta,
                                follow_symlinks=False)
            if (nome_temp.st_dev, nome_temp.st_ino) == \
                    identidade_temp:
                os.unlink(temporario, dir_fd=fd_pasta)
            temporario = None
        else:
            if info is not None:
                # Modo/dono/xattr pelo FD do temporario, nunca
                # pelo nome (nome trocado nao recebe chmod de
                # protegido nem vira o alvo no escuro).
                os.fchmod(fd_temp, stat.S_IMODE(info.st_mode))
                try:
                    os.fchown(fd_temp, info.st_uid, info.st_gid)
                except OSError:
                    pass
                try:
                    fd_alvo = os.open(
                        nome_alvo, os.O_RDONLY
                        | getattr(os, "O_NOFOLLOW", 0)
                        | getattr(os, "O_NONBLOCK", 0),
                        dir_fd=fd_pasta)
                    try:
                        if _identidade_fd(fd_alvo) == \
                                (info.st_dev, info.st_ino):
                            for nome_x in os.listxattr(fd_alvo):
                                os.setxattr(
                                    fd_temp, nome_x,
                                    os.getxattr(fd_alvo, nome_x))
                    finally:
                        os.close(fd_alvo)
                except (OSError, AttributeError):
                    pass
            # Ultimo instante: nome do temporario ainda e o fd,
            # alvo ainda e o conferido, pai fora do proibido,
            # posse da trava viva, prazo do disparo vigente.
            nome_temp = os.stat(temporario, dir_fd=fd_pasta,
                                follow_symlinks=False)
            if (nome_temp.st_dev, nome_temp.st_ino) != \
                    identidade_temp:
                raise ErroColeta("coincident_destinations",
                                 caminho)
            if info is not None:
                atual = os.stat(nome_alvo, dir_fd=fd_pasta,
                                follow_symlinks=False)
                if (atual.st_dev, atual.st_ino) != \
                        (info.st_dev, info.st_ino):
                    raise ErroColeta(
                        "coincident_destinations", caminho)
            for proibido in proibidos:
                if _fd_dentro_de(fd_pasta, proibido, pasta):
                    raise ErroColeta(
                        "coincident_destinations", caminho)
            if trava is not None and not trava._posse_conferida():
                raise ErroColeta("lock_held", caminho)
            _conferir_prazo_disparo()
            _trocar_temporario(fd_pasta, temporario, nome_alvo,
                               info, identidade_temp)
            temporario = None
            _fsync_pasta(fd_pasta)
    except BaseException:
        if temporario is not None and identidade_temp is not None:
            # So apaga o temporario se o nome ainda for o nosso
            # fd; nome trocado e de outro, nunca apagado.
            try:
                nome_temp = os.stat(temporario, dir_fd=fd_pasta,
                                    follow_symlinks=False)
                if (nome_temp.st_dev, nome_temp.st_ino) == \
                        identidade_temp:
                    os.unlink(temporario, dir_fd=fd_pasta)
            except OSError:
                pass
        raise
    finally:
        if fd_temp is not None:
            os.close(fd_temp)
        os.close(fd_pasta)



def _renomear_sem_substituir(fd_pasta, origem, destino):
    """Rename dentro do pai fixado sem substituir destino
    existente: renameat2 RENAME_NOREPLACE (Linux),
    renameatx_np RENAME_EXCL (macOS) ou rename do Windows
    (nunca substitui diretorio existente). Destino ocupado
    levanta FileExistsError sem tocar no ocupante."""
    import ctypes
    import errno as _errno
    libc = ctypes.CDLL(None, use_errno=True)
    renameat2 = getattr(libc, "renameat2", None)
    if renameat2 is not None:
        renameat2.argtypes = [ctypes.c_int, ctypes.c_char_p,
                              ctypes.c_int, ctypes.c_char_p,
                              ctypes.c_uint]
        resultado = renameat2(fd_pasta, os.fsencode(origem),
                              fd_pasta, os.fsencode(destino), 1)
        if resultado == 0:
            return
        erro = ctypes.get_errno()
        if erro in (_errno.EEXIST, _errno.ENOTEMPTY):
            raise FileExistsError(erro, "destination exists",
                                  destino)
        if erro not in (_errno.ENOSYS, _errno.EINVAL):
            raise OSError(erro, os.strerror(erro), destino)
    renameatx = getattr(libc, "renameatx_np", None)
    if renameatx is not None:
        renameatx.argtypes = [ctypes.c_int, ctypes.c_char_p,
                              ctypes.c_int, ctypes.c_char_p,
                              ctypes.c_uint]
        resultado = renameatx(fd_pasta, os.fsencode(origem),
                              fd_pasta, os.fsencode(destino), 4)
        if resultado == 0:
            return
        erro = ctypes.get_errno()
        if erro in (_errno.EEXIST, _errno.ENOTEMPTY):
            raise FileExistsError(erro, "destination exists",
                                  destino)
        raise OSError(erro, os.strerror(erro), destino)
    if sys.platform == "win32":
        os.rename(origem, destino, src_dir_fd=fd_pasta,
                  dst_dir_fd=fd_pasta)
        return
    # Sem rename sem-substituir no sistema: conferir ausencia
    # e renomear no pai fixado; janela residual declarada na
    # docstring (identidade conferida depois, divergencia
    # falha sem escrever dono na vitima).
    try:
        os.stat(destino, dir_fd=fd_pasta, follow_symlinks=False)
    except FileNotFoundError:
        pass
    else:
        raise FileExistsError("destination exists")
    os.rename(origem, destino, src_dir_fd=fd_pasta,
              dst_dir_fd=fd_pasta)


class Trava:
    """Trava de diretório ao lado da base; nunca roubada pelo script."""

    def __init__(self, base, modo, destinos=None):
        self.caminho = base + ".lock"
        self.modo = modo
        self.destinos = destinos or {}
        self.adquirida = False
        self._parar_heartbeat = threading.Event()
        self._fio_heartbeat = None
        self._inicio = None
        # Token único de posse: só é gerado depois de o
        # diretório da trava existir e só vale depois de o
        # dono.txt inicial existir (criação exclusiva).
        # Renovar/soltar só com o token conferido no dono.txt e
        # as identidades do diretório e do dono.txt iguais às da
        # aquisição — nunca escrever dono.txt alheio nem remover
        # trava alheia.
        self._token = None
        self._identidade_trava = None
        self._identidade_dono = None
        self._posse_perdida = False
        # Pasta pai e diretorio da trava fixados por fd na
        # aquisicao: criar/renovar/remover o dono e remover a
        # trava so por dir_fd, nunca pelo caminho trocado.
        self._fd_pasta = None
        self._fd_trava = None

    def _posse_conferida(self):
        if self._posse_perdida:
            return False
        if not self.adquirida or not self._token or \
                os.path.islink(self.caminho):
            return False
        if _identidade(self.caminho, seguir=False) != \
                self._identidade_trava:
            return False
        if self._fd_trava is not None:
            # Identidade do diretorio fixado e do nome na
            # pasta pai fixada conferem com a aquisicao;
            # divergiu (renomeado/trocado), posse perdida sem
            # tocar na trava vitima que ocupou o caminho.
            try:
                if _identidade_fd(self._fd_trava) != \
                        self._identidade_trava:
                    return False
                if self._fd_pasta is not None:
                    info_nome = os.stat(
                        os.path.basename(self.caminho),
                        dir_fd=self._fd_pasta,
                        follow_symlinks=False)
                    if (info_nome.st_dev, info_nome.st_ino) != \
                            self._identidade_trava:
                        return False
            except OSError:
                return False
        dono = os.path.join(self.caminho, "dono.txt")
        if self._fd_trava is None and os.path.islink(dono):
            return False
        try:
            # O_NONBLOCK + fstat: dono.txt trocado por FIFO na
            # corrida nunca pendura a conferência de posse.
            # Com fd fixado, abre so dentro da trava da
            # aquisicao (dir_fd), nunca na vitima do caminho.
            if self._fd_trava is not None:
                fd, info = _abrir_regular(
                    "dono.txt",
                    os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0),
                    dir_fd=self._fd_trava)
            else:
                fd, info = _abrir_regular(
                    dono,
                    os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
        except OSError:
            return False
        if self._identidade_dono is not None and \
                (info.st_dev, info.st_ino) != self._identidade_dono:
            os.close(fd)
            return False
        with os.fdopen(fd, "rb") as f:
            conteudo = f.read(65536).decode("utf-8", "replace")
        return f"token={self._token}" in conteudo.split()

    def _gravar_dono(self, primeira=False):
        if not primeira and not self._posse_conferida():
            raise OSError("lock ownership lost")
        iso, rotulo, _erro = carimbo(self.destinos)
        if self._inicio is None:
            self._inicio = iso
        texto = (f"pid={os.getpid()} mode={self.modo} "
                 f"start={self._inicio} heartbeat={iso} "
                 f"tz={rotulo} token={self._token}\n")
        dono = os.path.join(self.caminho, "dono.txt")
        # Criar/renovar so dentro do diretorio fixado na
        # aquisicao (dir_fd): caminho trocado nao recebe
        # dono nosso nem tem o dono dela truncado.
        nome_dono = "dono.txt" if self._fd_trava is not None \
            else dono
        if primeira:
            # Criação exclusiva dentro do diretório recém-criado:
            # dono.txt já presente é plantado/corrida (hardlink
            # para protegido incluído) — nunca truncar nem
            # escrever através; a aquisição falha declarada.
            fd, info = _abrir_regular(
                nome_dono, os.O_WRONLY | os.O_CREAT | os.O_EXCL
                | getattr(os, "O_NOFOLLOW", 0),
                dir_fd=self._fd_trava)
            self._identidade_dono = (info.st_dev, info.st_ino)
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(texto)
                f.flush()
                os.fsync(f.fileno())
            return
        # Renovação sem O_CREAT nem O_TRUNC na abertura: confere
        # tipo e identidade pelo fd antes de truncar — dono
        # trocado (FIFO, hardlink plantado, outro inode) nunca é
        # truncado nem escrito.
        fd, info = _abrir_regular(
            nome_dono, os.O_WRONLY
            | getattr(os, "O_NOFOLLOW", 0),
            dir_fd=self._fd_trava)
        if self._identidade_dono is not None and \
                (info.st_dev, info.st_ino) != self._identidade_dono:
            os.close(fd)
            raise OSError("lock owner identity changed")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.truncate(0)
            f.write(texto)
            f.flush()
            os.fsync(f.fileno())

    def _renovar_heartbeat(self):
        # Coleta longa (URL lenta, muitos itens) renova o heartbeat
        # a cada 30 s: trava viva nunca parece órfã por duração.
        while not self._parar_heartbeat.wait(30):
            if not self.adquirida or os.path.islink(self.caminho):
                return
            try:
                self._gravar_dono()
            except OSError:
                # Heartbeat falhou: posse perdida marcada; toda
                # escrita seguinte reconfere e nao sai.
                self._posse_perdida = True
                return

    def adquirir(self):
        _conferir_prazo_disparo()
        pasta = os.path.dirname(os.path.abspath(self.caminho))
        proibidos = [self.destinos.get(chave) for chave in
                     ("superficies", "log", "config")]
        proibidos = [x for x in proibidos if x]
        proibidos.append(os.path.abspath(__file__))
        # Pai so nasce componente a componente conferido. A
        # trava nasce como pasta temporaria unica no pai
        # fixado, com dono criado dentro do diretorio fixado,
        # e so entao e renomeada SEM SUBSTITUIR para o nome da
        # trava: identidade da aquisicao e a do diretorio
        # criado, nunca a de uma vitima que ocupou o caminho
        # na corrida — destino ocupado falha sem efeito nela.
        # Pai e trava ficam fixados por fd durante a posse.
        # Janela de queda nomeada: morto antes do rename,
        # sobra a pasta temporaria .lock.tmp-* com o dono ao
        # lado da base, sem limpeza automatica prometida.
        fd_pasta = _criar_pasta_fixada(pasta, proibidos)
        nome_trava = os.path.basename(self.caminho)
        nome_temp = None
        fd_trava = None
        identidade = None

        def _limpar_temp():
            try:
                if fd_trava is not None and \
                        self._identidade_dono is not None:
                    info_dono = os.stat(
                        "dono.txt", dir_fd=fd_trava,
                        follow_symlinks=False)
                    if (info_dono.st_dev, info_dono.st_ino) == \
                            self._identidade_dono:
                        os.unlink("dono.txt", dir_fd=fd_trava)
                if nome_temp is not None:
                    info_nome = os.stat(
                        nome_temp, dir_fd=fd_pasta,
                        follow_symlinks=False)
                    if identidade is None or \
                            (info_nome.st_dev,
                             info_nome.st_ino) == identidade:
                        os.rmdir(nome_temp, dir_fd=fd_pasta)
            except OSError:
                pass

        try:
            for _tentativa in range(100):
                nome_temp = (nome_trava + ".tmp-"
                             + secrets.token_hex(8))
                try:
                    os.mkdir(nome_temp, dir_fd=fd_pasta)
                    break
                except FileExistsError:
                    continue
            else:
                raise OSError("lock temp name exhausted")
            fd_trava = os.open(
                nome_temp,
                os.O_RDONLY | getattr(os, "O_NONBLOCK", 0)
                | getattr(os, "O_DIRECTORY", 0)
                | getattr(os, "O_NOFOLLOW", 0),
                dir_fd=fd_pasta)
            info_trava = os.fstat(fd_trava)
            if not stat.S_ISDIR(info_trava.st_mode):
                raise OSError("lock not a directory")
            identidade = (info_trava.st_dev, info_trava.st_ino)
            info_nome = os.stat(nome_temp, dir_fd=fd_pasta,
                                follow_symlinks=False)
            if (info_nome.st_dev, info_nome.st_ino) != identidade:
                raise OSError("lock identity diverged")
        except OSError:
            _limpar_temp()
            if fd_trava is not None:
                os.close(fd_trava)
            os.close(fd_pasta)
            raise ErroColeta("lock_owner_unwritable",
                             self.caminho)
        self._fd_pasta = fd_pasta
        self._fd_trava = fd_trava
        self._identidade_trava = identidade
        self._token = secrets.token_hex(16)
        try:
            # Dono inicial por criacao exclusiva dentro do
            # diretorio temporario fixado, antes do rename.
            self._gravar_dono(primeira=True)
        except OSError:
            self._token = None
            _limpar_temp()
            self._fechar_fds()
            raise ErroColeta("lock_owner_unwritable",
                             self.caminho)
        try:
            _renomear_sem_substituir(fd_pasta, nome_temp,
                                     nome_trava)
        except FileExistsError:
            # Trava existente/vitima no caminho: limpar so a
            # temporaria propria e falhar pela idade dela,
            # sem tocar no ocupante.
            self._token = None
            _limpar_temp()
            self._fechar_fds()
            try:
                mtimes = [os.lstat(self.caminho).st_mtime]
                try:
                    mtimes.append(os.lstat(os.path.join(
                        self.caminho, "dono.txt")).st_mtime)
                except OSError:
                    pass
                idade = datetime.datetime.now().timestamp() \
                    - max(mtimes)
            except OSError:
                idade = 0
            if idade > TRAVA_OBSOLETA_SEGUNDOS:
                raise ErroColeta("lock_stale", self.caminho)
            raise ErroColeta("lock_held", self.caminho)
        except OSError:
            self._token = None
            _limpar_temp()
            self._fechar_fds()
            raise ErroColeta("lock_owner_unwritable",
                             self.caminho)
        self.adquirida = True
        if not self._posse_conferida():
            # Identidade divergiu depois do rename: falhar
            # sem escrever nem remover pelo caminho trocado.
            self.adquirida = False
            self._token = None
            self._fechar_fds()
            raise ErroColeta("lock_owner_unwritable",
                             self.caminho)
        self._fio_heartbeat = threading.Thread(
            target=self._renovar_heartbeat, daemon=True)
        self._fio_heartbeat.start()

    def _fechar_fds(self):
        for atributo in ("_fd_trava", "_fd_pasta"):
            fd = getattr(self, atributo)
            if fd is not None:
                try:
                    os.close(fd)
                except OSError:
                    pass
                setattr(self, atributo, None)

    def liberar(self):
        if not self.adquirida:
            return
        self.adquirida = False
        self._parar_heartbeat.set()
        # Corrida fechada: esperar o fio de heartbeat terminar
        # ANTES de remover dono.txt/trava — sem o join, o fio podia
        # regravar dono.txt depois do unlink e deixar trava órfã
        # com dono fresco de processo já encerrado.
        fio = self._fio_heartbeat
        if fio is not None and fio is not threading.current_thread():
            fio.join(timeout=35)
        self._fio_heartbeat = None
        try:
            # Soltar só a própria trava: token e identidade
            # conferidos; posse perdida/trocada = não tocar em
            # nada (a vitima do caminho fica intacta).
            self.adquirida = True  # _posse_conferida exige adquirida
            posse = self._posse_conferida()
            self.adquirida = False
            if not posse:
                return
            # Ordem escrita de soltar, tudo por dir_fd fixado:
            # reconferir a identidade do diretório, remover o
            # dono.txt só com a identidade da aquisição pelo
            # fd da trava, reconferir o nome no pai fixado e só
            # então remover o diretório pelo pai fixado.
            # Divergiu: parar sem tocar no que restou.
            if self._fd_trava is not None:
                try:
                    info_dono = os.stat(
                        "dono.txt", dir_fd=self._fd_trava,
                        follow_symlinks=False)
                except OSError:
                    return
                if self._identidade_dono is not None and \
                        (info_dono.st_dev, info_dono.st_ino) != \
                        self._identidade_dono:
                    return
                try:
                    os.unlink("dono.txt", dir_fd=self._fd_trava)
                except OSError:
                    return
                if self._fd_pasta is not None:
                    try:
                        info_nome = os.stat(
                            os.path.basename(self.caminho),
                            dir_fd=self._fd_pasta,
                            follow_symlinks=False)
                        if (info_nome.st_dev,
                                info_nome.st_ino) != \
                                self._identidade_trava:
                            return
                        os.rmdir(os.path.basename(self.caminho),
                                 dir_fd=self._fd_pasta)
                    except OSError:
                        pass
                return
            dono = os.path.join(self.caminho, "dono.txt")
            if _identidade(self.caminho, seguir=False) != \
                    self._identidade_trava:
                return
            if self._identidade_dono is not None and \
                    _identidade(dono, seguir=False) != \
                    self._identidade_dono:
                return
            try:
                os.unlink(dono)
            except OSError:
                return
            if _identidade(self.caminho, seguir=False) != \
                    self._identidade_trava:
                return
            try:
                os.rmdir(self.caminho)
            except OSError:
                pass
        finally:
            self._fechar_fds()


def coletar(destinos, prazo_coleta=None):
    """(atual, falhados, problemas) — assinatura de cada item
    legivel. Prazo total de 900 s desde o inicio da coleta
    (leitura de superficies, duplicado, assinatura de arquivo
    e DNS/open/leitura de URL dentro dele)."""
    if prazo_coleta is None:
        prazo_coleta = time.monotonic() + PRAZO_COLETA_SEGUNDOS
    arquivos, urls = validar_superficies(
        _ler_json_limitado(destinos["superficies"]))
    atual, falhados, problemas = {}, set(), []
    # Autorreferência: base, pendente, log, trava e dono.txt mudam a
    # cada disparo; monitorá-los geraria novidade perpétua. FALHA
    # nomeando o item. Comparação por identidade (dev+inode):
    # hardlink para dono.txt/trava/base/pendente/log, symlink e
    # caixa contam como o derivado, não só contenção de caminho.
    proibidos = [destinos["base"],
                 destinos["base"] + ".pendente.json",
                 destinos["log"],
                 destinos["base"] + ".lock",
                 os.path.join(destinos["base"] + ".lock", "dono.txt")]
    trava_real = _real(destinos["base"] + ".lock")
    # Duplicado resolvido em tempo linear: identidade (dev+inode)
    # e caminho real NFC em tabelas hash; caixa so confirma com
    # _mesmo_destino nos poucos candidatos de mesmo casefold —
    # nunca comparacao par a par de todos os itens.
    por_identidade = {}
    por_caminho = {}
    por_caixa = {}
    for item in arquivos:
        if time.monotonic() > prazo_coleta:
            raise ErroColeta("unreadable_file",
                             "collection_deadline")
        caminho_item = item if os.path.isabs(item) else os.path.join(
            destinos["raiz_estado"], item)
        caminho_resolvido = _real(caminho_item)
        if _algum_mesmo(caminho_item, proibidos) or \
                _dentro(caminho_resolvido, trava_real):
            raise ErroColeta("self_referential_item", item)
        identidade = _identidade(caminho_item)
        chave_caminho = _nfc(caminho_resolvido)
        outro = None
        if identidade is not None and identidade in por_identidade:
            outro = por_identidade[identidade]
        elif chave_caminho in por_caminho:
            outro = por_caminho[chave_caminho]
        else:
            # Caixa sem par-a-par: no maximo os representantes
            # do grupo (primeiro, primeiro existente, primeiro
            # inexistente) — grupo enorme de variantes de caixa
            # continua linear.
            for outro_item, outro_caminho in por_caixa.get(
                    chave_caminho.casefold(), []):
                if _mesmo_destino(caminho_item, outro_caminho):
                    outro = outro_item
                    break
        if outro is not None:
            raise ErroColeta(
                "duplicate_resolved_item", f"{outro}|{item}")
        if identidade is not None:
            por_identidade[identidade] = item
        por_caminho[chave_caminho] = item
        representantes = por_caixa.setdefault(
            chave_caminho.casefold(), [])
        existe = os.path.lexists(caminho_item)
        if not representantes:
            representantes.append((item, caminho_item))
        elif existe and all(
                not os.path.lexists(c) for _i, c in representantes):
            representantes.append((item, caminho_item))
        elif not existe and all(
                os.path.lexists(c) for _i, c in representantes):
            representantes.append((item, caminho_item))
    # Prazo total fechado da coleta inteira, desde o inicio:
    # vencido, item restante e FALHA declarada sem coletar —
    # coleta enorme sempre termina, nunca pendura sem limite.
    for item in arquivos:
        chave = _chave_arquivo(item)
        caminho = item if os.path.isabs(item) else os.path.join(
            destinos["raiz_estado"], item)
        if time.monotonic() > prazo_coleta:
            falhados.add(chave)
            problemas.append(
                f"FALHA reason=unreadable_file item={_q(chave)} "
                f"detail={_q('collection_deadline')}")
            continue
        try:
            atual[chave] = assinatura_arquivo(caminho,
                                              prazo_coleta)
        except ErroColeta as exc:
            falhados.add(chave)
            detalhe = (f" detail={_q(exc.detalhe)}"
                       if exc.detalhe else "")
            problemas.append(
                f"FALHA reason={exc.codigo} item={_q(chave)}"
                + detalhe)
        except Exception as exc:
            falhados.add(chave)
            problemas.append(
                f"FALHA reason=unreadable_file item={_q(chave)} "
                f"detail={_q(_detalhe_excecao(exc))}")
    for url in urls:
        chave = f"url:{mascarar_url(url)}"
        if time.monotonic() > prazo_coleta:
            falhados.add(chave)
            problemas.append(
                f"FALHA reason=url_not_collected item={_q(chave)} "
                f"detail={_q('collection_deadline')}")
            continue
        try:
            atual[chave] = assinatura_url(url, prazo_coleta)
        except ErroColeta as exc:
            falhados.add(chave)
            problemas.append(
                f"FALHA reason={exc.codigo} item={_q(chave)}")
        except Exception as exc:
            falhados.add(chave)
            status = getattr(exc, "code", None)
            detalhe = f"{type(exc).__name__}:{status}" if status \
                else _detalhe_excecao(exc)
            problemas.append(
                f"FALHA reason=url_not_collected item={_q(chave)} "
                f"detail={_q(detalhe)}")
    return atual, falhados, problemas


def ler_json_opcional(caminho, validador, rotulo):
    if not os.path.exists(caminho):
        return None
    try:
        return validador(_ler_json_limitado(caminho))
    except ErroColeta:
        raise
    except Exception as exc:
        raise ErroColeta("invalid_state_file",
                         f"{rotulo}:{_detalhe_excecao(exc)}")


def _linha_novidade(codigo, chave=None):
    texto = f"NOVIDADE reason={codigo}"
    if chave is not None:
        texto += f" item={_q(chave)}"
    return texto


def novidades_de(anterior, atual, falhados):
    linhas, removidos = [], []
    for chave, valor in sorted(atual.items()):
        if chave not in anterior:
            linhas.append(("new_item", chave))
        elif anterior[chave] != valor:
            linhas.append(("changed", chave))
    for chave in sorted(anterior):
        if chave not in atual and chave not in falhados:
            removidos.append(chave)
            linhas.append(("removed_item", chave))
    return linhas, removidos



def _imprimir_erro(exc):
    if isinstance(exc, ErroColeta):
        print(exc.linha())
    else:
        print(f"FALHA reason=unexpected_error "
              f"detail={_q(_detalhe_excecao(exc))}")


def _remover_pendente(pendente_caminho, trava=None):
    """Remove o pendente; falha de remocao e declarada (False),
    nunca engolida atras de SEM_NOVIDADE/BASE_CONFIRMADA.
    Posse da trava reconferida imediatamente antes de
    remover, em todo modo (coleta, confirmacao e
    restabelecimento): sem trava ou posse perdida, nada e
    removido. Remocao pelo pai fixado por fd (dir_fd)."""
    if trava is None or not trava._posse_conferida():
        return False
    pasta = os.path.dirname(os.path.abspath(pendente_caminho))
    try:
        fd_pasta = _abrir_pasta(pasta)
    except OSError:
        return False
    try:
        if not trava._posse_conferida():
            return False
        try:
            os.unlink(os.path.basename(pendente_caminho),
                      dir_fd=fd_pasta)
            return True
        except FileNotFoundError:
            return True
        except OSError:
            return False
    finally:
        os.close(fd_pasta)


def executar(destinos, prazo_disparo=None):
    modo = ("confirm" if destinos["confirmar"]
            else "restore" if destinos["restabelecer"] else "collect")
    base = destinos["base"]
    pendente_caminho = base + ".pendente.json"
    _comuns = [destinos["superficies"], destinos["log"],
               base + ".lock",
               os.path.join(base + ".lock", "dono.txt"),
               os.path.abspath(__file__)]
    if destinos.get("config"):
        _comuns.append(destinos["config"])
    proibidos_pendente = _comuns + [base]
    proibidos_base = _comuns + [pendente_caminho]
    trava = Trava(base, modo, destinos)
    try:
        trava.adquirir()
    except Exception as exc:
        _imprimir_erro(exc)
        return 2
    try:
        try:
            anterior = ler_json_opcional(base, validar_base,
                                         "baseline") or {}
            pendente = ler_json_opcional(pendente_caminho,
                                         validar_pendente,
                                         "pending")
            atual, falhados, problemas = coletar(
                destinos,
                prazo_disparo if prazo_disparo is not None
                else time.monotonic() + PRAZO_COLETA_SEGUNDOS)
        except Exception as exc:
            _imprimir_erro(exc)
            return 2
        linhas, removidos = novidades_de(anterior, atual, falhados)
        linhas_texto = [_linha_novidade(c, k) for c, k in linhas]

        if modo == "collect":
            if problemas or linhas:
                try:
                    gravar_atomico(pendente_caminho,
                                   {"atual": atual, "removidos": removidos},
                                   proibidos_pendente, trava=trava)
                except Exception as exc:
                    print(f"FALHA reason=pending_write_failed "
                          f"detail={_q(_detalhe_excecao(exc))}")
                for linha in problemas + linhas_texto:
                    print(linha)
                return 2
            if pendente is not None and not _remover_pendente(
                    pendente_caminho, trava):
                print("FALHA reason=pending_write_failed "
                      "detail=\"pending_remove_failed\"")
                return 2
            print("SEM_NOVIDADE")
            return 0

        if modo == "confirm":
            if problemas:
                try:
                    gravar_atomico(pendente_caminho,
                                   {"atual": atual, "removidos": removidos},
                                   proibidos_pendente, trava=trava)
                except Exception as exc:
                    print(f"FALHA reason=pending_write_failed "
                          f"detail={_q(_detalhe_excecao(exc))}")
                for linha in problemas + linhas_texto:
                    print(linha)
                print("FALHA reason=confirm_blocked_by_failure")
                return 2
            if not linhas:
                # Sem diferença contra a base (novidade revertida ou
                # pendente sem diferença): nada a confirmar, nenhuma
                # confirmação extra — pendente obsoleto é removido e
                # a saída é SEM_NOVIDADE, nunca BASE_CONFIRMADA nem
                # changed_since_pending.
                if pendente is not None and \
                        not _remover_pendente(pendente_caminho, trava):
                    print("FALHA reason=pending_write_failed "
                          "detail=\"pending_remove_failed\"")
                    return 2
                print("SEM_NOVIDADE")
                return 0
            if pendente is None and linhas:
                print("FALHA reason=confirm_no_pending")
                for linha in linhas_texto:
                    print(linha)
                return 2
            if pendente is not None and (
                    any(atual.get(c) != v
                        for c, v in pendente["atual"].items())
                    or any(c not in pendente["atual"]
                           and anterior.get(c) != v
                           for c, v in atual.items())
                    or sorted(pendente["removidos"]) != sorted(removidos)):
                try:
                    gravar_atomico(pendente_caminho,
                                   {"atual": atual, "removidos": removidos},
                                   proibidos_pendente, trava=trava)
                except Exception as exc:
                    print(f"FALHA reason=pending_write_failed "
                          f"detail={_q(_detalhe_excecao(exc))}")
                for linha in linhas_texto:
                    print(linha)
                print(_linha_novidade("changed_since_pending"))
                return 2
            try:
                gravar_atomico(base, atual, proibidos_base, trava=trava)
                if not _remover_pendente(pendente_caminho, trava):
                    raise OSError("pending_remove_failed")
            except Exception as exc:
                print(f"FALHA reason=baseline_write_failed "
                      f"detail={_q(_detalhe_excecao(exc))}")
                return 2
            print("BASE_CONFIRMADA")
            return 0

        # restore: só os itens próprios declarados são absorvidos
        proprios = set()
        for item in destinos["proprio"]:
            # Item de URL tambem restabelece pelo --proprio,
            # exatamente como esta em "urls" (chave url:
            # mascarada igual a da base); arquivo, pela chave
            # file: mascarada com hash.
            if re.match(r"https?://", item, re.IGNORECASE):
                proprios.add(f"url:{mascarar_url(item)}")
            else:
                proprios.add(_chave_arquivo(item))
        nova_base = dict(anterior)
        absorvidos = []
        for chave in sorted(proprios):
            if chave in atual:
                nova_base[chave] = atual[chave]
                absorvidos.append(chave)
            elif chave in anterior and chave not in falhados:
                del nova_base[chave]
                absorvidos.append(chave)
        desconhecidos = sorted(
            c for c in proprios
            if c not in atual and c not in anterior and c not in falhados)
        if desconhecidos:
            print(f"FALHA reason=own_item_not_monitored "
                  f"detail={_q('|'.join(desconhecidos))}")
            return 2
        externas = [_linha_novidade(c, k) for c, k in linhas
                    if k not in proprios]
        if absorvidos:
            try:
                gravar_atomico(base, nova_base, proibidos_base, trava=trava)
            except Exception as exc:
                print(f"FALHA reason=baseline_write_failed "
                      f"detail={_q(_detalhe_excecao(exc))}")
                return 2
        if problemas or externas:
            restantes = {c: v for c, v in atual.items()
                         if c not in proprios}
            try:
                gravar_atomico(
                    pendente_caminho,
                    {"atual": restantes,
                     "removidos": [r for r in removidos
                                   if r not in proprios]},
                    proibidos_pendente, trava=trava)
            except Exception as exc:
                print(f"FALHA reason=pending_write_failed "
                      f"detail={_q(_detalhe_excecao(exc))}")
            for linha in problemas + externas:
                print(linha)
            # Rótulo exato: external_not_absorbed só havendo
            # novidade externa não absorvida; falha/novidade só
            # do próprio item é own_not_absorbed, nunca external.
            if externas:
                print(_linha_novidade("external_not_absorbed"))
            else:
                print(_linha_novidade("own_not_absorbed"))
            return 2
        if pendente is not None and not _remover_pendente(
                pendente_caminho, trava):
            print("FALHA reason=pending_write_failed "
                  "detail=\"pending_remove_failed\"")
            return 2
        print("BASE_RESTABELECIDA")
        return 0
    finally:
        trava.liberar()


def _extrair_caminho(argv, parametro, chave_config):
    valor = _primeiro_valor(argv, parametro)
    if valor:
        return _absoluto(valor, os.getcwd())
    valor, caminho = _primeiro_da_config(argv, chave_config)
    if valor:
        return _absoluto(valor, os.path.dirname(
            os.path.realpath(caminho)))
    return None


def _protegidos_do_log(argv, destinos):
    """Tudo que o log NUNCA pode sobrescrever, por qualquer apelido
    (symlink, hardlink, caixa): base, pendente, trava e dono,
    superficies, config, o próprio script e cada arquivo
    monitorado. Vale também quando outro argumento é inválido e
    os destinos não resolveram: extrai dos argumentos/config.

    FAIL-CLOSED: devolve None quando a lista NÃO pode ser
    enumerada por completo — superficies não extraível, ilegível,
    JSON quebrado, FIFO/não regular, acima do limite, objeto sem
    "arquivos" lista de textos não vazios, base não extraível ou
    raiz desconhecida para item relativo. Quem chama, com None,
    NÃO escreve log nenhum nessa rodada: escrever sem conferir
    corromperia o monitorado que não deu para enumerar."""
    protegidos = []
    base = (destinos.get("base") if destinos else None) \
        or extrair_base(argv)
    if not base:
        return None
    protegidos += [base, base + ".pendente.json",
                   base + ".lock",
                   os.path.join(base + ".lock", "dono.txt")]
    superficies = (destinos.get("superficies") if destinos else None) \
        or _extrair_caminho(argv, "--superficies", "superficies")
    if not superficies:
        return None
    protegidos.append(superficies)
    config = (destinos.get("config") if destinos else None)
    if not config:
        valor_config = _primeiro_valor(argv, "--config")
        if valor_config:
            config = _absoluto(valor_config, os.getcwd())
    if config:
        protegidos.append(config)
    protegidos.append(os.path.abspath(__file__))
    raiz = (destinos.get("raiz_estado") if destinos else None) \
        or _extrair_caminho(argv, "--raiz-estado", "raiz_estado")
    try:
        dados = _ler_json_limitado(superficies)
    except Exception:
        return None
    if not isinstance(dados, dict):
        return None
    itens = dados.get("arquivos")
    urls = dados.get("urls")
    if not isinstance(itens, list) or not isinstance(urls, list):
        return None
    # Limite ANTES de enumerar: superficies enorme nao vira
    # lista enorme de protegidos nem comparacao item a item —
    # acima de 10.000 e nao-enumeravel (fail-closed, sem linha
    # de log), igual a ilegivel.
    if len(itens) + len(urls) > LIMITE_ITENS_SUPERFICIES:
        return None
    for item in itens:
        if _PRAZO_DISPARO is not None and \
                time.monotonic() > _PRAZO_DISPARO:
            return None
        if not isinstance(item, str) or not item:
            return None
        if os.path.isabs(item):
            protegidos.append(item)
        elif raiz:
            protegidos.append(os.path.join(raiz, item))
        else:
            return None
    return protegidos

def _config_com_duplicada(argv):
    """True se a config declarada tem chave JSON duplicada qualquer
    (em qualquer nível). Config ilegível/quebrada não é duplicada:
    destino que só ela traria já falha na enumeração."""
    caminho_config = _primeiro_valor(argv, "--config")
    if not caminho_config:
        return False
    try:
        caminho = _absoluto(caminho_config, os.getcwd())
        bruto = _ler_bytes_limitado(caminho, LIMITE_BYTES_JSON)
        duplicada = []

        def _pares(pares):
            vistos = set()
            objeto = {}
            for chave, valor in pares:
                if chave in vistos:
                    duplicada.append(chave)
                vistos.add(chave)
                objeto[chave] = valor
            return objeto

        json.loads(bruto.decode("utf-8"), object_pairs_hook=_pares)
        return bool(duplicada)
    except Exception:
        return False


def _invocacao_ambigua(argv):
    """Ambiguidade que impede enumerar os protegidos do log:
    parâmetro repetido qualquer (exceto --proprio, que acumula),
    flag repetida, argumento desconhecido, valor ausente/vazio ou
    chave duplicada na config. A segunda ocorrência poderia
    apontar para um protegido invisível na primeira — fail-closed:
    nenhuma linha de log em destino nenhum nessa rodada."""
    vistos = set()
    i = 0
    while i < len(argv):
        bruto = argv[i]
        nome, igual, valor_igual = bruto.partition("=")
        if nome in PARAMETROS_FLAG and not igual:
            if nome in vistos:
                return True
            vistos.add(nome)
            i += 1
            continue
        if nome not in PARAMETROS_VALOR:
            return True
        if nome != "--proprio" and nome in vistos:
            return True
        vistos.add(nome)
        if igual:
            if valor_igual == "":
                return True
            i += 1
        else:
            if i + 1 >= len(argv) or argv[i + 1] == "" or \
                    _reservado(argv[i + 1]):
                return True
            i += 2
    return _config_com_duplicada(argv)


def _modo(argv):
    """Modo pelo parser de verdade: modos exclusivos juntos são
    mode=invalid no log, nunca confirm. --confirmar-base/--restabelecer
    só contam em posição de flag; como valor de --proprio (forma
    com igual, ex.: --proprio=--confirmar-base) ou de outro
    parâmetro, são item/valor, nunca o modo da rodada."""
    confirmar = restabelecer = False
    i = 0
    while i < len(argv):
        bruto = argv[i]
        nome, igual, _valor = bruto.partition("=")
        if nome in PARAMETROS_FLAG and not igual:
            if nome == "--confirmar-base":
                confirmar = True
            else:
                restabelecer = True
            i += 1
            continue
        if nome in PARAMETROS_VALOR and not igual:
            i += 2  # pula o valor, mesmo se ele for "--confirmar-base"
            continue
        i += 1
    if confirmar and restabelecer:
        return "invalid"
    return ("confirm" if confirmar
            else "restore" if restabelecer else "collect")


def _falha_log_antes(destinos):
    """Valida o destino do log contra os protegidos ANTES de
    qualquer efeito (trava, pendente, base). Devolve o texto de
    saída FALHA código 2 quando a rodada deve abortar sem executar
    e sem linha de log (casos 4 e 5 dos cinco), ou None quando o
    log pode ser escrito ao final. A falha original é reproduzida
    só com leitura, sem efeito."""
    log = destinos["log"]
    base = destinos["base"]
    protegidos = _protegidos_do_log([], destinos)
    if protegidos is None:
        try:
            validar_superficies(
                _ler_json_limitado(destinos["superficies"]))
            original = "FALHA reason=invalid_surfaces"
        except ErroColeta as exc:
            original = exc.linha()
        except Exception as exc:
            original = (f"FALHA reason=invalid_surfaces "
                        f"detail={_q(_detalhe_excecao(exc))}")
        return ("FALHA reason=log_protected_unenumerable\n"
                + original + "\n")
    dentro_trava = _dentro(_real(log), _real(base + ".lock"))
    if dentro_trava or _algum_mesmo_rapido(log, protegidos):
        original = "FALHA reason=coincident_destinations"
        try:
            arquivos, _urls = validar_superficies(
                _ler_json_limitado(destinos["superficies"]))
            for item in arquivos:
                caminho_item = item if os.path.isabs(item) else \
                    os.path.join(destinos["raiz_estado"], item)
                if _mesmo_destino(log, caminho_item):
                    original = ErroColeta(
                        "self_referential_item", item).linha()
                    break
        except Exception:
            pass
        return "FALHA reason=log_self_referential\n" + original + "\n"
    return None


def _escrever_log(log, linha, protegidos=None, trava=None):
    """Acrescenta UMA linha ao log sem corrida de symlink/
    hardlink e sem pai trocado.

    O pai e FIXADO por fd antes de criar/abrir (O_NONBLOCK +
    fstat de diretorio: pai FIFO nunca pendura) e a contencao
    na trava e conferida pela IDENTIDADE do pai fixado,
    subindo ".." por fd — nao pelo caminho: pai renomeado
    para dentro da trava depois da fixacao continua proibido,
    e pai symlink para a trava e recusado sem criar arquivo
    nenhum dentro dela. A abertura e por dir_fd no pai fixado
    com O_NOFOLLOW|O_NONBLOCK; a identidade do fd aberto e
    conferida contra a do alvo e contra TODOS os protegidos
    antes de escrever — hardlink de protegido plantado na
    corrida vira FALHA sem linha no protegido. Contencao e
    reconferida depois de abrir e antes de escrever.

    Escrita: O_APPEND e escrita ate completar a linha (escrita
    curta continua; write devolvendo 0 e FALHA declarada,
    nunca loop infinito nem linha truncada em silencio).
    Limite declarado: se o sistema devolver escrita parcial,
    a continuacao pode intercalar com a linha de outro
    processo — fsync garante durabilidade do que foi escrito,
    nao atomicidade da linha inteira."""
    alvo = os.path.realpath(log) if os.path.islink(log) else log
    identidade_antes = _identidade(alvo)
    flags = os.O_WRONLY | os.O_APPEND | os.O_CREAT | \
        getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    pasta_alvo = os.path.dirname(os.path.abspath(alvo))
    nome_alvo = os.path.basename(alvo)
    # Pai so nasce componente a componente conferido contra a
    # trava: log dentro da trava nao cria pasta nela.
    fd_pasta = _criar_pasta_fixada(
        pasta_alvo, [trava] if trava else [])
    criado = False
    try:
        if trava and _fd_dentro_de(fd_pasta, trava, pasta_alvo):
            raise OSError("log inside lock")
        try:
            os.stat(nome_alvo, dir_fd=fd_pasta,
                    follow_symlinks=False)
            existia = True
        except OSError:
            existia = False
        fd = os.open(nome_alvo, flags, 0o644, dir_fd=fd_pasta)
        criado = not existia
        try:
            info = os.fstat(fd)
            if not stat.S_ISREG(info.st_mode):
                raise OSError("log not regular")
            if identidade_antes is not None and \
                    (info.st_dev, info.st_ino) != identidade_antes:
                raise OSError("log identity changed")
            identidades_protegidas = set()
            for protegido in protegidos or []:
                for seguir in (True, False):
                    identidade = _identidade(protegido,
                                             seguir=seguir)
                    if identidade is not None:
                        identidades_protegidas.add(identidade)
            if (info.st_dev, info.st_ino) in \
                    identidades_protegidas:
                raise OSError("log protected identity")
            if trava and _fd_dentro_de(fd_pasta, trava,
                                       pasta_alvo):
                raise OSError("log inside lock")
            dados = linha.encode("utf-8")
            escritos = 0
            while escritos < len(dados):
                n = os.write(fd, dados[escritos:])
                if n <= 0:
                    raise OSError("short write")
                escritos += n
            os.fsync(fd)
        except BaseException:
            # Criado por nos nunca e apagado: apagar poderia
            # levar linha alheia acrescentada na corrida ou a
            # propria ja duravel. Vazio criado fica, com fsync
            # da pasta para a criacao ser duravel.
            if criado:
                _fsync_pasta(fd_pasta)
            raise
        finally:
            os.close(fd)
        _fsync_pasta(fd_pasta)
    finally:
        os.close(fd_pasta)


def main(argv=None):
    global _PRAZO_DISPARO
    # Prazo de 900 s desde o DISPARO, cobrindo resolucao,
    # protegidos, trava, base/pendente e coleta.
    _PRAZO_DISPARO = time.monotonic() + PRAZO_COLETA_SEGUNDOS
    if argv is None:
        argv = sys.argv[1:]
    modo = _modo(argv)
    destinos = None
    saida = io.StringIO()
    try:
        destinos = resolver_destinos(argv)
    except ErroColeta as exc:
        codigo = 2
        saida.write(exc.linha() + "\n")
    except Exception as exc:
        codigo = 2
        saida.write(f"FALHA reason=invalid_config "
                    f"detail={_q(_detalhe_excecao(exc))}\n")
    else:
        _iso, _rotulo_tz, erro_fuso = carimbo(destinos)
        if erro_fuso:
            codigo = 2
            saida.write(erro_fuso.linha() + "\n")
        elif (falha_log := _falha_log_antes(destinos)) is not None:
            # Log protegido ou protegidos não enumeráveis: aborta
            # antes de qualquer efeito (trava/pendente/base) e sem
            # linha de log; a saída FALHA é a evidência.
            print(sanitizar(falha_log), end="")
            return 2
        else:
            try:
                with contextlib.redirect_stdout(saida):
                    codigo = executar(destinos, _PRAZO_DISPARO)
            except Exception as exc:  # nenhum caminho sai fora de 0/2
                codigo = 2
                saida.write(f"FALHA reason=unexpected_error "
                            f"detail={_q(_detalhe_excecao(exc))}\n")
    texto = sanitizar(saida.getvalue())
    log = (destinos.get("log") if destinos else None) or extrair_log(argv)
    if log and _invocacao_ambigua(argv):
        # Ambiguidade de invocação: enumeração de protegidos
        # impossível — nenhuma linha em destino nenhum, nem na
        # primeira ocorrência; a saída é a evidência.
        print("FALHA reason=log_protected_unenumerable")
        if texto.strip():
            print(texto, end="" if texto.endswith("\n") else "\n")
        return 2
    if log:
        # Log nunca corrompe superfície/config/monitorado/base/
        # pendente/trava/script, por symlink, hardlink ou caixa —
        # inclusive quando outro argumento é inválido e é esta
        # FALHA que seria logada. Nesse caso nenhuma linha é
        # escrita no destino protegido; a saída é a evidência.
        base_extraida = (destinos.get("base") if destinos else None) \
            or extrair_base(argv)
        dentro_trava = bool(base_extraida) and _dentro(
            _real(log), _real(base_extraida + ".lock"))
        protegidos = _protegidos_do_log(argv, destinos)
        if protegidos is None:
            print("FALHA reason=log_protected_unenumerable")
            if texto.strip():
                print(texto, end="" if texto.endswith("\n") else "\n")
            return 2
        if dentro_trava or _algum_mesmo_rapido(log, protegidos):
            print("FALHA reason=log_self_referential")
            if texto.strip():
                print(texto, end="" if texto.endswith("\n") else "\n")
            return 2
        if _regular(log) is False:
            # FIFO/dispositivo/diretório: abrir penduraria ou
            # corromperia; nunca abrir.
            print("FALHA reason=log_write_failed "
                  "detail=\"not_regular_file\"")
            if texto.strip():
                print(texto, end="" if texto.endswith("\n") else "\n")
            return 2
    if log:
        try:
            iso, rotulo, _erro = carimbo(
                destinos or {"fuso": extrair_fuso(argv)})
            _escrever_log(log, f"{iso} tz={rotulo} mode={modo} "
                          f"exit={codigo} "
                          f"output={texto.strip()!r}\n",
                          protegidos,
                          (base_extraida + ".lock")
                          if base_extraida else None)
        except Exception as exc:
            print(f"FALHA reason=log_write_failed "
                  f"detail={_q(_detalhe_excecao(exc))}")
            if texto.strip():
                print(texto, end="" if texto.endswith("\n") else "\n")
            return 2
    print(texto, end="" if texto.endswith("\n") or not texto else "\n")
    return codigo


if __name__ == "__main__":
    sys.exit(main())
