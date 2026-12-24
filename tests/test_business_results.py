from datetime import date
from decimal import Decimal
import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "business_results.py"
SPEC = importlib.util.spec_from_file_location("business_results", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

# Synthetic data only.
SALE = [
    "2027-01-04;BIBLR;teste;conversa;C1;c-1;;1,5;;;;",
    "2027-01-05;BIBLR;teste;proposta;C1;p-1;;0,5;;;;",
    "2027-01-06;BIBLR;teste;recebimento;C1;r-1;100,00;;;;;comprovante 1",
    "2027-01-07;BIBLR;teste;despesa;;d-1;10,00;;;;;recibo",
    "2027-01-08;BIBLR;teste;entrega_aceita;C1;e-1;;3;4;6;8;aceite",
]

class BusinessResultsTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "resultados.csv"

    def load(self, *lines):
        self.path.write_text("\n".join([";".join(MODULE.FIELDS), *lines]) + "\n", encoding="utf-8")
        return MODULE.load(self.path)

    def test_indicators_of_a_paid_delivery(self):
        got = MODULE.indicators(self.load(*SALE), hour_rate=Decimal(20))
        self.assertEqual((got["receita_liquida"], got["custos"], got["resultado"]), (100, 10, 90))
        self.assertEqual((got["margem_pct"], got["horas"], got["resultado_por_hora"]), (90, 5, 18))
        self.assertEqual((got["qualidade_media"], got["automacao_pct"]), (4, 75))
        self.assertEqual(got["retorno"], Decimal(90) / Decimal(110))
        self.assertEqual((got["clientes_pagantes"], got["clientes_recorrentes"]), (1, 0))

    def test_missing_data_is_unknown_not_zero(self):
        got = MODULE.indicators(self.load(SALE[0]))
        for name in ("margem_pct", "qualidade_media", "automacao_pct", "retorno"):
            self.assertIsNone(got[name])
        self.assertEqual(MODULE.shown(None), "desconhecido")

    def test_second_payment_counts_as_recurrence_and_refund_reduces_revenue(self):
        rows = self.load(*SALE, "2027-02-01;BIBLR;teste;recebimento;C1;r-2;50;;;;;comprovante 2",
                         "2027-02-02;BIBLR;teste;devolucao;C1;v-1;20;;;;;estorno")
        got = MODULE.indicators(rows)
        self.assertEqual((got["receita_liquida"], got["clientes_recorrentes"]), (130, 1))

    def test_same_event_cannot_be_added_twice(self):
        with self.assertRaisesRegex(ValueError, "linha 7: repete a linha 4"):
            self.load(*SALE, SALE[2].replace("100,00", "120,00"))

    def test_rejects_unsafe_or_invalid_rows(self):
        cases = {
            "evidencia": SALE[2].replace("comprovante 1", ""),
            "código curto": SALE[0].replace("C1", "pessoa@exemplo.test"),
            "comece": SALE[0].replace("C1", "11999990000"),
            "não aceita valor_brl": SALE[1].replace("p-1;;", "p-1;500;"),
            "evento desconhecido": SALE[0].replace("conversa", "clique"),
            "zero ou positivo": SALE[2].replace("100,00", "-5"),
            "número de colunas": SALE[0] + ";extra",
            "1 a 5": SALE[4].replace(";3;4;", ";3;9;"),
        }
        for message, line in cases.items():
            with self.subTest(message), self.assertRaisesRegex(ValueError, message):
                self.load(line)

    def test_reads_what_excel_in_portuguese_writes(self):
        for text, value in (("1.200", 1200), ("1.200,50", Decimal("1200.5")), ("80,5", Decimal("80.5")), ("80.5", Decimal("80.5"))):
            self.assertEqual(MODULE.number(text, "x"), value)
        with self.assertRaises(ValueError):
            MODULE.number("1200.500", "x")
        rows = self.load(SALE[0].replace("2027-01-04", "04/01/2027"), ";" * (len(MODULE.FIELDS) - 1))
        self.assertEqual([r["data"] for r in rows], [date(2027, 1, 4)])
        self.path.write_bytes(self.path.read_text(encoding="utf-8").replace("teste", "vídeo").encode("cp1252"))
        self.assertEqual(MODULE.load(self.path)[0]["oferta"], "vídeo")

    def test_ceiling_applies_until_the_first_payment(self):
        unpaid = self.load(SALE[0].replace("1,5", "25"))
        self.assertEqual(len(MODULE.limits(unpaid, date(2027, 2, 3), Decimal(25), 30)), 2)
        self.assertEqual(MODULE.limits(self.load(*SALE), date(2027, 6, 1), Decimal(1), 1), [])

    def test_refuses_a_file_inside_a_repository(self):
        (self.path.parent / ".git").mkdir()
        self.assertEqual(MODULE.main(["--init", str(self.path)]), 1)
        self.assertFalse(self.path.exists())

    def test_init_creates_a_readable_file_and_never_overwrites(self):
        self.assertEqual(MODULE.main(["--init", str(self.path)]), 0)
        self.assertEqual(MODULE.load(self.path), [])
        self.assertEqual(MODULE.main(["--init", str(self.path)]), 1)

if __name__ == "__main__":
    unittest.main()
