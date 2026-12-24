import random
import unittest
from itertools import combinations

from algoritmos.maior_subsequencia_crescente import (
    comprimento_maior_subsequencia_crescente,
    maior_subsequencia_crescente,
)


def comprimento_por_forca_bruta(itens):
    for tamanho in range(len(itens), 0, -1):
        for escolha in combinations(itens, tamanho):
            if all(a < b for a, b in zip(escolha, escolha[1:])):
                return tamanho
    return 0


class TestMaiorSubsequenciaCrescente(unittest.TestCase):
    def test_caso_comum(self):
        itens = [10, 9, 2, 5, 3, 7, 101, 18]
        self.assertEqual(maior_subsequencia_crescente(itens), [2, 3, 7, 18])

    def test_sequencia_vazia(self):
        self.assertEqual(maior_subsequencia_crescente([]), [])
        self.assertEqual(comprimento_maior_subsequencia_crescente([]), 0)

    def test_um_elemento(self):
        self.assertEqual(maior_subsequencia_crescente([42]), [42])

    def test_ja_crescente(self):
        self.assertEqual(maior_subsequencia_crescente([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_decrescente(self):
        self.assertEqual(comprimento_maior_subsequencia_crescente([5, 4, 3, 2]), 1)

    def test_duplicados_nao_contam(self):
        self.assertEqual(maior_subsequencia_crescente([7, 7, 7]), [7])
        self.assertEqual(maior_subsequencia_crescente([1, 2, 2, 3]), [1, 2, 3])

    def test_negativos(self):
        self.assertEqual(maior_subsequencia_crescente([-1, -5, -3, 0]), [-5, -3, 0])

    def test_final_menor_nao_quebra_reconstrucao(self):
        # O 1 substitui um final guardado, mas não faz parte da resposta.
        self.assertEqual(maior_subsequencia_crescente([3, 4, 5, 1]), [3, 4, 5])

    def test_strings(self):
        self.assertEqual(maior_subsequencia_crescente("cabide"), ["a", "b", "d", "e"])

    def test_nao_altera_entrada(self):
        itens = [3, 1, 2]
        maior_subsequencia_crescente(itens)
        self.assertEqual(itens, [3, 1, 2])

    def test_nan_invalido(self):
        with self.assertRaises(ValueError):
            maior_subsequencia_crescente([1.0, float("nan"), 2.0])

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(0)
        for _ in range(100):
            itens = [gerador.randint(-5, 5) for _ in range(gerador.randint(0, 9))]
            with self.subTest(itens=itens):
                resultado = maior_subsequencia_crescente(itens)
                self.assertEqual(len(resultado), comprimento_por_forca_bruta(itens))
                self.assertTrue(all(a < b for a, b in zip(resultado, resultado[1:])))
                restantes = iter(itens)
                self.assertTrue(all(item in restantes for item in resultado))


if __name__ == "__main__":
    unittest.main()
