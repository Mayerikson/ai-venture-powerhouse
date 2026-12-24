"""Business indicators from a private CSV of real commercial events.

The file stays outside every Git repository: the portfolio repositories are public.
Unknown values are reported as unknown, never as zero.

    python scripts/business_results.py --init C:\\privado\\resultados.csv
    python scripts/business_results.py C:\\privado\\resultados.csv [--hour-rate 20] [--max-hours 25] [--max-days 30]
"""
from __future__ import annotations
import argparse
import csv
from datetime import date
from decimal import Decimal
import io
from pathlib import Path
import re
import sys

FIELDS = ["data", "projeto", "oferta", "evento", "cliente", "ref", "valor_brl", "horas",
          "qualidade", "etapas_auto", "etapas_total", "evidencia"]
PROJECTS = {"AVP", "BIBLR", "ICS", "PIA"}
MONEY = {"recebimento", "devolucao", "despesa"}
EVENTS = MONEY | {"conversa", "proposta", "entrega_aceita", "entrega_recusada", "trabalho"}
CODE = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,19}")

def inside_git(path):
    return any((parent / ".git").exists() for parent in Path(path).resolve().parents)

def number(text, name):
    text = text.strip()
    if not text:
        return None
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d{1,2})?", text):  # 1.200 and 1.200,50 are thousands in pt-BR
        text = text.replace(".", "")
    elif not re.fullmatch(r"\d+([.,]\d{1,2})?", text):
        raise ValueError(f"{name} deve ser zero ou positivo, com até duas casas: {text}")
    return Decimal(text.replace(",", "."))

def day(text):
    if re.fullmatch(r"\d{2}/\d{2}/\d{4}", text):  # Excel in Portuguese rewrites ISO dates this way
        text = "-".join(reversed(text.split("/")))
    return date.fromisoformat(text)

def parse_row(raw):
    if None in raw or None in raw.values():
        raise ValueError("número de colunas diferente do cabeçalho")
    row = {k: v.strip() for k, v in raw.items()}
    row["data"] = day(row["data"])
    row["evento"], row["projeto"] = row["evento"].lower(), row["projeto"].upper()
    if row["evento"] not in EVENTS:
        raise ValueError("evento desconhecido: " + row["evento"])
    if row["projeto"] not in PROJECTS:
        raise ValueError("projeto desconhecido: " + row["projeto"])
    if not row["oferta"] or not row["ref"]:
        raise ValueError("oferta e ref são obrigatórios")
    if row["cliente"] and not CODE.fullmatch(row["cliente"]):
        raise ValueError("cliente deve ser um código curto que comece por letra, sem nome completo, e-mail ou telefone")
    for name in ("valor_brl", "horas", "qualidade", "etapas_auto", "etapas_total"):
        row[name] = number(row[name], name)
    if row["evento"] in MONEY and not row["valor_brl"]:
        raise ValueError(row["evento"] + " exige valor_brl maior que zero")
    if row["evento"] not in MONEY and row["valor_brl"] is not None:
        raise ValueError(row["evento"] + " não aceita valor_brl; dinheiro só em recebimento, devolucao ou despesa")
    if row["evento"] in {"recebimento", "devolucao"} and not (row["evidencia"] and row["cliente"]):
        raise ValueError(row["evento"] + " exige cliente e evidencia do pagamento")
    if row["qualidade"] is not None and not 1 <= row["qualidade"] <= 5:
        raise ValueError("qualidade vai de 1 a 5")
    auto, total = row["etapas_auto"], row["etapas_total"]
    if (auto is None) != (total is None) or (total is not None and (total == 0 or auto > total)):
        raise ValueError("etapas_auto e etapas_total andam juntas, e auto não passa do total")
    return row

def load(path):
    data = Path(path).read_bytes()
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:  # Excel's plain CSV export
        text = data.decode("cp1252")
    with io.StringIO(text, newline="") as handle:
        reader = csv.DictReader(handle, delimiter=";")
        if reader.fieldnames != FIELDS:
            raise ValueError("cabeçalho diferente do esperado; gere um arquivo com --init")
        rows, seen = [], {}
        for raw in reader:
            line = reader.line_num
            if not any(raw.get(k) for k in FIELDS):
                continue
            try:
                row = parse_row(raw)
            except ValueError as exc:
                raise ValueError(f"linha {line}: {exc}") from None
            key = (row["projeto"], row["oferta"], row["evento"], row["ref"])
            if key in seen:
                raise ValueError(f"linha {line}: repete a linha {seen[key]}; corrija a original em vez de somar outra")
            seen[key] = line
            rows.append(row)
    return rows

def indicators(rows, hour_rate=None):
    def total(event):
        return sum((r["valor_brl"] for r in rows if r["evento"] == event), Decimal(0))
    def count(event):
        return sum(r["evento"] == event for r in rows)
    revenue, cost = total("recebimento") - total("devolucao"), total("despesa")
    result, hours = revenue - cost, sum((r["horas"] or Decimal(0) for r in rows), Decimal(0))
    paid = {}
    for r in rows:
        if r["evento"] == "recebimento":
            paid[r["cliente"]] = paid.get(r["cliente"], 0) + 1
    quality = [r["qualidade"] for r in rows if r["qualidade"] is not None]
    steps = sum((r["etapas_total"] or Decimal(0) for r in rows), Decimal(0))
    auto = sum((r["etapas_auto"] or Decimal(0) for r in rows), Decimal(0))
    invested = None if hour_rate is None else cost + hours * hour_rate
    return {
        "conversas": count("conversa"), "propostas": count("proposta"), "recebimentos": count("recebimento"),
        "clientes_pagantes": len(paid), "clientes_recorrentes": sum(n > 1 for n in paid.values()),
        "entregas_aceitas": count("entrega_aceita"), "entregas_recusadas": count("entrega_recusada"),
        "receita_liquida": revenue, "custos": cost, "resultado": result, "horas": hours,
        "sem_horas": sum(r["horas"] is None and r["evento"] not in MONEY for r in rows),
        "margem_pct": None if revenue <= 0 else result / revenue * 100,
        "resultado_por_hora": None if not hours else result / hours,
        "qualidade_media": None if not quality else sum(quality) / len(quality),
        "automacao_pct": None if not steps else auto / steps * 100,
        "retorno": None if not invested else result / invested,
    }

def limits(rows, today, max_hours=None, max_days=None):
    """The ceiling counts what was spent until the first payment."""
    paid = min((r["data"] for r in rows if r["evento"] == "recebimento"), default=None)
    if paid or not rows:
        return []
    notes, hours = [], sum((r["horas"] or Decimal(0) for r in rows), Decimal(0))
    days = (today - min(r["data"] for r in rows)).days
    if max_hours is not None and hours >= max_hours:
        notes.append(f"PARAR E DECIDIR: {shown(hours)} h sem pagamento (teto {shown(max_hours)} h)")
    if max_days is not None and days >= max_days:
        notes.append(f"PARAR E DECIDIR: {days} dias sem pagamento (teto {max_days})")
    return notes

def shown(value):
    if value is None:
        return "desconhecido"
    return str(value) if isinstance(value, int) else f"{value:.2f}".replace(".", ",")

def main(argv=None):
    parser = argparse.ArgumentParser(description="Indicadores de resultados comerciais reais")
    parser.add_argument("arquivo", type=Path)
    parser.add_argument("--init", action="store_true", help="cria o CSV vazio, com o cabeçalho")
    parser.add_argument("--hour-rate", type=Decimal, help="valor da sua hora, para calcular o retorno")
    parser.add_argument("--max-hours", type=Decimal)
    parser.add_argument("--max-days", type=int)
    args = parser.parse_args(argv)
    try:
        if inside_git(args.arquivo):
            raise ValueError("guarde este arquivo fora de qualquer repositório Git")
        if args.init:
            with args.arquivo.open("x", encoding="utf-8-sig", newline="") as handle:
                csv.writer(handle, delimiter=";").writerow(FIELDS)
            print("Criado:", args.arquivo)
            return 0
        rows, groups = load(args.arquivo), {}
        for row in rows:
            groups.setdefault((row["projeto"], row["oferta"]), []).append(row)
        if not rows:
            print("Nenhum evento registrado.")
        for (project, offer), items in sorted(groups.items()):
            print(f"\n{project} · {offer}")
            for name, value in indicators(items, args.hour_rate).items():
                print(f"  {name:<21} {shown(value)}")
            for note in limits(items, date.today(), args.max_hours, args.max_days):
                print("  " + note)
        return 0
    except (OSError, ValueError) as exc:
        print("ERRO:", exc, file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
