import random
import unittest
from collections import deque

from algoritmos.fila_circular import FilaCircular


def criar(capacidade, itens, sobrescrever=False):
    fila = FilaCircular(capacidade, sobrescrever)
    for item in itens:
        fila.enfileirar(item)
    return fila


class TestFilaCircular(unittest.TestCase):
    def test_ordem_fifo(self):
        fila = criar(3, [1, 2, 3])
        self.assertEqual([fila.desenfileirar() for _ in range(3)], [1, 2, 3])
        self.assertTrue(fila.esta_vazia())

    def test_fila_vazia(self):
        fila = FilaCircular(3)
        self.assertTrue(fila.esta_vazia())
        self.assertFalse(fila.esta_cheia())
        self.assertEqual(len(fila), 0)
        self.assertEqual(list(fila), [])
        for operacao in (fila.desenfileirar, fila.frente, fila.fim):
            with self.assertRaises(IndexError):
                operacao()
        self.assertEqual(len(fila), 0)

    def test_cheia_recusa_e_preserva_os_itens(self):
        fila = criar(2, [1, 2])
        self.assertTrue(fila.esta_cheia())
        with self.assertRaises(OverflowError):
            fila.enfileirar(3)
        self.assertEqual(list(fila), [1, 2])

    def test_sobrescreve_o_mais_antigo(self):
        fila = criar(3, [1, 2, 3, 4], sobrescrever=True)
        self.assertEqual(list(fila), [2, 3, 4])
        self.assertEqual(len(fila), 3)
        self.assertEqual(fila.frente(), 2)
        self.assertEqual(fila.fim(), 4)
        self.assertEqual(fila.desenfileirar(), 2)

    def test_da_a_volta_no_vetor(self):
        fila = criar(3, [0, 1])
        for valor in range(2, 50):
            fila.enfileirar(valor)
            self.assertEqual(fila.fim(), valor)
            self.assertEqual(fila.desenfileirar(), valor - 2)
        self.assertEqual(list(fila), [48, 49])
        self.assertEqual(fila.capacidade, 3)

    def test_capacidade_um(self):
        fila = criar(1, ["a"])
        self.assertEqual(fila.frente(), fila.fim())
        self.assertEqual(fila.desenfileirar(), "a")
        fila.enfileirar("b")
        self.assertEqual(list(fila), ["b"])

    def test_duplicados_negativos_e_none(self):
        itens = [-1, -1, None, 0]
        fila = criar(4, itens)
        self.assertEqual([fila.desenfileirar() for _ in itens], itens)

    def test_capacidade_invalida(self):
        for capacidade in (0, -1, 2.5, "3", None, True):
            with self.subTest(capacidade=capacidade):
                with self.assertRaises(ValueError):
                    FilaCircular(capacidade)

    def test_consultar_e_iterar_nao_alteram_a_fila(self):
        fila = criar(3, "abc")
        fila.frente()
        fila.fim()
        self.assertEqual(list(fila), ["a", "b", "c"])
        self.assertEqual(list(fila), ["a", "b", "c"])

    def test_equivale_a_deque_com_limite(self):
        sorteio = random.Random(42)
        for capacidade in (1, 2, 5):
            fila = FilaCircular(capacidade, sobrescrever=True)
            esperado = deque(maxlen=capacidade)
            for valor in range(300):
                if esperado and sorteio.random() < 0.4:
                    self.assertEqual(fila.desenfileirar(), esperado.popleft())
                else:
                    fila.enfileirar(valor)
                    esperado.append(valor)
                self.assertEqual(list(fila), list(esperado))

    def test_repr(self):
        self.assertEqual(
            repr(criar(3, [1, "a"])), "FilaCircular([1, 'a'], capacidade=3)"
        )


if __name__ == "__main__":
    unittest.main()
