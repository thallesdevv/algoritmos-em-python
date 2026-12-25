"""Linha de Bresenham.

Escolhe quais pixels de uma grade devem ser acesos para desenhar um segmento
de reta entre dois pontos inteiros. A cada passo, um erro acumulado indica se
o próximo pixel avança na horizontal, na vertical ou nas duas direções, de modo
que o traçado fique sempre o mais perto possível da reta ideal. Usa somente
somas, subtrações e comparações de inteiros, sem ponto flutuante.

Complexidade: O(n) de tempo e de memória para guardar os pixels, em que n é o
maior valor entre a distância horizontal e a vertical dos extremos.
"""

Pixel = tuple[int, int]


def linha_de_bresenham(inicio: Pixel, fim: Pixel) -> list[Pixel]:
    """Retorna os pixels do segmento, de ``inicio`` até ``fim``, inclusive.

    Lança ``ValueError`` se algum ponto não tiver exatamente duas coordenadas
    inteiras.

    >>> linha_de_bresenham((0, 0), (5, 2))
    [(0, 0), (1, 0), (2, 1), (3, 1), (4, 2), (5, 2)]
    >>> linha_de_bresenham((2, 3), (2, 1))
    [(2, 3), (2, 2), (2, 1)]
    >>> linha_de_bresenham((4, 4), (4, 4))
    [(4, 4)]
    """
    for ponto in (inicio, fim):
        if len(ponto) != 2 or not all(isinstance(c, int) for c in ponto):
            raise ValueError("cada ponto deve ter duas coordenadas inteiras")

    x, y = inicio
    x_final, y_final = fim
    distancia_x = abs(x_final - x)
    distancia_y = abs(y_final - y)
    passo_x = 1 if x < x_final else -1
    passo_y = 1 if y < y_final else -1
    erro = distancia_x - distancia_y

    pixels = [(x, y)]
    while (x, y) != (x_final, y_final):
        # O dobro do erro evita a comparação com meio pixel (0,5).
        erro_dobrado = 2 * erro
        if erro_dobrado >= -distancia_y:
            erro -= distancia_y
            x += passo_x
        if erro_dobrado <= distancia_x:
            erro += distancia_x
            y += passo_y
        pixels.append((x, y))
    return pixels
