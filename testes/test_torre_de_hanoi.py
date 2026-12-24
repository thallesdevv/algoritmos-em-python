import unittest

from algoritmos.torre_de_hanoi import minimo_de_movimentos, torre_de_hanoi


class TestTorreDeHanoi(unittest.TestCase):
    def test_sem_discos(self):
        self.assertEqual(list(torre_de_hanoi(0)), [])

    def test_um_disco(self):
        self.assertEqual(list(torre_de_hanoi(1)), [(1, "A", "C")])

    def test_tres_discos(self):
        esperado = [
            (1, "A", "C"),
            (2, "A", "B"),
            (1, "C", "B"),
            (3, "A", "C"),
            (1, "B", "A"),
            (2, "B", "C"),
            (1, "A", "C"),
        ]
        self.assertEqual(list(torre_de_hanoi(3)), esperado)

    def test_simulacao_respeita_as_regras(self):
        for discos in range(9):
            with self.subTest(discos=discos):
                inicial = list(range(discos, 0, -1))
                pinos = {"A": list(inicial), "B": [], "C": []}
                for disco, de, para in torre_de_hanoi(discos):
                    self.assertEqual(pinos[de].pop(), disco)
                    if pinos[para]:
                        self.assertGreater(pinos[para][-1], disco)
                    pinos[para].append(disco)
                self.assertEqual(pinos, {"A": [], "B": [], "C": inicial})

    def test_quantidade_de_movimentos_e_minima(self):
        for discos in range(11):
            with self.subTest(discos=discos):
                total = sum(1 for _ in torre_de_hanoi(discos))
                self.assertEqual(total, minimo_de_movimentos(discos))

    def test_minimo_de_movimentos(self):
        self.assertEqual(minimo_de_movimentos(0), 0)
        self.assertEqual(minimo_de_movimentos(10), 1023)

    def test_pinos_personalizados(self):
        movimentos = list(torre_de_hanoi(2, "X", "Y", "Z"))
        self.assertEqual(movimentos, [(1, "X", "Z"), (2, "X", "Y"), (1, "Z", "Y")])

    def test_discos_negativos(self):
        with self.assertRaises(ValueError):
            torre_de_hanoi(-1)
        with self.assertRaises(ValueError):
            minimo_de_movimentos(-1)

    def test_pinos_repetidos(self):
        with self.assertRaises(ValueError):
            torre_de_hanoi(2, "A", "A", "B")


if __name__ == "__main__":
    unittest.main()
