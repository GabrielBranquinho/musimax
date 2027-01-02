#!/usr/bin/env python3
"""Valida este repositório público (produto ou perfil).

Este arquivo é idêntico, byte a byte, em todos os repositórios de
produto e no de perfil: ele detecta o que existe em cada um e
confere só o que cabe, sem configuração por repositório. Cópia
divergente entre repositórios é defeito — a conferência de hash
entre os clones mora na coleta da frente de divulgação, e a CI de
cada repositório roda este mesmo arquivo.

Verificações (somente biblioteca padrão, sem rede):
1. README.md existe; SKILL.md, quando existe, tem a versão no outro
   idioma ao lado (SKILL.pt-BR.md), e vice-versa.
2. Frontmatter com name e description em SKILL.md, SKILL.pt-BR.md
   e skills/<nome>/SKILL.md, quando existem.
3. Links internos relativos e âncoras (#fragmento, slug no formato
   do GitHub) em todo arquivo .md apontam para destino existente.
   URL externa não é buscada aqui: quem confere é o job de links
   (Lychee) do workflow, sobre as vitrines (README e PORTFOLIO).
4. Nenhum arquivo de texto contém CPF formatado, telefone
   brasileiro formatado ou caminho local absoluto de home. Este
   script é a exceção declarada, porque nomeia os padrões.
   Caminho genérico de exemplo em template não é dado pessoal e
   não reprova aqui; caminho com nome de usuário real reprova
   pelo padrão de home.
5. Paridade estrutural entre idiomas: README.md × README.pt-BR.md
   (ou README.en.md) e SKILL.md × SKILL.pt-BR.md têm a mesma
   sequência de níveis de título fora de bloco de código e o mesmo
   número de cercas de código. Tradução não é cópia literal e não
   se confere por hash; estrutura divergente é o sinal mecânico de
   que um idioma ficou para trás.
6. Cópia em skills/<nome>/SKILL.md, quando existe, é idêntica à
   SKILL.md da raiz após resolver os links relativos para o
   caminho no repositório (a cópia mora em outra pasta e o link
   muda de prefixo sem mudar de destino): hash sha256 do texto
   normalizado igual, ou reprova nomeando os dois hashes.
7. O código de convite aparece exatamente uma vez em cada vitrine
   (README*.md e PORTFOLIO.md, quando existe): só no rodapé de
   apoio, nunca repetido pelo texto.

Uso: python3 scripts/validar_repo.py [--check]
Sai com código 0 se tudo passar, 1 se houver qualquer falha.
"""

import hashlib
import os
import posixpath
import re
import sys
import unicodedata
import urllib.parse
from pathlib import Path

PADROES_PROIBIDOS = [
    ("CPF formatado", re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")),
    ("telefone brasileiro formatado",
     re.compile(r"\(\d{2}\)\s?9?\d{4}-\d{4}\b|\b\d{2}\s9\d{4}-\d{4}\b")),
    ("caminho local absoluto", re.compile(r"/home/[^\s)\]\"']+")),
]

LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
PARES_IDIOMA = [
    ("README.md", "README.pt-BR.md"),
    ("README.md", "README.en.md"),
    ("SKILL.md", "SKILL.pt-BR.md"),
]


def frontmatter_ok(texto):
    if not texto.startswith("---\n"):
        return False
    fim = texto.find("\n---", 4)
    if fim == -1:
        return False
    bloco = texto[4:fim]
    return bool(
        re.search(r"^name:\s*\S", bloco, re.MULTILINE)
        and re.search(r"^description:\s*\S", bloco, re.MULTILINE)
    )


def sem_blocos_codigo(texto):
    return re.sub(r"```.*?```", "", texto, flags=re.DOTALL)


def niveis_titulo(texto):
    return [
        len(achado.group(1))
        for achado in re.finditer(
            r"^(#{1,6})\s", sem_blocos_codigo(texto), re.MULTILINE
        )
    ]


def slug_github(titulo):
    titulo = titulo.strip().lower()
    titulo = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", titulo)
    titulo = titulo.replace("`", "")
    saida = []
    for caractere in titulo:
        if caractere == " ":
            saida.append("-")
        elif caractere in "-_":
            saida.append(caractere)
        elif unicodedata.category(caractere)[0] in "LMN":
            saida.append(caractere)
    return "".join(saida)


def ancoras_do_texto(texto):
    ancoras = set()
    vistos = {}
    for linha in sem_blocos_codigo(texto).splitlines():
        achado = re.match(r"#{1,6}\s+(.*\S)\s*$", linha)
        if not achado:
            continue
        slug = slug_github(achado.group(1))
        repeticoes = vistos.get(slug, 0)
        vistos[slug] = repeticoes + 1
        ancoras.add(slug if repeticoes == 0 else f"{slug}-{repeticoes}")
    return ancoras


def hash_copia(texto, pasta_relativa):
    def resolver(achado):
        destino = achado.group(1)
        if destino.startswith(("http://", "https://", "mailto:", "#")):
            return achado.group(0)
        caminho, separador, fragmento = destino.partition("#")
        if not caminho:
            return achado.group(0)
        resolvido = posixpath.normpath(
            posixpath.join(pasta_relativa, caminho)
        ) if pasta_relativa else posixpath.normpath(caminho)
        return f"]({resolvido}{separador}{fragmento})"

    normalizado = LINK_RE.sub(resolver, texto).strip()
    return hashlib.sha256(normalizado.encode("utf-8")).hexdigest()


def main():
    raiz = Path(__file__).resolve().parent.parent
    falhas = []

    arquivos = sorted(
        p for p in raiz.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(raiz).parts
    )
    textos = {}
    for arq in arquivos:
        try:
            textos[arq] = arq.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            pass

    # 1. Existência mínima e par de idiomas da skill
    if not (raiz / "README.md").is_file():
        falhas.append("falta README.md")
    tem_skill = (raiz / "SKILL.md").is_file()
    tem_skill_pt = (raiz / "SKILL.pt-BR.md").is_file()
    if tem_skill != tem_skill_pt:
        falhas.append(
            "SKILL.md e SKILL.pt-BR.md precisam existir juntos "
            f"(SKILL.md={tem_skill}, SKILL.pt-BR.md={tem_skill_pt})"
        )

    # 2. Frontmatter das skills
    skills = [
        p for p in arquivos
        if p.name in ("SKILL.md", "SKILL.pt-BR.md")
    ]
    for arq in skills:
        if arq in textos and not frontmatter_ok(textos[arq]):
            falhas.append(
                f"{arq.relative_to(raiz)}: sem frontmatter com "
                "name e description"
            )

    # 3. Links internos e âncoras
    links_conferidos = 0
    ancoras_conferidas = 0
    cache_ancoras = {}
    for arq in arquivos:
        if arq.suffix != ".md" or arq not in textos:
            continue
        for bruto in LINK_RE.findall(textos[arq]):
            if bruto.startswith(("http://", "https://", "mailto:")):
                continue
            caminho_bruto, _, fragmento = bruto.partition("#")
            destino = urllib.parse.unquote(caminho_bruto)
            alvo = Path(os.path.normpath(arq.parent / destino)) if destino else arq
            links_conferidos += 1
            if not alvo.exists():
                falhas.append(
                    f"{arq.relative_to(raiz)}: link quebrado -> {bruto}"
                )
                continue
            if fragmento and alvo.is_file() and alvo.suffix == ".md":
                ancoras_conferidas += 1
                if alvo not in cache_ancoras:
                    cache_ancoras[alvo] = ancoras_do_texto(
                        textos.get(alvo, "")
                    )
                if urllib.parse.unquote(fragmento) not in cache_ancoras[alvo]:
                    falhas.append(
                        f"{arq.relative_to(raiz)}: âncora inexistente "
                        f"-> {bruto}"
                    )

    # 4. Padrões proibidos (exceção declarada: este script)
    este_script = Path(__file__).resolve()
    for arq, texto in textos.items():
        if arq.resolve() == este_script:
            continue
        for nome, padrao in PADROES_PROIBIDOS:
            achado = padrao.search(texto)
            if achado:
                falhas.append(
                    f"{arq.relative_to(raiz)}: padrão proibido "
                    f"({nome}): {achado.group(0)!r}"
                )

    # 5. Paridade estrutural entre idiomas
    pares_conferidos = 0
    for rel_a, rel_b in PARES_IDIOMA:
        arq_a, arq_b = raiz / rel_a, raiz / rel_b
        if arq_a not in textos or arq_b not in textos:
            continue
        pares_conferidos += 1
        if niveis_titulo(textos[arq_a]) != niveis_titulo(textos[arq_b]):
            falhas.append(
                f"paridade de títulos divergente entre {rel_a} "
                f"({len(niveis_titulo(textos[arq_a]))} títulos) e "
                f"{rel_b} ({len(niveis_titulo(textos[arq_b]))} títulos): "
                "um idioma ficou para trás"
            )
        if textos[arq_a].count("```") != textos[arq_b].count("```"):
            falhas.append(
                f"paridade de blocos de código divergente entre "
                f"{rel_a} e {rel_b}"
            )

    # 6. Cópia em skills/<nome>/ conferida por hash contra a raiz
    copias_conferidas = 0
    if tem_skill:
        hash_raiz = hash_copia(textos[raiz / "SKILL.md"], "")
        for copia in sorted(raiz.glob("skills/*/SKILL.md")):
            copias_conferidas += 1
            pasta = copia.parent.relative_to(raiz).as_posix()
            hash_da_copia = hash_copia(textos.get(copia, ""), pasta)
            if hash_da_copia != hash_raiz:
                falhas.append(
                    f"{copia.relative_to(raiz)} divergente da "
                    f"SKILL.md da raiz (hash da cópia "
                    f"{hash_da_copia[:12]}, hash da raiz "
                    f"{hash_raiz[:12]}); regenere a cópia a partir "
                    "da raiz, nunca o contrário"
                )

    # 7. Código de convite exatamente uma vez por vitrine
    vitrines = sorted(raiz.glob("README*.md")) + (
        [raiz / "PORTFOLIO.md"] if (raiz / "PORTFOLIO.md").is_file() else []
    )
    for vitrine in vitrines:
        ocorrencias = textos.get(vitrine, "").count("59FREV")
        if ocorrencias != 1:
            falhas.append(
                f"{vitrine.name}: código de convite aparece "
                f"{ocorrencias} vez(es), esperado 1 "
                "(só no rodapé de apoio)"
            )

    print(f"Arquivos conferidos: {len(arquivos)}")
    print(f"Skills com frontmatter conferido: {len(skills)}")
    print(f"Links internos conferidos: {links_conferidos}")
    print(f"Âncoras conferidas: {ancoras_conferidas}")
    print(f"Pares de idioma conferidos: {pares_conferidos}")
    print(f"Cópias em skills/ conferidas por hash: {copias_conferidas}")
    print(f"Vitrines com convite conferido: {len(vitrines)}")
    if falhas:
        print(f"\n{len(falhas)} falha(s):")
        for falha in falhas:
            print(f"  - {falha}")
        return 1
    print("OK: repositório coerente, sem padrões proibidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
