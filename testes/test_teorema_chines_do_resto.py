import unittest
from itertools import product
from math import lcm

from algoritmos.teorema_chines_do_resto import teorema_chines_do_resto


class TestTeoremaChinesDoResto(unittest.TestCase):
    def test_exemplo_classico_de_sun_tzu(self):
        self.assertEqual(teorema_chines_do_resto([2, 3, 2], [3, 5, 7]), (23, 105))

    def test_uma_congruencia(self):
        self.assertEqual(teorema_chines_do_resto([4], [9]), (4, 9))

    def test_restos_fora_do_intervalo_sao_normalizados(self):
        self.assertEqual(teorema_chines_do_resto([13], [9]), (4, 9))
        self.assertEqual(teorema_chines_do_resto([-1, -1], [3, 5]), (14, 15))

    def test_restos_zero(self):
        self.assertEqual(teorema_chines_do_resto([0, 0, 0], [3, 5, 7]), (0, 105))

    def test_modulo_um_nao_restringe(self):
        self.assertEqual(teorema_chines_do_resto([0, 2], [1, 5]), (2, 5))

    def test_congruencias_repetidas(self):
        self.assertEqual(teorema_chines_do_resto([2, 2], [5, 5]), (2, 5))

    def test_modulos_nao_coprimos(self):
        self.assertEqual(teorema_chines_do_resto([1, 3], [4, 6]), (9, 12))

    def test_sistema_sem_solucao(self):
        with self.assertRaises(ValueError):
            teorema_chines_do_resto([0, 1], [2, 4])
        with self.assertRaises(ValueError):
            teorema_chines_do_resto([1, 2], [5, 5])

    def test_compara_com_forca_bruta(self):
        for modulos in product(range(1, 7), repeat=3):
            total = lcm(*modulos)
            for restos in product(*(range(modulo) for modulo in modulos)):
                esperado = next(
                    (
                        x
                        for x in range(total)
                        if all(x % m == r for r, m in zip(restos, modulos))
                    ),
                    None,
                )
                with self.subTest(restos=restos, modulos=modulos):
                    if esperado is None:
                        with self.assertRaises(ValueError):
                            teorema_chines_do_resto(restos, modulos)
                    else:
                        self.assertEqual(
                            teorema_chines_do_resto(restos, modulos),
                            (esperado, total),
                        )

    def test_numeros_grandes(self):
        segredo = 123456789012345678901234567890
        modulos = [2**61 - 1, 2**31 - 1, 10**9 + 7]
        restos = [segredo % modulo for modulo in modulos]
        solucao, total = teorema_chines_do_resto(restos, modulos)
        self.assertEqual(total, modulos[0] * modulos[1] * modulos[2])
        self.assertEqual(solucao, segredo % total)

    def test_entradas_invalidas(self):
        casos = [
            ([], []),
            ([1, 2], [3]),
            ([1], [0]),
            ([1], [-5]),
            ([1.5], [3]),
            ([1], [3.0]),
            ([True], [3]),
        ]
        for restos, modulos in casos:
            with self.subTest(restos=restos, modulos=modulos):
                with self.assertRaises(ValueError):
                    teorema_chines_do_resto(restos, modulos)


if __name__ == "__main__":
    unittest.main()
