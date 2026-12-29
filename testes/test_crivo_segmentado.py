import unittest

from algoritmos.crivo_de_eratostenes import crivo_de_eratostenes
from algoritmos.crivo_segmentado import crivo_segmentado, gerar_primos


class TestCrivoSegmentado(unittest.TestCase):
    def test_intervalo_comum(self):
        self.assertEqual(crivo_segmentado(10, 30), [11, 13, 17, 19, 23, 29])

    def test_extremos_fazem_parte_do_intervalo(self):
        self.assertEqual(crivo_segmentado(7, 13), [7, 11, 13])

    def test_zero_e_um_nao_sao_primos(self):
        self.assertEqual(crivo_segmentado(0, 0), [])
        self.assertEqual(crivo_segmentado(0, 1), [])
        self.assertEqual(crivo_segmentado(0, 2), [2])

    def test_intervalo_de_um_numero(self):
        self.assertEqual(crivo_segmentado(97, 97), [97])
        self.assertEqual(crivo_segmentado(49, 49), [])

    def test_intervalo_sem_primos(self):
        self.assertEqual(crivo_segmentado(114, 126), [])

    def test_igual_ao_crivo_comum(self):
        self.assertEqual(crivo_segmentado(0, 100_000), crivo_de_eratostenes(100_000))

    def test_todos_os_intervalos_pequenos(self):
        primos = crivo_de_eratostenes(60)
        for inicio in range(61):
            for fim in range(inicio, 61):
                esperado = [primo for primo in primos if inicio <= primo <= fim]
                with self.subTest(inicio=inicio, fim=fim):
                    self.assertEqual(crivo_segmentado(inicio, fim), esperado)

    def test_tamanho_do_bloco_nao_muda_o_resultado(self):
        esperado = [primo for primo in crivo_de_eratostenes(1000) if primo >= 50]
        for tamanho in (1, 2, 7, 31, 100, 951, 5000):
            with self.subTest(tamanho=tamanho):
                self.assertEqual(crivo_segmentado(50, 1000, tamanho), esperado)

    def test_quadrado_de_primo_grande(self):
        quadrado = 1_000_003**2
        self.assertNotIn(quadrado, crivo_segmentado(quadrado - 50, quadrado + 50))

    def test_gerador_entrega_um_primo_por_vez(self):
        primos = gerar_primos(10**9, 10**12)
        self.assertEqual(next(primos), 1_000_000_007)
        self.assertEqual(next(primos), 1_000_000_009)

    def test_intervalo_invalido(self):
        for inicio, fim in ((10, 5), (-3, 10), (-5, -1)):
            with self.subTest(inicio=inicio, fim=fim):
                with self.assertRaises(ValueError):
                    crivo_segmentado(inicio, fim)

    def test_tipos_invalidos(self):
        for inicio, fim in ((1.5, 10), (1, "10"), (True, 10), (1, None)):
            with self.subTest(inicio=inicio, fim=fim):
                with self.assertRaises(ValueError):
                    crivo_segmentado(inicio, fim)

    def test_tamanho_de_bloco_invalido(self):
        for tamanho in (0, -1, 2.5, True):
            with self.subTest(tamanho=tamanho):
                with self.assertRaises(ValueError):
                    crivo_segmentado(1, 10, tamanho)

    def test_gerador_valida_antes_de_iterar(self):
        with self.assertRaises(ValueError):
            gerar_primos(10, 5)


if __name__ == "__main__":
    unittest.main()
