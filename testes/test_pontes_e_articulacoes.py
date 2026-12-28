import random
import unittest

from algoritmos.pontes_e_articulacoes import pontes_e_articulacoes


def _contar_componentes(vertices, arestas):
    pendentes = set(vertices)
    total = 0
    while pendentes:
        total += 1
        pilha = [pendentes.pop()]
        while pilha:
            atual = pilha.pop()
            for aresta in arestas:
                if atual in aresta:
                    for vizinho in aresta & pendentes:
                        pendentes.remove(vizinho)
                        pilha.append(vizinho)
    return total


def _forca_bruta(vertices, arestas):
    total = _contar_componentes(vertices, arestas)
    pontes = {a for a in arestas if _contar_componentes(vertices, arestas - {a}) > total}
    articulacoes = {
        v
        for v in vertices
        if _contar_componentes(vertices - {v}, {a for a in arestas if v not in a}) > total
    }
    return pontes, articulacoes


class TestPontesEArticulacoes(unittest.TestCase):
    def test_dois_ciclos_ligados_por_uma_ponte(self):
        grafo = {1: [2, 3], 2: [3], 3: [4], 4: [5, 6], 5: [6]}
        self.assertEqual(pontes_e_articulacoes(grafo), ([(3, 4)], [3, 4]))

    def test_articulacao_sem_ponte(self):
        grafo = {"a": ["b", "c"], "b": ["c"], "c": ["d", "e"], "d": ["e"]}
        self.assertEqual(pontes_e_articulacoes(grafo), ([], ["c"]))

    def test_raiz_da_busca_e_articulacao(self):
        self.assertEqual(
            pontes_e_articulacoes({0: [-1, 1, 2]}), ([(0, -1), (0, 1), (0, 2)], [0])
        )

    def test_grafo_vazio(self):
        self.assertEqual(pontes_e_articulacoes({}), ([], []))

    def test_um_vertice(self):
        self.assertEqual(pontes_e_articulacoes({1: []}), ([], []))

    def test_laco_e_ignorado(self):
        self.assertEqual(pontes_e_articulacoes({1: [1, 2], 2: [2]}), ([(1, 2)], []))

    def test_ciclo_nao_tem_pontos_de_falha(self):
        self.assertEqual(pontes_e_articulacoes({1: [2], 2: [3], 3: [4], 4: [1]}), ([], []))

    def test_partes_desconexas(self):
        grafo = {1: [2], 3: [4], 4: [5], 6: []}
        self.assertEqual(pontes_e_articulacoes(grafo), ([(1, 2), (3, 4), (4, 5)], [4]))

    def test_aresta_repetida_ou_declarada_nos_dois_vertices(self):
        esperado = ([(1, 2)], [])
        self.assertEqual(pontes_e_articulacoes({1: [2, 2]}), esperado)
        self.assertEqual(pontes_e_articulacoes({1: [2], 2: [1]}), esperado)

    def test_grafo_profundo_nao_estoura_a_recursao(self):
        total = 20_000
        pontes, articulacoes = pontes_e_articulacoes({i: [i + 1] for i in range(total)})
        self.assertEqual(pontes, [(i, i + 1) for i in range(total)])
        self.assertEqual(articulacoes, list(range(1, total)))

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(300):
            n = gerador.randint(1, 9)
            grafo = {i: [j for j in range(n) if gerador.random() < 0.15] for i in range(n)}
            arestas = {frozenset((a, b)) for a in grafo for b in grafo[a] if a != b}
            with self.subTest(grafo=grafo):
                pontes, articulacoes = pontes_e_articulacoes(grafo)
                esperadas, vertices = _forca_bruta(set(grafo), arestas)
                self.assertEqual(len(pontes), len(esperadas))
                self.assertEqual({frozenset(p) for p in pontes}, esperadas)
                self.assertEqual(len(articulacoes), len(vertices))
                self.assertEqual(set(articulacoes), vertices)

    def test_nao_altera_o_grafo(self):
        grafo = {1: [2], 2: [3]}
        pontes_e_articulacoes(grafo)
        self.assertEqual(grafo, {1: [2], 2: [3]})


if __name__ == "__main__":
    unittest.main()
