import unittest

from algoritmos.mmc import mmc, mmc_de_varios


class TestMmc(unittest.TestCase):
    def test_casos_comuns(self):
        self.assertEqual(mmc(4, 6), 12)
        self.assertEqual(mmc(6, 4), 12)
        self.assertEqual(mmc(21, 6), 42)

    def test_coprimos(self):
        self.assertEqual(mmc(7, 9), 63)

    def test_iguais_e_multiplos(self):
        self.assertEqual(mmc(8, 8), 8)
        self.assertEqual(mmc(3, 12), 12)

    def test_com_zero(self):
        self.assertEqual(mmc(0, 7), 0)
        self.assertEqual(mmc(7, 0), 0)
        self.assertEqual(mmc(0, 0), 0)

    def test_negativos(self):
        self.assertEqual(mmc(-4, 6), 12)
        self.assertEqual(mmc(4, -6), 12)
        self.assertEqual(mmc(-4, -6), 12)

    def test_menor_multiplo_por_forca_bruta(self):
        for a in range(1, 21):
            for b in range(1, 21):
                with self.subTest(a=a, b=b):
                    esperado = a
                    while esperado % b != 0:
                        esperado += a
                    self.assertEqual(mmc(a, b), esperado)

    def test_numeros_grandes(self):
        self.assertEqual(mmc(10**30, 10**20), 10**30)

    def test_entradas_invalidas(self):
        for a, b in [(4.0, 2), (4, "2"), (True, 2), (None, 0)]:
            with self.subTest(a=a, b=b):
                with self.assertRaises(ValueError):
                    mmc(a, b)


class TestMmcDeVarios(unittest.TestCase):
    def test_varios_numeros(self):
        self.assertEqual(mmc_de_varios([2, 3, 4]), 12)
        self.assertEqual(mmc_de_varios(range(1, 11)), 2520)

    def test_um_elemento(self):
        self.assertEqual(mmc_de_varios([7]), 7)
        self.assertEqual(mmc_de_varios([-7]), 7)

    def test_duplicados_e_zero(self):
        self.assertEqual(mmc_de_varios([5, 5, 5]), 5)
        self.assertEqual(mmc_de_varios([5, 0, 3]), 0)

    def test_entradas_invalidas(self):
        with self.assertRaises(ValueError):
            mmc_de_varios([])
        with self.assertRaises(ValueError):
            mmc_de_varios([2, 1.5])


if __name__ == "__main__":
    unittest.main()
