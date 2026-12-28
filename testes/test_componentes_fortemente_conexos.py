import random
import unittest

from algoritmos.componentes_fortemente_conexos import componentes_fortemente_conexos


def _alcancaveis(grafo, origem):
    vistos = {origem}
    pendentes = [origem]
    while pendentes:
        for vizinho in grafo.get(pendentes.pop(), ()):
            if vizinho not in vistos:
                vistos.add(vizinho)
                pendentes.append(vizinho)
    return vistos


def _forca_bruta(grafo):
    alcance = {vertice: _alcancaveis(grafo, vertice) for vertice in grafo}
    return {
        frozenset(b for b in alcance[a] if a in alcance[b])
        for a in grafo
    }


class TestComponentesFortementeConexos(unittest.TestCase):
    def test_varios_componentes(self):
        grafo = {
            "a": ["b"],
            "b": ["c", "e"],
            "c": ["a", "d"],
            "d": ["f"],
            "e": ["d"],
            "f": ["d"],
        }
        self.assertEqual(
            componentes_fortemente_conexos(grafo),
            [["d", "f"], ["e"], ["a", "b", "c"]],
        )

    def test_grafo_vazio(self):
        self.assertEqual(componentes_fortemente_conexos({}), [])

    def test_um_vertice(self):
        self.assertEqual(componentes_fortemente_conexos({1: []}), [[1]])

    def test_laco(self):
        self.assertEqual(componentes_fortemente_conexos({1: [1]}), [[1]])

    def test_grafo_inteiro_e_um_componente(self):
        self.assertEqual(
            componentes_fortemente_conexos({-1: [0], 0: [1], 1: [-1]}), [[-1, 0, 1]]
        )

    def test_sem_ciclos_cada_vertice_fica_sozinho(self):
        self.assertEqual(
            componentes_fortemente_conexos({1: [2, 3], 2: [3], 3: []}), [[3], [2], [1]]
        )

    def test_partes_desconexas(self):
        self.assertEqual(
            componentes_fortemente_conexos({1: [2], 2: [1], 3: [4], 4: [3]}),
            [[1, 2], [3, 4]],
        )

    def test_vertice_sem_chave_propria(self):
        self.assertEqual(componentes_fortemente_conexos({1: [2]}), [[2], [1]])

    def test_arestas_duplicadas(self):
        self.assertEqual(componentes_fortemente_conexos({1: [2, 2], 2: [1, 1]}), [[1, 2]])

    def test_grafo_profundo_nao_estoura_a_recursao(self):
        total = 20_000
        grafo = {i: [(i + 1) % total] for i in range(total)}
        self.assertEqual(componentes_fortemente_conexos(grafo), [list(range(total))])

    def test_compara_com_forca_bruta(self):
        gerador = random.Random(42)
        for _ in range(200):
            n = gerador.randint(1, 9)
            grafo = {i: [j for j in range(n) if gerador.random() < 0.2] for i in range(n)}
            with self.subTest(grafo=grafo):
                componentes = componentes_fortemente_conexos(grafo)
                self.assertEqual(sum(map(len, componentes)), n)
                self.assertEqual({frozenset(c) for c in componentes}, _forca_bruta(grafo))
                posicao = {v: i for i, c in enumerate(componentes) for v in c}
                for vertice, vizinhos in grafo.items():
                    for vizinho in vizinhos:
                        self.assertGreaterEqual(posicao[vertice], posicao[vizinho])

    def test_nao_altera_o_grafo(self):
        grafo = {1: [2], 2: [1, 3]}
        componentes_fortemente_conexos(grafo)
        self.assertEqual(grafo, {1: [2], 2: [1, 3]})


if __name__ == "__main__":
    unittest.main()
