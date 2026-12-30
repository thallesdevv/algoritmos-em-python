import random
import unittest
from collections import Counter
from itertools import permutations

from algoritmos.fisher_yates import amostra, embaralhado, embaralhar


class GeradorRoteirizado(random.Random):
    """Devolve sorteios predefinidos e registra os intervalos pedidos."""

    def __init__(self, valores):
        super().__init__(0)
        self.valores = list(valores)
        self.intervalos = []

    def randrange(self, *intervalo):
        self.intervalos.append(intervalo)
        return self.valores.pop(0)


class TestFisherYates(unittest.TestCase):
    def test_trocas_com_sorteios_conhecidos(self):
        gerador = GeradorRoteirizado([0, 1, 0])
        itens = ["a", "b", "c", "d"]
        self.assertIsNone(embaralhar(itens, gerador))
        self.assertEqual(itens, ["c", "d", "b", "a"])
        self.assertEqual(gerador.intervalos, [(4,), (3,), (2,)])

    def test_preserva_elementos_duplicados_e_negativos(self):
        itens = [3, -1, 3, 0, -1, 7]
        resultado = embaralhado(itens, random.Random(1))
        self.assertEqual(Counter(resultado), Counter(itens))

    def test_vazia_e_um_elemento(self):
        self.assertEqual(embaralhado([]), [])
        self.assertEqual(embaralhado([5]), [5])

    def test_embaralhado_nao_altera_original(self):
        itens = list(range(20))
        embaralhado(itens, random.Random(2))
        self.assertEqual(itens, list(range(20)))

    def test_mesma_semente_mesmo_resultado(self):
        primeiro = embaralhado(range(50), random.Random(42))
        segundo = embaralhado(range(50), random.Random(42))
        self.assertEqual(primeiro, segundo)

    def test_permutacoes_com_frequencia_uniforme(self):
        gerador = random.Random(123)
        contagem = Counter(tuple(embaralhado("abc", gerador)) for _ in range(12000))
        self.assertEqual(set(contagem), set(permutations("abc")))
        for frequencia in contagem.values():
            self.assertAlmostEqual(frequencia, 2000, delta=200)

    def test_amostra_sem_reposicao(self):
        itens = list(range(30))
        resultado = amostra(itens, 10, random.Random(3))
        self.assertEqual(len(resultado), 10)
        self.assertEqual(len(set(resultado)), 10)
        self.assertLessEqual(set(resultado), set(itens))
        self.assertEqual(itens, list(range(30)))

    def test_amostra_nos_limites(self):
        self.assertEqual(amostra([1, 2, 3], 0), [])
        self.assertEqual(amostra([], 0), [])
        self.assertEqual(Counter(amostra([1, 2, 2], 3)), Counter([1, 2, 2]))

    def test_amostra_quantidade_invalida(self):
        for quantidade in (-1, 4):
            with self.subTest(quantidade=quantidade):
                with self.assertRaises(ValueError):
                    amostra([1, 2, 3], quantidade)


if __name__ == "__main__":
    unittest.main()
