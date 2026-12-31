#!/usr/bin/env python3
"""Coleta mecânica do MusiMax — script na frente do agente.

O que é: confere, sem julgamento, se os arquivos/superfícies listados em
superficies.json mudaram desde a última coleta (assinatura sha256 do
conteúdo local; para URL, apenas registra que a conferência de conteúdo é
do agente, sem rede aqui). Sem novidade: imprime "SEM_NOVIDADE" e sai 0 —
a rotina diária fica em silêncio. Novidade, divergência ou falha de
leitura: imprime uma linha "NOVIDADE ..." ou "FALHA ..." por item e sai 2,
para acordar o agente com o fato coletado. Falha de leitura nunca vira
"tudo bem" por omissão.

Como usar (instalação): copie para
~/workspace/musimax-estado/scripts/coleta_estado.py, crie
~/workspace/musimax-estado/superficies.json no formato
{"arquivos": ["caminho/relativo-ao-estado-ou-absoluto", ...],
 "urls": ["https://...", ...]}
e rode uma vez para gravar a linha de base em estado-coleta.json, ao lado
deste script. A rotina diária das 21h roda este script primeiro; só chama
o agente se a saída não for SEM_NOVIDADE.

Limites honestos: hash detecta mudança, não significado — quem julga é o
agente. URL não é baixada aqui (sem rede, sem credencial): URL nova ou
removida da lista é novidade; conteúdo da página é conferido pelo agente
quando acordado. Só biblioteca padrão do Python 3; nenhum dado pessoal.
"""

import hashlib
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ESTADO_DIR = os.path.dirname(BASE)
SUPERFICIES = os.path.join(ESTADO_DIR, "superficies.json")
LINHA_DE_BASE = os.path.join(BASE, "estado-coleta.json")


def assinatura(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            h.update(bloco)
    return h.hexdigest()


def main():
    try:
        with open(SUPERFICIES, encoding="utf-8") as f:
            config = json.load(f)
    except Exception as exc:  # falha de leitura é novidade, nunca silêncio
        print(f"FALHA superficies.json ilegível: {exc}")
        return 2

    atual = {}
    problemas = []
    for item in config.get("arquivos", []):
        caminho = item if os.path.isabs(item) else os.path.join(ESTADO_DIR, item)
        try:
            atual[f"arquivo:{item}"] = assinatura(caminho)
        except Exception as exc:
            problemas.append(f"FALHA arquivo ilegível {item}: {exc}")
    for url in config.get("urls", []):
        atual[f"url:{url}"] = "registrada"  # conteúdo é julgamento do agente

    anterior = {}
    if os.path.exists(LINHA_DE_BASE):
        try:
            with open(LINHA_DE_BASE, encoding="utf-8") as f:
                anterior = json.load(f)
        except Exception as exc:
            problemas.append(f"FALHA linha de base ilegível: {exc}")

    novidades = []
    for chave, valor in sorted(atual.items()):
        if chave not in anterior:
            novidades.append(f"NOVIDADE novo item monitorado: {chave}")
        elif anterior[chave] != valor:
            novidades.append(f"NOVIDADE mudou: {chave}")
    for chave in sorted(anterior):
        if chave not in atual:
            novidades.append(f"NOVIDADE item removido da lista: {chave}")

    with open(LINHA_DE_BASE, "w", encoding="utf-8") as f:
        json.dump(atual, f, ensure_ascii=False, indent=1, sort_keys=True)

    if problemas or novidades:
        for linha in problemas + novidades:
            print(linha)
        return 2
    print("SEM_NOVIDADE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
