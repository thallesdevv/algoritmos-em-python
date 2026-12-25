import unittest

from algoritmos.diffie_hellman import (
    chave_publica,
    eh_gerador,
    gerar_par_de_chaves,
    potencia_modular,
    segredo_compartilhado,
)


class TestDiffieHellman(unittest.TestCase):
    def test_exemplo_classico(self):
        self.assertEqual(chave_publica(6, 23, 5), 8)
        self.assertEqual(chave_publica(15, 23, 5), 19)
        self.assertEqual(segredo_compartilhado(19, 6, 23), 2)
        self.assertEqual(segredo_compartilhado(8, 15, 23), 2)

    def test_potencia_modular_confere_com_pow(self):
        for base in range(-5, 12):
            for expoente in range(12):
                for modulo in range(1, 12):
                    with self.subTest(base=base, expoente=expoente, modulo=modulo):
                        self.assertEqual(
                            potencia_modular(base, expoente, modulo),
                            pow(base, expoente, modulo),
                        )

    def test_potencia_modular_invalida(self):
        with self.assertRaises(ValueError):
            potencia_modular(2, -1, 7)
        with self.assertRaises(ValueError):
            potencia_modular(2, 3, 0)

    def test_gerador_confere_com_forca_bruta(self):
        for p in (2, 3, 5, 7, 11, 13, 23):
            for g in range(p):
                with self.subTest(p=p, g=g):
                    potencias = {pow(g, e, p) for e in range(1, p)}
                    self.assertEqual(eh_gerador(g, p), potencias == set(range(1, p)))

    def test_gerador_exige_primo(self):
        for p in (-7, 0, 1, 4, 9, 21):
            with self.subTest(p=p), self.assertRaises(ValueError):
                eh_gerador(2, p)

    def test_pares_sorteados_chegam_ao_mesmo_segredo(self):
        for p, g in ((5, 2), (23, 5), (2**127 - 1, 3)):
            for _ in range(20):
                privada_a, publica_a = gerar_par_de_chaves(p, g)
                privada_b, publica_b = gerar_par_de_chaves(p, g)
                self.assertEqual(
                    segredo_compartilhado(publica_b, privada_a, p),
                    segredo_compartilhado(publica_a, privada_b, p),
                )

    def test_parametros_invalidos(self):
        for p, g in ((3, 2), (10, 3), (23, 1), (23, 22), (23, -5)):
            with self.subTest(p=p, g=g):
                with self.assertRaises(ValueError):
                    chave_publica(1, p, g)
                with self.assertRaises(ValueError):
                    gerar_par_de_chaves(p, g)

    def test_chave_privada_fora_do_intervalo(self):
        for privada in (-1, 0, 22):
            with self.subTest(privada=privada):
                with self.assertRaises(ValueError):
                    chave_publica(privada, 23, 5)
                with self.assertRaises(ValueError):
                    segredo_compartilhado(8, privada, 23)

    def test_rejeita_chave_publica_degenerada(self):
        for publica in (-1, 0, 1, 22, 23):
            with self.subTest(publica=publica), self.assertRaises(ValueError):
                segredo_compartilhado(publica, 6, 23)


if __name__ == "__main__":
    unittest.main()
