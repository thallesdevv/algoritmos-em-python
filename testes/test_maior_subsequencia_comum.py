import random
import unittest
from itertools import combinations

from algoritmos.maior_subsequencia_comum import (
    maior_subsequencia_comum,
    tamanho_da_maior_subsequencia_comum,
)


def eh_subsequencia(candidata, sequencia):
    restantes = iter(sequencia)
    return all(item in restantes for item in candidata)


def tamanho_por_forca_bruta(a, b):
    for tamanho in range(len(a), 0, -1):
        if any(eh_subsequencia(c, b) for c in combinations(a, tamanho)):
            return tamanho
    return 0


class TestMaiorSubsequenciaComum(unittest.TestCase):
    def test_caso_comum(self):
        self.assertEqual(maior_subsequencia_comum("abcde", "ace"), list("ace"))
        self.assertEqual(tamanho_da_maior_subsequencia_comum("abcde", "ace"), 3)

    def test_varias_respostas_otimas(self):
        a, b = "ABCBDAB", "BDCABA"
        resultado = maior_subsequencia_comum(a, b)
        self.assertEqual(len(resultado), 4)
        self.assertTrue(eh_subsequencia(resultado, a))
        self.assertTrue(eh_subsequencia(resultado, b))

    def test_sequencias_vazias(self):
        for a, b in [("", ""), ("abc", ""), ("", "abc")]:
            with self.subTest(a=a, b=b):
                self.assertEqual(maior_subsequencia_comum(a, b), [])
                self.assertEqual(tamanho_da_maior_subsequencia_comum(a, b), 0)

    def test_um_elemento(self):
        self.assertEqual(maior_subsequencia_comum([7], [7]), [7])
        self.assertEqual(maior_subsequencia_comum([7], [8]), [])

    def test_sem_elementos_em_comum(self):
        self.assertEqual(maior_subsequencia_comum("abc", "xyz"), [])

    def test_sequencias_iguais(self):
        self.assertEqual(maior_subsequencia_comum([3, 1, 2], [3, 1, 2]), [3, 1, 2])

    def test_ordem_importa(self):
        self.assertEqual(tamanho_da_maior_subsequencia_comum("abc", "cba"), 1)

    def test_duplicados(self):
        self.assertEqual(maior_subsequencia_comum([1, 1, 1], [1, 1]), [1, 1])

    def test_numeros_negativos(self):
        self.assertEqual(
            maior_subsequencia_comum([-3, 5, -1, 0], [-3, -1, 4, 0]), [-3, -1, 0]
        )

    def test_nao_altera_as_entradas(self):
        a, b = [1, 2, 3], [2, 3, 4, 5]
        maior_subsequencia_comum(a, b)
        tamanho_da_maior_subsequencia_comum(a, b)
        self.assertEqual((a, b), ([1, 2, 3], [2, 3, 4, 5]))

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(200):
            a = [gerador.randint(0, 3) for _ in range(gerador.randint(0, 7))]
            b = [gerador.randint(0, 3) for _ in range(gerador.randint(0, 7))]
            with self.subTest(a=a, b=b):
                esperado = tamanho_por_forca_bruta(a, b)
                resultado = maior_subsequencia_comum(a, b)
                self.assertEqual(tamanho_da_maior_subsequencia_comum(a, b), esperado)
                self.assertEqual(len(resultado), esperado)
                self.assertTrue(eh_subsequencia(resultado, a))
                self.assertTrue(eh_subsequencia(resultado, b))


if __name__ == "__main__":
    unittest.main()
