"""Atualiza a biblioteca de inteligência de ameaças do agente (arsenal/inteligencia/).

Fontes oficiais e públicas (somente leitura, sem chave de API):
  - CISA KEV: vulnerabilidades que estão sendo exploradas de verdade.
  - NVD (NIST): CVEs publicados recentemente, filtrados por gravidade.
  - MITRE ATT&CK: lista de técnicas de ataque (opcional, arquivo grande).

Uso (na pasta do projeto):
  python tools/atualizar_inteligencia.py              # KEV + CVEs dos últimos 7 dias
  python tools/atualizar_inteligencia.py --dias 30    # CVEs dos últimos 30 dias
  python tools/atualizar_inteligencia.py --mitre      # também baixa o MITRE ATT&CK

Só usa a biblioteca padrão do Python. Os arquivos gerados ficam em
arsenal/inteligencia/ e NÃO vão para o GitHub (.gitignore).
"""

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

URL_KEV = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
URL_NVD = "https://services.nvd.nist.gov/rest/json/cves/2.0"
URL_MITRE = "https://raw.githubusercontent.com/mitre/cti/master/enterprise-attack/enterprise-attack.json"

PASTA = Path(__file__).resolve().parent.parent / "arsenal" / "inteligencia"
ESTADO = PASTA / "estado.json"
AGENTE = "fjsc-security-agent/1.0 (estudo de ciberseguranca)"


def baixar_json(url, tentativas=3):
    """Baixa um JSON de uma fonte oficial, com algumas novas tentativas."""
    pedido = urllib.request.Request(url, headers={"User-Agent": AGENTE})
    for tentativa in range(1, tentativas + 1):
        try:
            with urllib.request.urlopen(pedido, timeout=60) as resposta:
                return json.loads(resposta.read().decode("utf-8"))
        except Exception as erro:  # noqa: BLE001 - mostramos o erro de forma simples
            if tentativa == tentativas:
                raise RuntimeError(f"não foi possível baixar {url}: {erro}") from erro
            time.sleep(6 * tentativa)  # o NVD pede calma entre chamadas sem chave
    return None


def limpar(texto, limite=160):
    texto = " ".join(str(texto or "").split()).replace("|", "/")
    return texto if len(texto) <= limite else texto[: limite - 1] + "…"


def ler_estado():
    if ESTADO.exists():
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    return {}


def salvar_estado(estado):
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")


def atualizar_kev(estado):
    dados = baixar_json(URL_KEV)
    vulns = sorted(dados.get("vulnerabilities", []), key=lambda v: v.get("dateAdded", ""), reverse=True)
    vistos = set(estado.get("kev_ids", []))
    novos = [v for v in vulns if v.get("cveID") not in vistos]

    linhas = [
        "# CISA KEV — vulnerabilidades exploradas de verdade",
        "",
        f"Versão do catálogo: {dados.get('catalogVersion', '?')} · Total: {len(vulns)} · "
        f"Atualizado em: {datetime.now():%Y-%m-%d %H:%M}",
        "",
        "Fonte: https://www.cisa.gov/known-exploited-vulnerabilities-catalog",
        "",
        "| CVE | Fabricante / Produto | Nome | Adicionado | Ransomware? | Ação recomendada |",
        "|-----|----------------------|------|------------|-------------|------------------|",
    ]
    for v in vulns:
        linhas.append(
            f"| {v.get('cveID')} | {limpar(v.get('vendorProject'), 40)} / {limpar(v.get('product'), 40)} "
            f"| {limpar(v.get('vulnerabilityName'), 80)} | {v.get('dateAdded', '')} "
            f"| {v.get('knownRansomwareCampaignUse', '')} | {limpar(v.get('requiredAction'), 120)} |"
        )
    (PASTA / "kev.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")

    estado["kev_ids"] = [v.get("cveID") for v in vulns]
    return novos


def atualizar_nvd(dias, gravidade_minima):
    fim = datetime.now(timezone.utc)
    inicio = fim - timedelta(days=min(dias, 120))  # o NVD aceita no máximo 120 dias por consulta
    cves, indice = [], 0
    while True:
        parametros = urllib.parse.urlencode({
            "pubStartDate": inicio.strftime("%Y-%m-%dT%H:%M:%S.000"),
            "pubEndDate": fim.strftime("%Y-%m-%dT%H:%M:%S.000"),
            "resultsPerPage": 2000,
            "startIndex": indice,
        })
        dados = baixar_json(f"{URL_NVD}?{parametros}")
        lote = dados.get("vulnerabilities", [])
        cves.extend(lote)
        indice += len(lote)
        if not lote or indice >= dados.get("totalResults", 0):
            break
        time.sleep(6)  # respeita o limite de uso do NVD sem chave

    ordem = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1}
    escolhidos = []
    for item in cves:
        cve = item.get("cve", {})
        nota, nivel = None, ""
        metricas = cve.get("metrics", {})
        for chave in ("cvssMetricV40", "cvssMetricV31", "cvssMetricV30"):
            if metricas.get(chave):
                dados_cvss = metricas[chave][0].get("cvssData", {})
                nota, nivel = dados_cvss.get("baseScore"), dados_cvss.get("baseSeverity", "")
                break
        if ordem.get(nivel, 0) < ordem.get(gravidade_minima, 3):
            continue
        descricao = next((d.get("value") for d in cve.get("descriptions", []) if d.get("lang") == "en"), "")
        cwes = sorted({d.get("value") for w in cve.get("weaknesses", []) for d in w.get("description", [])})
        escolhidos.append((cve.get("published", "")[:10], cve.get("id"), nota, nivel, ", ".join(cwes), descricao))

    escolhidos.sort(key=lambda c: (c[0], c[2] or 0), reverse=True)
    linhas = [
        f"# CVEs recentes ({gravidade_minima} ou mais grave) — últimos {dias} dias",
        "",
        f"Total listado: {len(escolhidos)} · Atualizado em: {datetime.now():%Y-%m-%d %H:%M}",
        "",
        "Fonte: https://nvd.nist.gov/",
        "",
        "| Publicado | CVE | Nota | Gravidade | CWE | Resumo (inglês) |",
        "|-----------|-----|------|-----------|-----|-----------------|",
    ]
    for pub, cid, nota, nivel, cwes, desc in escolhidos:
        linhas.append(f"| {pub} | {cid} | {nota} | {nivel} | {cwes} | {limpar(desc, 200)} |")
    (PASTA / "cves-recentes.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return len(escolhidos)


def atualizar_mitre():
    dados = baixar_json(URL_MITRE)
    tecnicas = []
    for obj in dados.get("objects", []):
        if obj.get("type") != "attack-pattern" or obj.get("revoked") or obj.get("x_mitre_deprecated"):
            continue
        ref = next((r for r in obj.get("external_references", []) if r.get("source_name") == "mitre-attack"), {})
        taticas = ", ".join(sorted({f.get("phase_name", "") for f in obj.get("kill_chain_phases", [])}))
        tecnicas.append((ref.get("external_id", ""), obj.get("name", ""), taticas, ref.get("url", "")))
    tecnicas.sort()
    linhas = [
        "# MITRE ATT&CK (Enterprise) — técnicas",
        "",
        f"Total: {len(tecnicas)} · Atualizado em: {datetime.now():%Y-%m-%d %H:%M}",
        "",
        "Fonte: https://attack.mitre.org/",
        "",
        "| ID | Técnica | Táticas | Link |",
        "|----|---------|---------|------|",
    ]
    for tid, nome, taticas, url in tecnicas:
        linhas.append(f"| {tid} | {limpar(nome, 80)} | {taticas} | {url} |")
    (PASTA / "mitre-attack.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return len(tecnicas)


def main():
    parser = argparse.ArgumentParser(description="Atualiza a biblioteca de inteligência de ameaças.")
    parser.add_argument("--dias", type=int, default=7, help="dias de CVEs recentes do NVD (máx. 120)")
    parser.add_argument("--gravidade", default="HIGH", choices=["LOW", "MEDIUM", "HIGH", "CRITICAL"],
                        help="gravidade mínima dos CVEs listados (padrão: HIGH)")
    parser.add_argument("--mitre", action="store_true", help="também atualiza o MITRE ATT&CK (~50 MB)")
    parser.add_argument("--sem-nvd", action="store_true", help="não consulta o NVD")
    args = parser.parse_args()

    PASTA.mkdir(parents=True, exist_ok=True)
    estado = ler_estado()
    resumo = [f"# Novidades da última atualização ({datetime.now():%Y-%m-%d %H:%M})", ""]
    houve_erro = False

    try:
        novos = atualizar_kev(estado)
        print(f"✅ CISA KEV: {len(novos)} vulnerabilidade(s) nova(s) desde a última vez.")
        resumo.append(f"## CISA KEV: {len(novos)} nova(s)")
        resumo.extend(f"- {v.get('cveID')} — {limpar(v.get('vendorProject'), 40)} {limpar(v.get('product'), 40)}: "
                      f"{limpar(v.get('vulnerabilityName'), 100)} (adicionada em {v.get('dateAdded')})"
                      for v in novos[:200])
    except RuntimeError as erro:
        houve_erro = True
        print(f"⚠️  CISA KEV: {erro}")

    if not args.sem_nvd:
        try:
            total = atualizar_nvd(args.dias, args.gravidade)
            print(f"✅ NVD: {total} CVE(s) {args.gravidade}+ dos últimos {args.dias} dias.")
            resumo += ["", f"## NVD: {total} CVE(s) {args.gravidade}+ nos últimos {args.dias} dias (veja cves-recentes.md)"]
        except RuntimeError as erro:
            houve_erro = True
            print(f"⚠️  NVD: {erro}")

    if args.mitre:
        try:
            total = atualizar_mitre()
            print(f"✅ MITRE ATT&CK: {total} técnicas.")
        except RuntimeError as erro:
            houve_erro = True
            print(f"⚠️  MITRE ATT&CK: {erro}")

    if houve_erro:
        print("⚠️  Alguma fonte falhou: confira sua internet e tente de novo. A data da última atualização não foi alterada.")
    else:
        estado["ultima_atualizacao"] = datetime.now().isoformat(timespec="seconds")
    salvar_estado(estado)
    (PASTA / "novidades.md").write_text("\n".join(resumo) + "\n", encoding="utf-8")
    print(f"📂 Arquivos em: {PASTA}")
    return 1 if houve_erro else 0


if __name__ == "__main__":
    sys.exit(main())
