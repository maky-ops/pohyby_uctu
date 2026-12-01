import unittest
from datetime import date
from unittest.mock import MagicMock, patch
from kod import (
    CsobCsvZdroj,
    KlicovaSlovaKategorizace,
    MonetaCsvZdroj,
    roztrid_transakce,
    Transakce,
    GeminiKategorizace,
)




class TestProgramu(unittest.TestCase):
    def test_nacteni_a_roztrideni(self):
        transakce = []
        transakce.extend(CsobCsvZdroj("testovaci_data/csob_bezny.csv").nacti_transakce())
        transakce.extend(MonetaCsvZdroj("testovaci_data/moneta_bezny.csv").nacti_transakce())

        self.assertGreater(len(transakce), 0)  # Ověří, že se něco načetlo

        roztrid_transakce(transakce)
        povolene_typy = {"PŘÍJEM", "VÝDAJ", "PŘEVOD"}
        for t in transakce:
            self.assertIn(t.typ, povolene_typy)

    def test_kategorizace(self):
        transakce = CsobCsvZdroj("testovaci_data/csob_bezny.csv").nacti_transakce()
        roztrid_transakce(transakce)

        kategorizator = KlicovaSlovaKategorizace()
        for t in transakce:
            if t.typ == "VÝDAJ":
                kat = kategorizator.urci_kategorii(t)
                self.assertNotEqual(kat, "Nezařazeno")

    @patch("kod.genai.Client")
    def test_gemini_kategorizace(self, mock_client_cls):
        vydaj = Transakce(
            id_transakce="1",
            muj_ucet="111111/0300",
            datum=date(2026, 5, 11),
            castka=-250.0,
            mena="CZK",
            protiucet="888888/0100",
            popis="Platba kartou Kino Lucerna",
        )

        # 1. Simulace úspěšné odpovědi z AI
        mock_instance = MagicMock()
        mock_instance.models.generate_content.return_value.text = '```json\n{"0": "Zábava"}\n```'
        mock_client_cls.return_value = mock_instance

        ai = GeminiKategorizace("falesny-klic", ["Potraviny", "Zábava"])
        self.assertEqual(ai.urci_kategorie_hromadne([vydaj]), ["Zábava"])

        # 2. Simulace výpadku API -> bezpečný návrat "Ostatní"
        mock_instance.models.generate_content.side_effect = RuntimeError("API nedostupné")
        self.assertEqual(ai.urci_kategorie_hromadne([vydaj]), ["Ostatní"])


if __name__ == "__main__":
    unittest.main()