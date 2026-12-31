#!/usr/bin/env python3
"""Coleta mecânica do MusiMax — script na frente do agente.

O que é: confere, sem julgamento, se os itens listados em superficies.json
mudaram desde a última coleta.

- Arquivo local: assinatura sha256 do conteúdo.
- URL pública (http/https, sem credencial, sem cookie): baixa o corpo da
  resposta e assina status HTTP + tamanho lido + sha256 do corpo + URL
  final após redirecionamentos. Mudança em qualquer um desses é NOVIDADE
  e acorda o agente — é assim que uma mudança externa (página editada,
  número trocado no HTML, página que saiu do ar) chega ao agente, em vez
  de ficar invisível até alguém olhar.

Sem novidade e sem falha: imprime "SEM_NOVIDADE" e sai 0 — a rotina
diária fica em silêncio. Novidade ou falha de leitura: imprime uma linha
"NOVIDADE ..." ou "FALHA ..." por item e sai 2, para acordar o agente
com o fato coletado. Falha de leitura (arquivo ilegível, DNS, timeout,
HTTP 4xx/5xx, esquema que não é http/https) é novidade a reportar,
nunca vira "tudo bem" por omissão — e a linha de base do item que
falhou é preservada, para a falha continuar acordando o agente nas
rodadas seguintes até ser resolvida.

Como usar (instalação): copie para
~/workspace/musimax-estado/scripts/coleta_estado.py, crie
~/workspace/musimax-estado/superficies.json no formato
{"arquivos": ["caminho/relativo-ao-musimax-estado-ou-absoluto", ...],
 "urls": ["https://pagina-publica...", ...]}
e rode uma vez para gravar a linha de base em estado-coleta.json, ao
lado deste script. A rotina diária das 21h roda este script primeiro;
só chama o agente se a saída não for SEM_NOVIDADE.

Limites honestos (o que este script NÃO coleta):
- Só o corpo que o servidor devolve sem login. Comentário, número ou
  estado atrás de login, dentro de aplicativo ou renderizado por
  JavaScript no navegador NÃO está nesse corpo e não é coletado aqui;
  superfície assim entra no roteiro de coerência
  (~/workspace/musimax-estado/coerencia/ROTEIRO.md) como "não coletável
  automaticamente" e é lida pelo agente na auditoria mensal, com o
  acesso que ele tiver — nunca declarada conferida sem leitura.
- Hash detecta mudança de byte, não significado: página dinâmica
  (contador, anúncio, horário embutido) pode mudar a cada coleta e
  gerar NOVIDADE frequente. Quem julga é o agente acordado; se a
  novidade for só ruído, ele registra e troca a URL por uma estável
  (ou remove da lista declarando o motivo no roteiro).
- Corpo lido até 5.000.000 de bytes por URL; acima disso a assinatura
  cobre esse prefixo e marca truncado=sim.
- Só biblioteca padrão do Python 3; nenhuma credencial é lida, enviada
  ou guardada; nenhum dado pessoal.
"""

import hashlib
import json
import os
import sys
import urllib.error
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
ESTADO_DIR = os.path.dirname(BASE)
SUPERFICIES = os.path.join(ESTADO_DIR, "superficies.json")
LINHA_DE_BASE = os.path.join(BASE, "estado-coleta.json")
LIMITE_BYTES_URL = 5_000_000
TIMEOUT_SEGUNDOS = 15


def assinatura_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def assinatura_url(url):
    if not (url.startswith("https://") or url.startswith("http://")):
        raise ValueError("esquema não é http/https; coleta é só de URL pública")
    pedido = urllib.request.Request(
        url, headers={"User-Agent": "MusiMax-coleta/1.0 (monitoramento do dono)"}
    )
    with urllib.request.urlopen(pedido, timeout=TIMEOUT_SEGUNDOS) as resposta:
        corpo = resposta.read(LIMITE_BYTES_URL + 1)
        truncado = len(corpo) > LIMITE_BYTES_URL
        corpo = corpo[:LIMITE_BYTES_URL]
        return (
            f"status={resposta.status} tamanho={len(corpo)} "
            f"sha256={hashlib.sha256(corpo).hexdigest()} "
            f"url_final={resposta.geturl()} truncado={'sim' if truncado else 'nao'}"
        )


def main():
    try:
        with open(SUPERFICIES, encoding="utf-8") as f:
            config = json.load(f)
    except Exception as exc:  # falha de leitura é novidade, nunca silêncio
        print(f"FALHA superficies.json ilegível: {exc}")
        return 2

    anterior = {}
    problemas = []
    if os.path.exists(LINHA_DE_BASE):
        try:
            with open(LINHA_DE_BASE, encoding="utf-8") as f:
                anterior = json.load(f)
        except Exception as exc:
            problemas.append(f"FALHA linha de base ilegível: {exc}")

    atual = {}
    for item in config.get("arquivos", []):
        chave = f"arquivo:{item}"
        caminho = item if os.path.isabs(item) else os.path.join(ESTADO_DIR, item)
        try:
            atual[chave] = assinatura_arquivo(caminho)
        except Exception as exc:
            problemas.append(f"FALHA arquivo ilegível {item}: {exc}")
            if chave in anterior:  # preserva a base: falha segue acordando
                atual[chave] = anterior[chave]
    for url in config.get("urls", []):
        chave = f"url:{url}"
        try:
            atual[chave] = assinatura_url(url)
        except Exception as exc:  # DNS/timeout/HTTP 4xx-5xx = novidade
            problemas.append(f"FALHA url não coletada {url}: {exc}")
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

    temporario = LINHA_DE_BASE + ".tmp"
    with open(temporario, "w", encoding="utf-8") as f:
        json.dump(atual, f, ensure_ascii=False, indent=1, sort_keys=True)
    os.replace(temporario, LINHA_DE_BASE)

    if problemas or novidades:
        for linha in problemas + novidades:
            print(linha)
        return 2
    print("SEM_NOVIDADE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
