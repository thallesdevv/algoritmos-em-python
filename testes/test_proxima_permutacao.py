import unittest
from itertools import permutations

from algoritmos.proxima_permutacao import (
    permutacao_anterior,
    permutacoes_seguintes,
    proxima_permutacao,
)


class TestProximaPermutacao(unittest.TestCase):
    def test_troca_apenas_o_fim(self):
        self.assertEqual(proxima_permutacao([1, 2, 3]), [1, 3, 2])

    def test_pivo_no_meio_e_no_inicio(self):
        self.assertEqual(proxima_permutacao([1, 3, 5, 4, 2]), [1, 4, 2, 3, 5])
        self.assertEqual(proxima_permutacao([1, 4, 3, 2]), [2, 1, 3, 4])

    def test_ultima_permutacao(self):
        self.assertIsNone(proxima_permutacao([3, 2, 1]))

    def test_vazia_e_um_elemento(self):
        for itens in ([], [7]):
            self.assertIsNone(proxima_permutacao(itens))
            self.assertIsNone(permutacao_anterior(itens))

    def test_duplicados(self):
        self.assertEqual(proxima_permutacao([1, 5, 1]), [5, 1, 1])
        self.assertEqual(proxima_permutacao([2, 3, 3, 2]), [3, 2, 2, 3])
        self.assertIsNone(proxima_permutacao([4, 4, 4]))

    def test_negativos(self):
        self.assertEqual(proxima_permutacao([-3, 0, -1]), [-1, -3, 0])

    def test_nao_modifica_a_entrada(self):
        itens = [1, 2, 3]
        proxima_permutacao(itens)
        permutacao_anterior(itens)
        self.assertEqual(itens, [1, 2, 3])

    def test_itens_nao_comparaveis(self):
        with self.assertRaises(TypeError):
            proxima_permutacao([1, "a"])


class TestPermutacaoAnterior(unittest.TestCase):
    def test_primeira_permutacao(self):
        self.assertIsNone(permutacao_anterior([1, 2, 2, 3]))

    def test_desfaz_a_proxima(self):
        for itens in permutations([1, 2, 2, 3, 4]):
            seguinte = proxima_permutacao(itens)
            if seguinte is not None:
                self.assertEqual(permutacao_anterior(seguinte), list(itens))


class TestPermutacoesSeguintes(unittest.TestCase):
    def test_gera_todas_em_ordem_e_sem_repetir(self):
        for itens in ([], [1], [1, 2, 3, 4, 5], [0, 0, 1, 1, 2]):
            esperado = [list(p) for p in sorted(set(permutations(itens)))]
            self.assertEqual(list(permutacoes_seguintes(itens)), esperado)

    def test_comeca_na_permutacao_recebida(self):
        palavras = ["".join(p) for p in permutacoes_seguintes("bca")]
        self.assertEqual(palavras, ["bca", "cab", "cba"])

    def test_alterar_o_resultado_nao_afeta_a_geracao(self):
        geradas = 0
        for permutacao in permutacoes_seguintes([1, 2, 3]):
            permutacao.clear()
            geradas += 1
        self.assertEqual(geradas, 6)


if __name__ == "__main__":
    unittest.main()
