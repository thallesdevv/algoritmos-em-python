import random
import unittest
from collections import Counter

from algoritmos.caminho_euleriano import caminho_euleriano, circuito_euleriano


def existe_por_forca_bruta(arestas, inicio, dirigido):
    """Tenta todas as ordens de travessia a partir de ``inicio``."""
    if not arestas:
        return True
    for i, (a, b) in enumerate(arestas):
        resto = arestas[:i] + arestas[i + 1 :]
        if a == inicio and existe_por_forca_bruta(resto, b, dirigido):
            return True
        if not dirigido and b == inicio and existe_por_forca_bruta(resto, a, dirigido):
            return True
    return False


class TestCaminhoEuleriano(unittest.TestCase):
    def verificar(self, arestas, caminho, dirigido=False):
        """Confere se o caminho usa cada aresta exatamente uma vez."""
        self.assertIsNotNone(caminho)

        def normalizar(a, b):
            return (a, b) if dirigido else (min(a, b), max(a, b))

        percorridas = Counter(normalizar(a, b) for a, b in zip(caminho, caminho[1:]))
        self.assertEqual(percorridas, Counter(normalizar(a, b) for a, b in arestas))

    def test_caminho_aberto_liga_os_vertices_de_grau_impar(self):
        # O desenho da casinha, feito sem tirar o lápis do papel.
        casa = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 3), (2, 4), (3, 5), (4, 5)]
        caminho = caminho_euleriano(casa)
        self.verificar(casa, caminho)
        self.assertEqual({caminho[0], caminho[-1]}, {1, 2})
        self.assertIsNone(circuito_euleriano(casa))

    def test_pontes_de_konigsberg(self):
        pontes = [
            ("A", "B"), ("A", "B"), ("A", "C"), ("A", "C"),
            ("A", "D"), ("B", "D"), ("C", "D"),
        ]
        self.assertIsNone(caminho_euleriano(pontes))

    def test_circuito_com_desvio(self):
        laco_duplo = [(1, 2), (2, 3), (3, 1), (2, 4), (4, 5), (5, 2)]
        for inicio in range(1, 6):
            caminho = circuito_euleriano(laco_duplo, inicio)
            self.verificar(laco_duplo, caminho)
            self.assertEqual((caminho[0], caminho[-1]), (inicio, inicio))

    def test_sem_arestas(self):
        self.assertEqual(caminho_euleriano([]), [])
        self.assertEqual(circuito_euleriano([], dirigido=True), [])

    def test_uma_aresta(self):
        self.assertEqual(caminho_euleriano([(1, 2)]), [1, 2])
        self.assertEqual(caminho_euleriano([(1, 2)], inicio=2), [2, 1])
        self.assertIsNone(caminho_euleriano([(1, 2)], inicio=2, dirigido=True))

    def test_laco_e_arestas_repetidas(self):
        for dirigido in (False, True):
            self.assertEqual(caminho_euleriano([(1, 1)], dirigido=dirigido), [1, 1])
        self.assertEqual(circuito_euleriano([(1, 2), (1, 2)]), [1, 2, 1])
        self.assertIsNone(caminho_euleriano([(1, 2), (1, 2)], dirigido=True))

    def test_grafo_desconexo(self):
        triangulos = [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6), (6, 4)]
        self.assertIsNone(caminho_euleriano(triangulos))
        self.assertIsNone(caminho_euleriano(triangulos, dirigido=True))

    def test_inicio_que_nao_serve(self):
        self.assertIsNone(caminho_euleriano([(1, 2), (2, 3)], inicio=2))

    def test_inicio_inexistente(self):
        with self.assertRaises(ValueError):
            caminho_euleriano([(1, 2)], inicio=9)
        with self.assertRaises(ValueError):
            caminho_euleriano([], inicio=1)

    def test_aceita_gerador_e_nao_altera_a_entrada(self):
        arestas = [(1, 2), (2, 3)]
        self.assertEqual(caminho_euleriano(a for a in arestas), [1, 2, 3])
        caminho_euleriano(arestas)
        self.assertEqual(arestas, [(1, 2), (2, 3)])

    def test_grafo_grande_nao_estoura_a_recursao(self):
        n = 20_000
        ciclo = [(i, (i + 1) % n) for i in range(n)]
        self.verificar(ciclo, circuito_euleriano(ciclo))
        self.verificar(ciclo, circuito_euleriano(ciclo, dirigido=True), dirigido=True)

    def test_compara_com_forca_bruta(self):
        sorteio = random.Random(42)
        for _ in range(400):
            n = sorteio.randint(1, 4)
            arestas = [
                (sorteio.randrange(n), sorteio.randrange(n))
                for _ in range(sorteio.randint(1, 6))
            ]
            vertices = {vertice for aresta in arestas for vertice in aresta}
            for dirigido in (False, True):
                with self.subTest(arestas=arestas, dirigido=dirigido):
                    algum = False
                    for inicio in vertices:
                        existe = existe_por_forca_bruta(arestas, inicio, dirigido)
                        algum = algum or existe
                        caminho = caminho_euleriano(arestas, inicio, dirigido=dirigido)
                        if existe:
                            self.verificar(arestas, caminho, dirigido)
                            self.assertEqual(caminho[0], inicio)
                        else:
                            self.assertIsNone(caminho)
                    caminho = caminho_euleriano(arestas, dirigido=dirigido)
                    self.assertEqual(caminho is not None, algum)


if __name__ == "__main__":
    unittest.main()
