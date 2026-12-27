import unittest

from algoritmos.soundex import soam_parecido, soundex


class TestSoundex(unittest.TestCase):
    def test_nomes_conhecidos(self):
        casos = {
            "Robert": "R163",
            "Rubin": "R150",
            "Washington": "W252",
            "Gutierrez": "G362",
            "Jackson": "J250",
        }
        for nome, codigo in casos.items():
            with self.subTest(nome=nome):
                self.assertEqual(soundex(nome), codigo)

    def test_completa_com_zeros(self):
        self.assertEqual(soundex("Lee"), "L000")
        self.assertEqual(soundex("A"), "A000")

    def test_corta_codigo_longo(self):
        self.assertEqual(soundex("Washingtonsmith"), "W252")

    def test_letras_duplicadas_contam_uma_vez(self):
        self.assertEqual(soundex("Holmmes"), soundex("Holmes"))

    def test_segunda_letra_com_o_som_da_primeira(self):
        self.assertEqual(soundex("Pfister"), "P236")
        self.assertEqual(soundex("Lloyd"), "L300")

    def test_h_e_w_nao_separam_consoantes(self):
        self.assertEqual(soundex("Ashcraft"), "A261")
        self.assertEqual(soundex("Bwb"), "B000")

    def test_vogal_separa_consoantes(self):
        self.assertEqual(soundex("Tymczak"), "T522")
        self.assertEqual(soundex("Bab"), "B100")

    def test_ignora_caixa_acentos_e_separadores(self):
        self.assertEqual(soundex("JOÃO"), soundex("joao"))
        self.assertEqual(soundex("Gonçalves"), soundex("Goncalves"))
        self.assertEqual(soundex("O'Hara"), soundex("Ohara"))
        self.assertEqual(soundex(" Ana-Maria "), soundex("AnaMaria"))

    def test_soam_parecido(self):
        self.assertTrue(soam_parecido("Souza", "Sousa"))
        self.assertFalse(soam_parecido("Souza", "Silva"))

    def test_nome_sem_letras(self):
        for nome in ("", "   ", "-'"):
            with self.subTest(nome=nome), self.assertRaises(ValueError):
                soundex(nome)

    def test_caracteres_invalidos(self):
        for nome in ("Ana1", "123", "a@b", "Иван"):
            with self.subTest(nome=nome), self.assertRaises(ValueError):
                soundex(nome)


if __name__ == "__main__":
    unittest.main()
