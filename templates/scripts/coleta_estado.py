#!/usr/bin/env python3
"""Coleta mecânica do MusiMax — script na frente do agente.

PT: confere, sem julgamento, se os itens de superficies.json mudaram desde
a última coleta. Arquivo local: sha256 do conteúdo. URL pública
(http/https, sem credencial embutida, host público): baixa o corpo sem
login e assina status HTTP de sucesso + tamanho lido + sha256 do corpo +
URL final após redirecionamentos validados + truncado sim/não.

EN: mechanically checks whether the items in superficies.json changed
since the last collection. Local file: content sha256. Public URL
(http/https, no embedded credential, public host): fetches the body with
no login and signs success HTTP status + bytes read + body sha256 + final
URL after validated redirects + truncated yes/no.

Protocolo de saída (tokens técnicos, iguais em qualquer idioma da
instalação — a decisão é pelo CÓDIGO, nunca pelo texto):
- código 0, uma linha "SEM_NOVIDADE": conferiu e nada mudou.
- código 2, uma linha "NOVIDADE ..." ou "FALHA ..." por item: mudou, é
  item novo/removido, ou a leitura não aconteceu. Falha nunca vira
  "tudo bem" por omissão, e a linha de base do item que falhou é
  preservada, para a falha continuar sendo reportada até ser resolvida.
- Nenhum outro código de saída: configuração ou linha de base
  estruturalmente errada, exceção inesperada e falha ao gravar a base
  também saem como "FALHA ..." com código 2, sem traceback.

Validação de entrada (tudo que não passa é FALHA código 2):
- superficies.json precisa ser um objeto JSON com no máximo as chaves
  "arquivos" e "urls", cada uma uma lista de textos não vazios. Outro
  formato (lista no topo, texto no lugar da lista, número, null, chave
  desconhecida) é rejeitado sem gravar linha de base nova.
- estado-coleta.json (linha de base), se existir, precisa ser um objeto
  JSON texto->texto. Ilegível ou estruturalmente errado: FALHA e o
  arquivo NÃO é sobrescrito (a evidência fica; quem corrige é o agente).
- URL com credencial embutida (usuario:senha@host) é rejeitada sem
  baixar nada e sem imprimir a credencial: a saída e a chave da base
  usam a URL mascarada (***@host). Host privado/local é rejeitado:
  localhost, *.localhost, *.local, IP privado, de loopback, link-local,
  reservado, multicast ou não especificado — inclusive quando o nome
  resolve para um desses endereços e inclusive em cada
  redirecionamento. Coleta é só de superfície pública.
- Erro HTTP (4xx/5xx), DNS, timeout e esquema que não é http/https são
  FALHA do item, com a base anterior do item preservada.

Custo honesto, sem absoluto: este script sozinho não acorda nem deixa de
acordar agente nenhum. O modo "executor conferido" só existe com o executor
agendado musimax-coleta-diaria definido no método (disparo no horário
aprovado, comando exato, código 2 entrega a saída integral ao agente,
código 0 não acorda ninguém, teste registrado). Sem esse executor
conferido, a rotina diária acorda o agente no horário, ele roda este
script primeiro e, com código 0, encerra sem mensagem para a pessoa —
custo mínimo de um despertar curto, nunca "zero tokens" absoluto.

Como usar (instalação): copie para o scripts/ do local de estado
aprovado (padrão ~/workspace/musimax-estado/scripts/coleta_estado.py;
caminho corrigido no bloco substitui o padrão), crie superficies.json
no local de estado no formato
{"arquivos": ["caminho/relativo-ao-local-de-estado-ou-absoluto", ...],
 "urls": ["https://pagina-publica...", ...]}
Ordem canônica da linha de base (a mesma no prompt, no guia e no
método): a primeira execução durante a instalação é só teste do script
e grava uma base PROVISÓRIA (item sem base sai "NOVIDADE novo item
monitorado" código 2 — esperado, não falha). A base FINAL é gravada no
passo 6.5, DEPOIS da última escrita nos arquivos monitorados (fichas e
URLs registradas), incluídas a automação do passo 6 e o registro
completo dela; em seguida roda-se outra vez esperando SEM_NOVIDADE
código 0 (teste de silêncio). Quem escreve num arquivo monitorado
depois disso (o próprio agente registrando delta, a rotina diária, a
auditoria mensal) restabelece a base ao fim do ciclo do mesmo jeito —
rodar, rodar de novo esperando código 0, evidência na pasta de evidências (auditorias/ com o mecanismo (f); sem (f), evidencias/) —
para a mudança do próprio agente nunca acordar a pessoa como novidade.

Limites honestos (o que este script NÃO coleta):
- Só o corpo que o servidor devolve sem login. Comentário, número ou
  estado atrás de login, dentro de aplicativo ou renderizado por
  JavaScript no navegador NÃO está nesse corpo; superfície assim entra
  no roteiro de coerência como "não coletável automaticamente" e é lida
  pelo agente na auditoria mensal, com o acesso que ele tiver — nunca
  declarada conferida sem leitura.
- Hash detecta mudança de byte, não significado: página dinâmica
  (contador, anúncio, horário embutido) pode mudar a cada coleta e
  gerar NOVIDADE frequente. Quem julga é o agente, quando chamado.
- Corpo lido até 5.000.000 de bytes por URL; acima disso a assinatura
  cobre esse prefixo e marca truncado=sim.
- A checagem de host público resolve o nome e valida os endereços, e
  valida cada redirecionamento; ela não é uma garantia contra um
  servidor que muda a resposta entre a resolução e a conexão
  (rebinding com TTL zero) — por isso a coleta é só de URL que a pessoa
  registrou como superfície pública dela, nunca de URL de terceiro
  colada sem conferência.
- Só biblioteca padrão do Python 3; nenhuma credencial é lida, enviada
  ou guardada; nenhum dado pessoal.
"""

import hashlib
import ipaddress
import json
import os
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
ESTADO_DIR = os.path.dirname(BASE)
SUPERFICIES = os.path.join(ESTADO_DIR, "superficies.json")
LINHA_DE_BASE = os.path.join(BASE, "estado-coleta.json")
LIMITE_BYTES_URL = 5_000_000
TIMEOUT_SEGUNDOS = 15
CHAVES_CONFIG = {"arquivos", "urls"}


def mascarar_url(url):
    """URL sem credencial embutida, para saída e chave da base."""
    try:
        partes = urllib.parse.urlsplit(url)
    except Exception:
        return "<url ilegível>"
    if partes.username or partes.password:
        host = partes.hostname or ""
        if ":" in host and not host.startswith("["):
            host = f"[{host}]"
        porta = f":{partes.port}" if partes.port else ""
        netloc = f"***@{host}{porta}"
        return urllib.parse.urlunsplit(
            (partes.scheme, netloc, partes.path, partes.query, partes.fragment)
        )
    return url


def host_publico(host):
    """True só para host público: nome que resolve só para IP público."""
    if not host:
        return False
    nome = host.rstrip(".").lower()
    if nome == "localhost" or nome.endswith(".localhost") or nome.endswith(".local"):
        return False
    try:
        ip = ipaddress.ip_address(nome)
        return ip.is_global
    except ValueError:
        pass
    try:
        infos = socket.getaddrinfo(nome, None, proto=socket.IPPROTO_TCP)
    except Exception:
        return False
    if not infos:
        return False
    for info in infos:
        endereco = info[4][0]
        try:
            if not ipaddress.ip_address(endereco).is_global:
                return False
        except ValueError:
            return False
    return True


def validar_url(url):
    """Levanta ValueError com motivo seguro se a URL não é coletável."""
    partes = urllib.parse.urlsplit(url)
    if partes.scheme not in ("http", "https"):
        raise ValueError("esquema não é http/https; coleta é só de URL pública")
    if partes.username or partes.password:
        raise ValueError("URL com credencial embutida rejeitada; coleta é sem credencial")
    if not partes.hostname:
        raise ValueError("URL sem host; coleta é só de URL pública")
    try:
        _ = partes.port
    except ValueError:
        raise ValueError("porta inválida na URL")
    if not host_publico(partes.hostname):
        raise ValueError("host privado/local ou não resolvido para endereço público; rejeitado")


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
        url, headers={"User-Agent": "MusiMax-coleta/1.0 (monitoramento do dono)"}
    )
    abridor = urllib.request.build_opener(RedirecionamentoValidado)
    with abridor.open(pedido, timeout=TIMEOUT_SEGUNDOS) as resposta:
        validar_url(resposta.geturl())
        corpo = resposta.read(LIMITE_BYTES_URL + 1)
        truncado = len(corpo) > LIMITE_BYTES_URL
        corpo = corpo[:LIMITE_BYTES_URL]
        return (
            f"status={resposta.status} tamanho={len(corpo)} "
            f"sha256={hashlib.sha256(corpo).hexdigest()} "
            f"url_final={mascarar_url(resposta.geturl())} "
            f"truncado={'sim' if truncado else 'nao'}"
        )


def validar_config(config):
    """Devolve (arquivos, urls) ou levanta ValueError com o motivo."""
    if not isinstance(config, dict):
        raise ValueError("superficies.json precisa ser um objeto JSON")
    desconhecidas = sorted(set(config) - CHAVES_CONFIG)
    if desconhecidas:
        raise ValueError(
            "superficies.json com chave desconhecida: " + ", ".join(desconhecidas)
        )
    listas = {}
    for chave in ("arquivos", "urls"):
        valor = config.get(chave, [])
        if not isinstance(valor, list):
            raise ValueError(f"superficies.json: '{chave}' precisa ser uma lista")
        for item in valor:
            if not isinstance(item, str) or not item.strip():
                raise ValueError(
                    f"superficies.json: item de '{chave}' precisa ser texto não vazio"
                )
        listas[chave] = list(dict.fromkeys(valor))  # duplicata vira um item só
    return listas["arquivos"], listas["urls"]


def validar_base(anterior):
    if not isinstance(anterior, dict):
        raise ValueError("linha de base precisa ser um objeto JSON")
    for chave, valor in anterior.items():
        if not isinstance(chave, str) or not isinstance(valor, str):
            raise ValueError("linha de base precisa ser objeto texto->texto")
    return anterior


def executar():
    try:
        with open(SUPERFICIES, encoding="utf-8") as f:
            config = json.load(f)
        arquivos, urls = validar_config(config)
    except Exception as exc:  # falha de leitura/estrutura é novidade
        print(f"FALHA superficies.json ilegível ou estruturalmente errado: {exc}")
        return 2

    anterior = {}
    if os.path.exists(LINHA_DE_BASE):
        try:
            with open(LINHA_DE_BASE, encoding="utf-8") as f:
                anterior = validar_base(json.load(f))
        except Exception as exc:
            # Base ilegível não é sobrescrita: a evidência fica para o agente.
            print(f"FALHA linha de base ilegível ou estruturalmente errada: {exc}")
            return 2

    atual = {}
    problemas = []
    for item in arquivos:
        chave = f"arquivo:{item}"
        caminho = item if os.path.isabs(item) else os.path.join(ESTADO_DIR, item)
        try:
            atual[chave] = assinatura_arquivo(caminho)
        except Exception as exc:
            problemas.append(f"FALHA arquivo ilegível {item}: {exc}")
            if chave in anterior:  # preserva a base: falha segue acordando
                atual[chave] = anterior[chave]
    for url in urls:
        chave = f"url:{mascarar_url(url)}"
        try:
            atual[chave] = assinatura_url(url)
        except Exception as exc:  # credencial/host privado/DNS/timeout/HTTP
            problemas.append(f"FALHA url não coletada {mascarar_url(url)}: {exc}")
            if chave in anterior:
                atual[chave] = anterior[chave]

    novidades = []
    for chave, valor in sorted(atual.items()):
        if chave not in anterior:
            novidades.append(f"NOVIDADE novo item monitorado: {chave}")
        elif anterior[chave] != valor:
            novidades.append(f"NOVIDADE mudou: {chave}")
    for chave in sorted(anterior):
        if chave not in atual:
            novidades.append(f"NOVIDADE item removido da lista: {chave}")

    try:
        temporario = LINHA_DE_BASE + ".tmp"
        with open(temporario, "w", encoding="utf-8") as f:
            json.dump(atual, f, ensure_ascii=False, indent=1, sort_keys=True)
        os.replace(temporario, LINHA_DE_BASE)
    except Exception as exc:
        print(f"FALHA não foi possível gravar a linha de base: {exc}")
        for linha in problemas + novidades:
            print(linha)
        return 2

    if problemas or novidades:
        for linha in problemas + novidades:
            print(linha)
        return 2
    print("SEM_NOVIDADE")
    return 0


def main():
    try:
        return executar()
    except Exception as exc:  # nenhum caminho sai com código fora de 0/2
        try:
            print(f"FALHA erro inesperado da coleta: {exc}")
        except Exception:
            pass
        return 2


if __name__ == "__main__":
    sys.exit(main())
