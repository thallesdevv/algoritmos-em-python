import unittest

from algoritmos.linha_de_bresenham import linha_de_bresenham


class TestLinhaDeBresenham(unittest.TestCase):
    def test_inclinacao_suave(self):
        self.assertEqual(
            linha_de_bresenham((0, 0), (5, 2)),
            [(0, 0), (1, 0), (2, 1), (3, 1), (4, 2), (5, 2)],
        )

    def test_inclinacao_forte(self):
        self.assertEqual(
            linha_de_bresenham((0, 0), (2, 5)),
            [(0, 0), (0, 1), (1, 2), (1, 3), (2, 4), (2, 5)],
        )

    def test_horizontal_e_vertical(self):
        self.assertEqual(
            linha_de_bresenham((3, 1), (0, 1)), [(3, 1), (2, 1), (1, 1), (0, 1)]
        )
        self.assertEqual(
            linha_de_bresenham((1, 0), (1, 2)), [(1, 0), (1, 1), (1, 2)]
        )

    def test_diagonal_com_negativos(self):
        self.assertEqual(
            linha_de_bresenham((1, -1), (-2, 2)),
            [(1, -1), (0, 0), (-1, 1), (-2, 2)],
        )

    def test_ponto_unico(self):
        self.assertEqual(linha_de_bresenham((-3, 7), (-3, 7)), [(-3, 7)])

    def test_pixels_ficam_a_no_maximo_meio_pixel_da_reta(self):
        for dx in range(-8, 9):
            for dy in range(-8, 9):
                with self.subTest(dx=dx, dy=dy):
                    pixels = linha_de_bresenham((0, 0), (dx, dy))
                    maior = max(abs(dx), abs(dy))
                    self.assertEqual(len(pixels), maior + 1)
                    self.assertEqual(pixels[0], (0, 0))
                    self.assertEqual(pixels[-1], (dx, dy))
                    for x, y in pixels:
                        self.assertLessEqual(2 * abs(x * dy - y * dx), maior)
                    for (x1, y1), (x2, y2) in zip(pixels, pixels[1:]):
                        self.assertEqual(max(abs(x2 - x1), abs(y2 - y1)), 1)

    def test_coordenadas_invalidas(self):
        with self.assertRaises(ValueError):
            linha_de_bresenham((0.5, 0), (3, 3))
        with self.assertRaises(ValueError):
            linha_de_bresenham((0, 0), (1, 2, 3))
        with self.assertRaises(ValueError):
            linha_de_bresenham((), (1, 2))


if __name__ == "__main__":
    unittest.main()
