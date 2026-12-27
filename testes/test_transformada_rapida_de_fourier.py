import cmath
import math
import random
import unittest

from algoritmos.transformada_rapida_de_fourier import (
    fft,
    fft_inversa,
    multiplicar_polinomios,
)


def dft_ingenua(sinal):
    n = len(sinal)
    return [
        sum(x * cmath.exp(-2j * cmath.pi * j * k / n) for j, x in enumerate(sinal))
        for k in range(n)
    ]


class TestTransformadaRapidaDeFourier(unittest.TestCase):
    def assertListaProxima(self, obtida, esperada):
        self.assertEqual(len(obtida), len(esperada))
        for x, y in zip(obtida, esperada):
            self.assertAlmostEqual(x, y, places=7)

    def test_valores_conhecidos(self):
        self.assertListaProxima(fft([1, 2, 3, 4]), [10, -2 + 2j, -2, -2 - 2j])

    def test_um_elemento(self):
        self.assertListaProxima(fft([5]), [5])
        self.assertListaProxima(fft_inversa([5]), [5])

    def test_impulso_tem_espectro_constante(self):
        self.assertListaProxima(fft([1] + [0] * 7), [1] * 8)

    def test_igual_a_definicao(self):
        gerador = random.Random(42)
        for n in (2, 4, 8, 16, 64):
            sinal = [
                complex(gerador.uniform(-10, 10), gerador.uniform(-10, 10))
                for _ in range(n)
            ]
            with self.subTest(n=n):
                self.assertListaProxima(fft(sinal), dft_ingenua(sinal))

    def test_identifica_frequencia_do_seno(self):
        n = 32
        espectro = fft([math.sin(2 * math.pi * 5 * j / n) for j in range(n)])
        picos = [k for k, valor in enumerate(espectro) if abs(valor) > 1e-6]
        self.assertEqual(picos, [5, n - 5])

    def test_inversa_recupera_sinal(self):
        sinal = [3, -1, 4, 1.5, -5, 9, 2j, 6 - 1j]
        self.assertListaProxima(fft_inversa(fft(sinal)), sinal)

    def test_nao_altera_entrada(self):
        sinal = [1, 2, 3, 4]
        fft(sinal)
        self.assertEqual(sinal, [1, 2, 3, 4])

    def test_tamanho_invalido(self):
        for sinal in ([], [1, 2, 3], [0] * 6):
            with self.subTest(sinal=sinal):
                with self.assertRaises(ValueError):
                    fft(sinal)
                with self.assertRaises(ValueError):
                    fft_inversa(sinal)

    def test_multiplicar_polinomios(self):
        self.assertListaProxima(
            multiplicar_polinomios([1, -2, 3], [4, 0, -1, 2]),
            [4, -8, 11, 4, -7, 6],
        )
        self.assertListaProxima(multiplicar_polinomios([3], [-2]), [-6])

    def test_multiplicar_por_polinomio_vazio(self):
        self.assertEqual(multiplicar_polinomios([], [1, 2]), [])
        self.assertEqual(multiplicar_polinomios([1, 2], []), [])


if __name__ == "__main__":
    unittest.main()
