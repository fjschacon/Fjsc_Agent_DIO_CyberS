"""Gera o catálogo numerado do arsenal (arsenal/INDICE.md).

O agente usa este catálogo para mostrar ao estudante, em lista numerada,
tudo o que ele já tem guardado: anotações de Red/Blue/Purple Team, aulas,
logs, casos resolvidos e análises de amostras da quarentena.

Uso (na pasta do projeto):
  py tools/indexar_arsenal.py

Só lê arquivos de texto (.md, .txt, .log, .csv, .json) e nunca abre nem copia
amostras da quarentena: da quarentena, lista apenas os README.md e analise.md.
O INDICE.md fica dentro de arsenal/, que não vai para o GitHub.
"""

import sys
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARSENAL = RAIZ / "arsenal"
QUARENTENA = RAIZ / "quarentena"
SAIDA = ARSENAL / "INDICE.md"
TEXTO = {".md", ".txt", ".log", ".csv", ".json"}
IMAGENS = {".png", ".jpg", ".jpeg", ".gif", ".webp"}

GRUPOS = [
    ("🔴 Red Team (ataque)", ARSENAL / "red-team"),
    ("🔵 Blue Team (defesa)", ARSENAL / "blue-team"),
    ("🟣 Purple Team (ataque × defesa)", ARSENAL / "purple-team"),
    ("📚 Aulas e laboratório", ARSENAL / "aulas"),
    ("📜 Logs", ARSENAL / "logs"),
]


def titulo_e_resumo(arquivo):
    """Devolve o primeiro título e a primeira frase útil do arquivo."""
    titulo, resumo = "", ""
    try:
        with open(arquivo, encoding="utf-8", errors="ignore") as f:
            for _, linha in zip(range(60), f):
                limpa = linha.strip()
                if not limpa or limpa.startswith(("---", "```", "|", ">", "<!--")):
                    continue
                if limpa.startswith("#"):
                    if not titulo:
                        titulo = limpa.lstrip("#").strip()
                    continue
                if not resumo and len(limpa) > 25:
                    resumo = limpa.lstrip("-*0123456789. ").strip()
                if titulo and resumo:
                    break
    except OSError:
        pass
    nome = arquivo.stem.replace("-", " ").replace("_", " ")
    resumo = " ".join(resumo.replace("|", "/").split())
    if len(resumo) > 110:
        resumo = resumo[:109] + "…"
    return (titulo or nome)[:80], resumo


def listar(pasta):
    if not pasta.exists():
        return []
    return sorted(
        p for p in pasta.rglob("*")
        if p.is_file() and p.suffix.lower() in TEXTO and p.name not in {"README.md", ".gitkeep"}
    )


def main():
    linhas = [
        "# 📚 Catálogo do arsenal",
        "",
        f"Gerado em {datetime.now():%Y-%m-%d %H:%M} por `tools/indexar_arsenal.py`. "
        "Para atualizar depois de colocar material novo: `py tools/indexar_arsenal.py`.",
        "",
        "Cada item tem um número. Peça ao agente: \"abra o item 7\".",
        "",
    ]
    n = 0
    total = 0

    def secao(nome, itens):
        nonlocal n, total
        if not itens:
            return
        linhas.extend([f"## {nome}", ""])
        for caminho, titulo, resumo in itens:
            n += 1
            total += 1
            rel = caminho.relative_to(RAIZ).as_posix()
            linhas.append(f"{n}. **{titulo}** — `{rel}`" + (f"  \n   {resumo}" if resumo else ""))
        linhas.append("")

    for nome, pasta in GRUPOS:
        secao(nome, [(p, *titulo_e_resumo(p)) for p in listar(pasta)])

    soltos = sorted(p for p in ARSENAL.glob("*") if p.is_file() and p.suffix.lower() in TEXTO
                    and p.name not in {"README.md", "INDICE.md"})
    secao("📄 Outros materiais", [(p, *titulo_e_resumo(p)) for p in soltos])

    imagens = sorted(p for p in ARSENAL.rglob("*") if p.is_file() and p.suffix.lower() in IMAGENS)
    secao("🖼️ Prints e imagens", [(p, p.stem.replace("-", " ").replace("_", " "), "") for p in imagens])

    casos = []
    pasta_casos = ARSENAL / "casos"
    if pasta_casos.exists():
        for rel in sorted(pasta_casos.glob("*/relatorio.md")):
            titulo, resumo = titulo_e_resumo(rel)
            casos.append((rel, titulo, resumo))
    secao("🧠 Casos já resolvidos", casos)

    amostras = []
    if QUARENTENA.exists():
        for analise in sorted(QUARENTENA.glob("*/*/analise.md")):
            titulo, resumo = titulo_e_resumo(analise)
            amostras.append((analise, titulo, resumo))
    secao("🧪 Amostras analisadas (quarentena)", amostras)

    if total == 0:
        linhas.append("_Ainda não há material. Coloque arquivos .md ou .txt nas pastas do arsenal._")

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"✅ Catálogo criado com {total} item(ns): {SAIDA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
