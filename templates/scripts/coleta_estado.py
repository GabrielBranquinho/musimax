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

IDIOMA E EXCEÇÕES TÉCNICAS (critério único, o mesmo no cabeçalho do prompt de instalação, nos arquivos do passo 1 e no auditor): a prosa instalada vai no idioma aprovado (A3/B4; corrigir o idioma traduz fielmente templates/docs, que estão em português); as exceções técnicas nomeadas ficam exatamente como escritas em qualquer idioma, nunca traduzidas nem apagadas, item a item: SOUL.md, IDENTITY.md, MEMORY.md, AGENTS.md, ESTADO-FRENTE.md, OUTBOX.md, INDICE-ESTADO.md, metodo-operacional.md, agente-de-especificacao.md, como-funciona-junto.md, instalacao-e-primeira-semana.md, evidencias.md, musimax-estado/, INDICE.md, frentes/<slug>/ESTADO.md, metodo/, coerencia/ROTEIRO.md, auditorias/, evidencias/, outbox.md, superficies.json, scripts/coleta_estado.py, scripts/coleta-config.json, estado-coleta.json, estado-coleta.json.pendente.json, estado-coleta.json.lock/, coleta-disparos.log, INVENTARIO.md, automacoes/<slug>/CONFIG.md, outbox.lock/, outbox.lock.recuperacao-<data-hora>-<executor>/, musimax-metodo/, musimax-auditorias/, musimax-evidencias/, musimax-dados-aprovados.md, backup-antes-do-musimax-AAAA-MM-DD/, rotina-monitoramento.md, coerencia/rotina-auditoria-mensal.md, evidencias-teste/arquivo-teste-executor.md, dono.txt, frente-1/frente-2, instalacao-musimax, automacao-<posição>, "arquivos", "urls", musimax-monitoramento-diario, musimax-auditoria-coerencia-mensal, musimax-coleta-diaria, musimax-automacao-<slug>, musimax-vigia-<slug>, trabalho, formacao, objetivos, projetos, como-aprende, estudos, financas, familia-saude-valores, equipamentos, conteudo-publico, automacoes, superficies, base, raiz_estado, log, fuso, --superficies, --base, --raiz-estado, --log, --fuso, --config, --confirmar-base, --restabelecer, --proprio, SEM_NOVIDADE, NOVIDADE, FALHA, BASE_CONFIRMADA, BASE_RESTABELECIDA, reason=, item=, detail=, tz=, mode=, exit=, output=, file:, url: e os valores de reason= definidos abaixo, PENDENTE, EXECUTANDO, CONFIRMADO, INCERTO, acao, alvo, conteudo_sha256, discriminador, frente, "não informado" — mais os nomes de placeholder entre chaves duplas e a docstring bilíngue do script. Fora dessa lista, do dado citado da pessoa e de nome próprio/URL, português restante em instalação em outro idioma é defeito que o auditor aponta; os estados do outbox e o valor literal "não informado" da chave fuso são glossados uma vez, no idioma aprovado, onde aparecerem primeiro. Sem A aprovado ("só B", "só B1–B8" ou B/C sem A), este arquivo não é instalado nem copiado: o único arquivo escrevível desse ramo é ~/workspace/musimax-dados-aprovados.md, e nenhum template, mecanismo, exceção, tabela ou fusão entra. 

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
  changed_since_pending|external_not_absorbed item=..." ou
  "FALHA reason=<código> ..." por item: mudou, é item novo/removido, ou
  a leitura não aconteceu. Falha nunca vira "tudo bem" por omissão.
  Códigos de FALHA: unknown_argument, missing_value,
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
  lock_stale, pending_write_failed, baseline_write_failed,
  confirm_blocked_by_failure, confirm_no_pending,
  own_item_not_monitored, log_self_referential, log_write_failed,
  unexpected_error. Chave de item na base: file:<item> / url:<url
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
  pendente atualizado, base intacta. Sucesso: "BASE_CONFIRMADA" 0.
  Sem arquivo pendente, retorno fechado: sem novidade nem falha,
  "SEM_NOVIDADE" código 0, base intacta e nada confirmado (confirmar
  de novo é idempotente, não é BASE_CONFIRMADA); com novidade,
  "FALHA reason=confirm_no_pending" código 2 — rode a coleta, reporte
  e só então confirme.
- --restabelecer --proprio <item> [--proprio <item> ...]: quem escreveu
  num arquivo monitorado restabelece SÓ os itens que declara ter
  escrito (o item exatamente como está em "arquivos"). Mudança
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
silêncio. Valor também pode ir na forma --parâmetro=<valor> (um
argumento só, aceita valor começando com --); na forma com espaço,
valor que começa com -- é tratado como valor ausente
(reason=missing_value), nunca como caminho. Comando literal aprovado:
cada valor substituído é UM argumento — em shell POSIX, aspas
simples em volta de cada valor, com cada aspas simples interna
trocada por '\'' (espaço, aspas duplas, $, ;, &, |, <, >, crase e
quebra de linha dentro das aspas simples são literais, sem expansão
nem comando novo; o mesmo vale para --proprio <item> e para
--fuso 'não informado'); executor sem shell POSIX recebe a lista de
argumentos (argv) ou o --config, nunca o texto colado sem aspas. A instalação CRIA o
coleta-config.json aprovado e o comando exato aprovado usa caminhos
ABSOLUTOS. Regra de caminho relativo, fechada: valor relativo na
config resolve contra a pasta do arquivo de config; parâmetro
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
tz=not-informed —, mode=collect|confirm|restore, exit= e output= com a
saída integral mascarada e escapada numa linha só), inclusive código 0, erro de
argumento e erro de config — o destino do log é extraído dos
argumentos/config mesmo quando outro argumento é inválido, e a pasta
do log é criada se não existir. Três casos em que nenhuma linha pode
existir, declarados: (1) nenhum destino de log foi dado nem é
extraível (sem --log e config ausente/ilegível sem log); (2) --log sem
valor; (3) log em destino sem permissão de escrita. Nesses casos a
saída é "FALHA ..." código 2 (a falha acorda o agente; silêncio falso
nunca) e é ela a evidência. Fuso ausente ou inválido (qualquer valor
que não seja IANA válido nem o literal "não informado") também é FALHA
código 2, com a linha de log carimbada sem deslocamento, rotulada
tz=missing ou com o fuso inválido nomeado em tz= — nunca em UTC inventado.
Exceção nomeada, ramo sem-tzdata: fuso com forma IANA válida num
sistema sem base de fusos local (ZoneInfo sem tzdata — comum em
Windows sem o pacote tzdata) NÃO é FALHA permanente: coleta, base e
log funcionam, o carimbo sai pela leitura do relógio local sem
deslocamento, rotulado tz=<fuso>-no-tzdata, e a pendência de
instalar tzdata/corrigir o ambiente fica declarada nesse rótulo. Com
tzdata presente e o nome ausente dela, continua FALHA de fuso
inválido; sem tzdata, nome sem forma IANA também é FALHA. Forma IANA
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
duas coletas gravando ao mesmo tempo. Trava com mais de 15 minutos é
declarada obsoleta na FALHA, mas NÃO é roubada pelo script: quem
recupera é o agente, conferindo se há coleta viva. Trava sem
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
atômico, nunca um .tmp fixo compartilhado.

Credencial/token nunca em texto puro: URL com usuário:senha@, com
parâmetro sensível na query ou no fragmento, ou com token/segredo no
caminho (path) — segmento forte (token, secret, password, credential,
session, jwt, bearer, api_key, access_token e compostos) seguido do
valor (/token/<valor>), nome=valor ou nome:valor num segmento, ou
valor em formato JWT — é rejeitada como FALHA sem baixar nada, em
cada redirecionamento também; qualquer nome cujo
segmento (separado por não-alfanumérico ou camelCase, decodificado)
seja token, secret, password, passwd, pwd, auth, authorization,
credential, session, cookie, key, sig, signature, jwt, bearer, otp,
code ou private, ou composto como api_key/access_token/client_secret
(query/fragmento; no caminho valem os nomes fortes acima, para não
rejeitar página pública comum tipo /auth/login ou /code/<id>)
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
  2, nunca silêncio, sem gravar base nova.
- config/destinos: superficies, base, raiz_estado, log e fuso são
  obrigatórios e explícitos (config completa e/ou parâmetros; parâmetro
  vence config). Config vazia/incompleta, destino ausente, destinos de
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
  base, pendente, log ou para dentro da trava é autorreferência e
  sai FALHA código 2 nomeando o item; dois itens que resolvem para o
  mesmo arquivo real, symlink incluído, são duplicado FALHA — base,
  pendente, log e trava nunca entram em "arquivos" (mudam a cada
  disparo e gerariam novidade perpétua); superficies.json, a config e
  o próprio script podem ser monitorados. Nenhum
  destino padrão silencioso, nenhum log omitido por omissão, nenhum
  fuso local presumido: fuso ausente/inválido é FALHA com carimbo sem
  deslocamento (nunca UTC inventado); o literal "não informado" é
  valor explícito válido desse ramo e coleta normalmente.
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
SEM_NOVIDADE 0. Quem escreve em monitorado depois restabelece só o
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
- Só biblioteca padrão do Python 3; nenhuma credencial é lida,
  enviada ou guardada; nenhum dado pessoal.
"""

import contextlib
import datetime
import hashlib
import io
import ipaddress
import json
import os
import re
import socket
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request

LIMITE_BYTES_URL = 5_000_000
TIMEOUT_SEGUNDOS = 15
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
    "refreshtoken", "idtoken", "privatekey", "sessionid", "authkey",
}
_PADRAO_SEGREDO = re.compile(
    r"((?:token|access_token|refresh_token|id_token|api[_-]?key|"
    r"access[_-]?key|auth[_-]?key|private[_-]?key|secret|client_secret|"
    r"password|passwd|pwd|signature|sig|auth|authorization|credential|"
    r"session|cookie|jwt|bearer|otp|code|key)"
    r"\s*[=:]\s*)[^\s&;\"']+", re.IGNORECASE)
# Nomes fortes para token no caminho (path): /token/<valor> rejeita,
# mas página pública comum /auth/login ou /code/<id> não é token.
_SEGMENTOS_FORTES = {
    "token", "secret", "password", "passwd", "pwd", "credential",
    "credentials", "session", "cookie", "jwt", "bearer", "otp",
    "private", "signature", "sig", "apikey", "accesskey", "authkey",
    "privatekey", "clientsecret", "accesstoken", "refreshtoken",
    "idtoken", "sessionid",
}
_PADRAO_JWT = re.compile(r"^eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
                         r"\.[A-Za-z0-9_-]{8,}$")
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


def _real(caminho):
    return os.path.realpath(caminho)


def _dentro(caminho_real, pasta_real):
    return caminho_real == pasta_real or caminho_real.startswith(
        pasta_real + os.sep)


def _segmentos(nome):
    texto = nome or ""
    for _ in range(3):
        decodificado = urllib.parse.unquote_plus(texto)
        if decodificado == texto:
            break
        texto = decodificado
    texto = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", texto)
    return [s for s in re.split(r"[^A-Za-z0-9]+", texto.lower()) if s]


def _nome_forte(nome):
    segmentos = _segmentos(nome)
    return any(s in _SEGMENTOS_FORTES for s in segmentos) or \
        "".join(segmentos) in _SEGMENTOS_FORTES


def _trecho_sensivel(trecho):
    """Token/segredo em trecho de caminho/fragmento/query em forma de
    caminho: nome forte seguido de valor, nome=valor/nome:valor ou JWT."""
    partes = [p for p in re.split(r"[/&;]", trecho or "") if p]
    for i, parte in enumerate(partes):
        decodificada = parte
        for _ in range(3):
            nova = urllib.parse.unquote(decodificada)
            if nova == decodificada:
                break
            decodificada = nova
        if _PADRAO_JWT.match(decodificada):
            return True
        if "=" in decodificada or ":" in decodificada:
            m = re.match(r"^([^=:]+)[=:](.*)$", decodificada)
            if m and m.group(2) and _chave_sensivel(m.group(1)):
                return True
            continue
        if _nome_forte(decodificada):
            if i + 1 < len(partes):
                return True
            # nome forte colado ao valor: token-<valor longo>
            segmentos = _segmentos(decodificada)
            if len(segmentos) > 1 and len(decodificada) >= 14:
                return True
    return False


def _chave_sensivel(nome):
    """Nome de parâmetro sensível, por segmento decodificado.

    "auth", "key", "api_key", "x-api-key", "accessToken" e "%61uth"
    são sensíveis; "author" e "monkey" não são (segmento inteiro).
    """
    texto = nome or ""
    for _ in range(3):
        decodificado = urllib.parse.unquote_plus(texto)
        if decodificado == texto:
            break
        texto = decodificado
    texto = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", texto)
    segmentos = [s for s in re.split(r"[^A-Za-z0-9]+", texto.lower()) if s]
    return any(s in _SEGMENTOS_SENSIVEIS for s in segmentos)


def mascarar_url(url):
    """URL sem credencial/token, para saída, log e chave da base."""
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
        for par in re.split(r"[&;]", texto):
            if "=" in par:
                nome, valor = par.split("=", 1)
                if _chave_sensivel(nome):
                    valor = "***"
                pares.append(f"{nome}={valor}")
            elif par and _chave_sensivel(par):
                pares.append(f"{par}=***")
            else:
                pares.append(par)
        return "&".join(pares)

    query = mascarar_pares(partes.query) if partes.query else ""
    query = _mascarar_trecho(query)
    caminho = _mascarar_trecho(partes.path)
    fragmento = partes.fragment or ""
    if "=" in fragmento:
        fragmento = mascarar_pares(fragmento)
    fragmento = _mascarar_trecho(fragmento)
    fragmento = _PADRAO_SEGREDO.sub(r"\1***", fragmento)
    return urllib.parse.urlunsplit(
        (partes.scheme, netloc, caminho, query, fragmento))


def _mascarar_trecho(trecho):
    """Mascara valor depois de nome forte e nome=valor sensível."""
    if not trecho:
        return trecho
    separadores = re.split(r"([/&;])", trecho)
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
        if _PADRAO_JWT.match(decodificada):
            saida.append("***")
            continue
        m = re.match(r"^([^=:]+)([=:])(.*)$", parte)
        if m and m.group(3) and _chave_sensivel(m.group(1)):
            saida.append(f"{m.group(1)}{m.group(2)}***")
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


def sanitizar(texto):
    """Mascara credencial/token em qualquer texto antes de imprimir/gravar."""
    texto = str(texto)
    texto = re.sub(r"([a-zA-Z][a-zA-Z0-9+.-]*://)[^/@\s]+@",
                   r"\1***@", texto)
    texto = _PADRAO_SEGREDO.sub(r"\1***", texto)
    # token no caminho em texto solto: nome forte/<valor>
    texto = re.sub(
        r"((?:token|secret|password|passwd|pwd|credential|session|"
        r"cookie|jwt|bearer|otp|api[_-]?key|access[_-]?token|"
        r"refresh[_-]?token|client[_-]?secret|private[_-]?key)/)"
        r"[^/\s&;\"']+",
        r"\1***", texto, flags=re.IGNORECASE)
    texto = re.sub(r"eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}"
                   r"\.[A-Za-z0-9_-]{8,}", "***", texto)
    return texto


def host_publico(host):
    """True só para host público: nome que resolve só para IP público."""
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
    try:
        infos = socket.getaddrinfo(nome, None, proto=socket.IPPROTO_TCP)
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


def validar_url(url):
    """Levanta ValueError com motivo seguro se a URL não é coletável."""
    partes = urllib.parse.urlsplit(url)
    if partes.scheme not in ("http", "https"):
        raise ErroColeta("url_scheme")
    if partes.username or partes.password:
        raise ErroColeta("url_embedded_credential")
    for trecho in (partes.query, partes.fragment):
        for nome, _valor in urllib.parse.parse_qsl(
                trecho.replace(";", "&"), keep_blank_values=True):
            if _chave_sensivel(nome):
                raise ErroColeta("url_sensitive_parameter")
        for par in re.split(r"[&;]", trecho):
            if par and "=" not in par and _chave_sensivel(par):
                raise ErroColeta("url_sensitive_parameter")
        if _trecho_sensivel(trecho):
            raise ErroColeta("url_sensitive_parameter")
    if _trecho_sensivel(partes.path):
        raise ErroColeta("url_sensitive_parameter")
    if not partes.hostname:
        raise ErroColeta("url_missing_host")
    try:
        _ = partes.port
    except ValueError:
        raise ErroColeta("url_invalid_port")
    if not host_publico(partes.hostname):
        raise ErroColeta("url_private_host")


class RedirecionamentoValidado(urllib.request.HTTPRedirectHandler):
    """Cada redirecionamento passa pela mesma validação da URL inicial."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validar_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def assinatura_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def assinatura_url(url):
    validar_url(url)
    pedido = urllib.request.Request(
        url, headers={"User-Agent": "MusiMax-collect/1.0"})
    abridor = urllib.request.build_opener(RedirecionamentoValidado)
    with abridor.open(pedido, timeout=TIMEOUT_SEGUNDOS) as resposta:
        validar_url(resposta.geturl())
        corpo = resposta.read(LIMITE_BYTES_URL + 1)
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
            if not isinstance(item, str) or not item.strip():
                raise ErroColeta("surfaces_bad_item", chave)
        if len(set(valor)) != len(valor):
            raise ErroColeta("surfaces_duplicate_item", chave)
        listas[chave] = list(valor)
    if not listas["arquivos"] and not listas["urls"]:
        raise ErroColeta("surfaces_empty")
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
            or set(pendente) - {"atual", "removidos"}:
        raise ErroColeta("invalid_pending")
    atual = validar_base(pendente.get("atual", {}))
    removidos = pendente.get("removidos", [])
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
            if i + 1 >= len(argv) or not argv[i + 1].strip() or \
                    (argv[i + 1].startswith("--")
                     and len(argv[i + 1]) > 2):
                raise ErroColeta("missing_value", nome)
            valor = argv[i + 1]
            i += 2
        if not valor.strip():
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
        with open(caminho_config, encoding="utf-8") as f:
            config = _carregar_json(f)
        if not isinstance(config, dict):
            raise ErroColeta("invalid_config")
        desconhecidas = sorted(set(config) - CHAVES_CONFIG)
        if desconhecidas:
            raise ErroColeta("unknown_config_key",
                             ",".join(desconhecidas))
        pasta_config = os.path.dirname(caminho_config)
        for chave, valor in config.items():
            if not isinstance(valor, str) or not valor.strip():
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
    arquivos_destino += [pendente, dono]
    # Comparação pelo caminho real: symlink/.. /pai symlinkado que
    # resolve para o mesmo destino conta como o mesmo destino.
    reais = [_real(c) for c in arquivos_destino]
    if len(set(reais)) != len(reais):
        raise ErroColeta("coincident_destinations")
    trava_real = _real(trava)
    dono_real = _real(dono)
    for caminho in reais:
        if _dentro(caminho, trava_real) and caminho != dono_real:
            raise ErroColeta("destination_inside_lock", caminho)
    if _dentro(_real(destinos["raiz_estado"]), trava_real):
        raise ErroColeta("root_is_lock", destinos["raiz_estado"])
    for chave in ("superficies", "base", "log"):
        if os.path.isdir(destinos[chave]):
            raise ErroColeta("destination_is_directory", chave)
    if not os.path.isdir(destinos["raiz_estado"]):
        raise ErroColeta("root_missing", destinos["raiz_estado"])
    return destinos


def _primeiro_valor(argv, parametro):
    for i, bruto in enumerate(argv):
        nome, igual, valor = bruto.partition("=")
        if nome != parametro:
            continue
        if igual:
            return valor if valor.strip() else None
        if i + 1 < len(argv) and argv[i + 1].strip() and not (
                argv[i + 1].startswith("--") and len(argv[i + 1]) > 2):
            return argv[i + 1]
        return None
    return None


def _primeiro_da_config(argv, chave):
    caminho_config = _primeiro_valor(argv, "--config")
    if not caminho_config:
        return None, None
    try:
        caminho = _absoluto(caminho_config, os.getcwd())
        with open(caminho, encoding="utf-8") as f:
            pares = json.load(f, object_pairs_hook=lambda p: p)
        if isinstance(pares, list):
            for nome, valor in pares:
                if nome == chave and isinstance(valor, str) \
                        and valor.strip():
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

    Parâmetro repetido é FALHA; o log dessa falha vai para a primeira
    ocorrência de --log (ou a primeira chave log da config).
    """
    valor = _primeiro_valor(argv, "--log")
    if valor:
        return _absoluto(valor, os.getcwd())
    valor, caminho = _primeiro_da_config(argv, "log")
    if valor:
        return _absoluto(valor, os.path.dirname(caminho))
    return None


def extrair_base(argv):
    """Destino da base mesmo com argumento/config inválido (best-effort)."""
    valor = _primeiro_valor(argv, "--base")
    if valor:
        return _absoluto(valor, os.getcwd())
    valor, caminho = _primeiro_da_config(argv, "base")
    if valor:
        return _absoluto(valor, os.path.dirname(caminho))
    return None


FUSO_NAO_INFORMADO = "não informado"


def _rotulo(valor):
    return re.sub(r"\s+", "_", sanitizar(str(valor)))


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


def gravar_atomico(caminho, objeto):
    pasta = os.path.dirname(os.path.abspath(caminho))
    os.makedirs(pasta, exist_ok=True)
    fd, temporario = tempfile.mkstemp(dir=pasta, prefix=".coleta-",
                                      suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(objeto, f, ensure_ascii=False, indent=1,
                      sort_keys=True)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temporario, caminho)
    except Exception:
        try:
            os.unlink(temporario)
        except OSError:
            pass
        raise


class Trava:
    """Trava de diretório ao lado da base; nunca roubada pelo script."""

    def __init__(self, base, modo, destinos=None):
        self.caminho = base + ".lock"
        self.modo = modo
        self.destinos = destinos or {}
        self.adquirida = False

    def adquirir(self):
        pasta = os.path.dirname(os.path.abspath(self.caminho))
        os.makedirs(pasta, exist_ok=True)
        try:
            os.mkdir(self.caminho)
        except FileExistsError:
            try:
                idade = datetime.datetime.now().timestamp() \
                    - os.path.getmtime(self.caminho)
            except OSError:
                idade = 0
            if idade > TRAVA_OBSOLETA_SEGUNDOS:
                raise ErroColeta("lock_stale", self.caminho)
            raise ErroColeta("lock_held", self.caminho)
        self.adquirida = True
        try:
            with open(os.path.join(self.caminho, "dono.txt"), "w",
                      encoding="utf-8") as f:
                iso, rotulo, _erro = carimbo(self.destinos)
                f.write(f"pid={os.getpid()} mode={self.modo} "
                        f"start={iso} tz={rotulo}\n")
        except OSError:
            pass

    def liberar(self):
        if not self.adquirida:
            return
        self.adquirida = False
        try:
            os.unlink(os.path.join(self.caminho, "dono.txt"))
        except OSError:
            pass
        try:
            os.rmdir(self.caminho)
        except OSError:
            pass


def coletar(destinos):
    """(atual, falhados, problemas) — assinatura de cada item legível."""
    with open(destinos["superficies"], encoding="utf-8") as f:
        arquivos, urls = validar_superficies(_carregar_json(f))
    atual, falhados, problemas = {}, set(), []
    # Autorreferência: base, pendente, log e trava mudam a cada disparo;
    # monitorá-los geraria novidade perpétua. FALHA nomeando o item.
    # Comparação pelo caminho real (symlink conta como o destino).
    proibidos = {_real(destinos["base"]),
                 _real(destinos["base"] + ".pendente.json"),
                 _real(destinos["log"])}
    trava_real = _real(destinos["base"] + ".lock")
    resolvidos = {}
    for item in arquivos:
        caminho_resolvido = _real(
            item if os.path.isabs(item) else os.path.join(
                destinos["raiz_estado"], item))
        if caminho_resolvido in proibidos or \
                _dentro(caminho_resolvido, trava_real):
            raise ErroColeta("self_referential_item", item)
        if caminho_resolvido in resolvidos:
            raise ErroColeta(
                "duplicate_resolved_item",
                f"{resolvidos[caminho_resolvido]}|{item}")
        resolvidos[caminho_resolvido] = item
    for item in arquivos:
        chave = f"file:{item}"
        caminho = item if os.path.isabs(item) else os.path.join(
            destinos["raiz_estado"], item)
        try:
            atual[chave] = assinatura_arquivo(caminho)
        except Exception as exc:
            falhados.add(chave)
            problemas.append(
                f"FALHA reason=unreadable_file item={_q(chave)} "
                f"detail={_q(_detalhe_excecao(exc))}")
    for url in urls:
        chave = f"url:{mascarar_url(url)}"
        try:
            atual[chave] = assinatura_url(url)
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
        with open(caminho, encoding="utf-8") as f:
            return validador(_carregar_json(f))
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


def executar(destinos):
    modo = ("confirm" if destinos["confirmar"]
            else "restore" if destinos["restabelecer"] else "collect")
    base = destinos["base"]
    pendente_caminho = base + ".pendente.json"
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
            atual, falhados, problemas = coletar(destinos)
        except Exception as exc:
            _imprimir_erro(exc)
            return 2
        linhas, removidos = novidades_de(anterior, atual, falhados)
        linhas_texto = [_linha_novidade(c, k) for c, k in linhas]

        if modo == "collect":
            if problemas or linhas:
                try:
                    gravar_atomico(pendente_caminho,
                                   {"atual": atual, "removidos": removidos})
                except Exception as exc:
                    print(f"FALHA reason=pending_write_failed "
                          f"detail={_q(_detalhe_excecao(exc))}")
                for linha in problemas + linhas_texto:
                    print(linha)
                return 2
            if pendente is not None:
                try:
                    os.unlink(pendente_caminho)
                except OSError:
                    pass
            print("SEM_NOVIDADE")
            return 0

        if modo == "confirm":
            if problemas:
                try:
                    gravar_atomico(pendente_caminho,
                                   {"atual": atual, "removidos": removidos})
                except Exception:
                    pass
                for linha in problemas + linhas_texto:
                    print(linha)
                print("FALHA reason=confirm_blocked_by_failure")
                return 2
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
                                   {"atual": atual, "removidos": removidos})
                except Exception:
                    pass
                for linha in linhas_texto:
                    print(linha)
                print(_linha_novidade("changed_since_pending"))
                return 2
            if not linhas and pendente is None:
                # Sem pendente e sem novidade: nada a confirmar.
                print("SEM_NOVIDADE")
                return 0
            try:
                gravar_atomico(base, atual)
                if os.path.exists(pendente_caminho):
                    os.unlink(pendente_caminho)
            except Exception as exc:
                print(f"FALHA reason=baseline_write_failed "
                      f"detail={_q(_detalhe_excecao(exc))}")
                return 2
            print("BASE_CONFIRMADA")
            return 0

        # restore: só os itens próprios declarados são absorvidos
        proprios = {f"file:{item}" for item in destinos["proprio"]}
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
                gravar_atomico(base, nova_base)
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
                                   if r not in proprios]})
            except Exception:
                pass
            for linha in problemas + externas:
                print(linha)
            print(_linha_novidade("external_not_absorbed"))
            return 2
        if pendente is not None:
            try:
                os.unlink(pendente_caminho)
            except OSError:
                pass
        print("BASE_RESTABELECIDA")
        return 0
    finally:
        trava.liberar()


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    modo = ("confirm" if "--confirmar-base" in argv
            else "restore" if "--restabelecer" in argv else "collect")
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
        else:
            try:
                with contextlib.redirect_stdout(saida):
                    codigo = executar(destinos)
            except Exception as exc:  # nenhum caminho sai fora de 0/2
                codigo = 2
                saida.write(f"FALHA reason=unexpected_error "
                            f"detail={_q(_detalhe_excecao(exc))}\n")
    texto = sanitizar(saida.getvalue())
    log = (destinos.get("log") if destinos else None) or extrair_log(argv)
    if log:
        # Log autorreferente (base, pendente ou dentro da trava, por
        # caminho real/symlink) nunca recebe a linha.
        base_extraida = (destinos.get("base") if destinos else None) \
            or extrair_base(argv)
        if base_extraida:
            log_real = _real(log)
            trava_real = _real(base_extraida + ".lock")
            if log_real in (_real(base_extraida),
                            _real(base_extraida + ".pendente.json")) \
                    or _dentro(log_real, trava_real):
                print("FALHA reason=log_self_referential")
                if texto.strip():
                    print(texto, end="" if texto.endswith("\n") else "\n")
                return 2
    if log:
        try:
            os.makedirs(os.path.dirname(os.path.abspath(log)),
                        exist_ok=True)
            iso, rotulo, _erro = carimbo(
                destinos or {"fuso": extrair_fuso(argv)})
            with open(log, "a", encoding="utf-8") as f:
                f.write(f"{iso} tz={rotulo} mode={modo} "
                        f"exit={codigo} output={texto.strip()!r}\n")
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
