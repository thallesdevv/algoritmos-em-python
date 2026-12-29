import unittest

from algoritmos.sudoku import resolver_sudoku

FACIL = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

FACIL_RESOLVIDA = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]


def grade_vazia():
    return [[0] * 9 for _ in range(9)]


class TestSudoku(unittest.TestCase):
    def verificar_solucao(self, original, solucao):
        self.assertIsNotNone(solucao)
        digitos = set(range(1, 10))
        for i in range(9):
            self.assertEqual(set(solucao[i]), digitos)
            self.assertEqual({solucao[k][i] for k in range(9)}, digitos)
            bloco = {
                solucao[i // 3 * 3 + a][i % 3 * 3 + b]
                for a in range(3)
                for b in range(3)
            }
            self.assertEqual(bloco, digitos)
            for j in range(9):
                if original[i][j] != 0:
                    self.assertEqual(solucao[i][j], original[i][j])

    def test_grade_conhecida(self):
        self.assertEqual(resolver_sudoku(FACIL), FACIL_RESOLVIDA)

    def test_grade_dificil_com_17_pistas(self):
        texto = (
            "000000010400000000020000000"
            "000050407008000300001090000"
            "300400200050100000000806000"
        )
        grade = [[int(c) for c in texto[i : i + 9]] for i in range(0, 81, 9)]
        self.verificar_solucao(grade, resolver_sudoku(grade))

    def test_grade_vazia(self):
        self.verificar_solucao(grade_vazia(), resolver_sudoku(grade_vazia()))

    def test_grade_ja_resolvida(self):
        self.assertEqual(resolver_sudoku(FACIL_RESOLVIDA), FACIL_RESOLVIDA)

    def test_uma_casa_vazia(self):
        grade = [linha[:] for linha in FACIL_RESOLVIDA]
        grade[4][4] = 0
        self.assertEqual(resolver_sudoku(grade), FACIL_RESOLVIDA)

    def test_nao_altera_a_entrada(self):
        copia = [linha[:] for linha in FACIL]
        resolver_sudoku(copia)
        self.assertEqual(copia, FACIL)

    def test_sem_solucao(self):
        # A última casa da primeira linha só aceitaria o 9, já usado na coluna.
        grade = grade_vazia()
        grade[0] = [1, 2, 3, 4, 5, 6, 7, 8, 0]
        grade[5][8] = 9
        self.assertIsNone(resolver_sudoku(grade))

    def test_digito_repetido(self):
        for i, j in [(0, 8), (8, 0), (1, 1)]:  # mesma linha, coluna e bloco
            with self.subTest(i=i, j=j):
                grade = grade_vazia()
                grade[0][0] = grade[i][j] = 5
                with self.assertRaises(ValueError):
                    resolver_sudoku(grade)

    def test_dimensoes_invalidas(self):
        for grade in ([], [[0] * 9] * 8, [[0] * 9] * 8 + [[0] * 8]):
            with self.subTest(grade=grade):
                with self.assertRaises(ValueError):
                    resolver_sudoku(grade)

    def test_valores_invalidos(self):
        for valor in (-1, 10, "5", None):
            with self.subTest(valor=valor):
                grade = grade_vazia()
                grade[3][3] = valor
                with self.assertRaises(ValueError):
                    resolver_sudoku(grade)


if __name__ == "__main__":
    unittest.main()
