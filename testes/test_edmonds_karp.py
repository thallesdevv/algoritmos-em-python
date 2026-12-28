import random
import unittest
from itertools import combinations

from algoritmos.edmonds_karp import corte_minimo, edmonds_karp

REDE_CLASSICA = {
    "s": {"a": 16, "c": 13},
    "a": {"b": 12},
    "b": {"c": 9, "t": 20},
    "c": {"a": 4, "d": 14},
    "d": {"b": 7, "t": 4},
}


def corte_por_forca_bruta(rede, origem, destino):
    """Menor capacidade entre todos os cortes que separam origem e destino."""
    outros = [v for v in rede if v not in (origem, destino)]
    return min(
        sum(
            capacidade
            for u in (origem, *grupo)
            for v, capacidade in rede[u].items()
            if v != origem and v not in grupo
        )
        for tamanho in range(len(outros) + 1)
        for grupo in combinations(outros, tamanho)
    )


class TestEdmondsKarp(unittest.TestCase):
    def verificar_fluxo(self, rede, origem, destino, total, fluxos):
        """Confere as capacidades e a conservação do fluxo em cada vértice."""
        saldo = {origem: 0, destino: 0}
        for (u, v), fluxo in fluxos.items():
            self.assertGreater(fluxo, 0)
            self.assertLessEqual(fluxo, rede[u][v])
            saldo[u] = saldo.get(u, 0) - fluxo
            saldo[v] = saldo.get(v, 0) + fluxo
        self.assertEqual(saldo.pop(origem), -total)
        self.assertEqual(saldo.pop(destino), total)
        self.assertTrue(all(valor == 0 for valor in saldo.values()))

    def test_rede_classica(self):
        total, fluxos = edmonds_karp(REDE_CLASSICA, "s", "t")
        self.assertEqual(total, 23)
        self.verificar_fluxo(REDE_CLASSICA, "s", "t", total, fluxos)

    def test_corte_da_rede_classica(self):
        total, arestas = corte_minimo(REDE_CLASSICA, "s", "t")
        self.assertEqual(total, 23)
        self.assertEqual(set(arestas), {("a", "b"), ("d", "b"), ("d", "t")})

    def test_uma_aresta(self):
        self.assertEqual(edmonds_karp({1: {2: 7}}, 1, 2), (7, {(1, 2): 7}))

    def test_precisa_desfazer_fluxo(self):
        # O caminho mais curto s-a-b-t bloqueia os outros dois, que são mais longos.
        rede = {
            "s": {"a": 1, "c": 1},
            "a": {"b": 1, "e": 1},
            "b": {"t": 1},
            "c": {"d": 1},
            "d": {"b": 1},
            "e": {"f": 1},
            "f": {"t": 1},
        }
        total, fluxos = edmonds_karp(rede, "s", "t")
        self.assertEqual(total, 2)
        self.assertNotIn(("a", "b"), fluxos)
        self.verificar_fluxo(rede, "s", "t", total, fluxos)

    def test_destino_inalcancavel(self):
        rede = {"s": {"a": 3}, "t": {"a": 2}}
        self.assertEqual(edmonds_karp(rede, "s", "t"), (0, {}))
        self.assertEqual(corte_minimo(rede, "s", "t"), (0, []))

    def test_capacidade_zero(self):
        self.assertEqual(edmonds_karp({1: {2: 0}}, 1, 2), (0, {}))
        self.assertEqual(corte_minimo({1: {2: 0}}, 1, 2), (0, []))

    def test_arestas_opostas_e_laco(self):
        rede = {"s": {"s": 9, "a": 5}, "a": {"s": 3, "t": 4}, "t": {"a": 2}}
        total, fluxos = edmonds_karp(rede, "s", "t")
        self.assertEqual((total, fluxos), (4, {("s", "a"): 4, ("a", "t"): 4}))

    def test_capacidades_fracionarias(self):
        rede = {"s": {"a": 0.5, "b": 1.25}, "a": {"t": 2}, "b": {"t": 0.75}}
        self.assertEqual(edmonds_karp(rede, "s", "t")[0], 1.25)

    def test_nao_altera_a_rede(self):
        rede = {"s": {"a": 2}, "a": {"t": 1}}
        edmonds_karp(rede, "s", "t")
        corte_minimo(rede, "s", "t")
        self.assertEqual(rede, {"s": {"a": 2}, "a": {"t": 1}})

    def test_redes_aleatorias_contra_forca_bruta(self):
        sorteio = random.Random(42)
        for _ in range(200):
            n = sorteio.randint(2, 7)
            rede = {
                u: {
                    v: sorteio.randint(0, 10)
                    for v in range(n)
                    if sorteio.random() < 0.5
                }
                for u in range(n)
            }
            with self.subTest(rede=rede):
                esperado = corte_por_forca_bruta(rede, 0, n - 1)
                total, fluxos = edmonds_karp(rede, 0, n - 1)
                self.assertEqual(total, esperado)
                self.verificar_fluxo(rede, 0, n - 1, total, fluxos)
                capacidade, arestas = corte_minimo(rede, 0, n - 1)
                self.assertEqual(capacidade, esperado)
                self.assertEqual(sum(rede[u][v] for u, v in arestas), esperado)

    def test_capacidade_invalida(self):
        for capacidade in (-1, float("inf"), float("nan")):
            with self.subTest(capacidade=capacidade):
                with self.assertRaises(ValueError):
                    edmonds_karp({1: {2: capacidade}}, 1, 2)
                with self.assertRaises(ValueError):
                    corte_minimo({1: {2: capacidade}}, 1, 2)

    def test_vertices_invalidos(self):
        for rede, origem, destino in (
            ({}, 1, 2),
            ({1: {2: 1}}, 3, 2),
            ({1: {2: 1}}, 1, 3),
            ({1: {2: 1}}, 1, 1),
        ):
            with self.subTest(rede=rede, origem=origem, destino=destino):
                with self.assertRaises(ValueError):
                    edmonds_karp(rede, origem, destino)


if __name__ == "__main__":
    unittest.main()
