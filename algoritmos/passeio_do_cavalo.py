"""Passeio do cavalo (heurística de Warnsdorff).

Encontra um caminho em que o cavalo do xadrez visita cada casa do tabuleiro
exatamente uma vez. A heurística de Warnsdorff manda ir sempre para a casa
que tem menos saídas livres: as casas difíceis de alcançar são visitadas cedo,
antes de ficarem isoladas. Nos empates, prefere-se a casa mais distante do
centro.

A heurística sozinha pode falhar, então ela é combinada com backtracking: se o
cavalo fica preso, a última jogada é desfeita e a próxima opção é tentada.
Assim, a busca só retorna ``None`` quando o passeio realmente não existe.

Complexidade, para n casas: O(n) de tempo quando a heurística acerta sem
precisar voltar (o caso típico), exponencial no pior caso; O(n) de memória.
Tabuleiros estreitos, como os de 4 linhas com 8 ou mais colunas, exigem muito
backtracking e podem demorar bastante.
"""

Casa = tuple[int, int]

SALTOS = ((1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2))


def passeio_do_cavalo(
    linhas: int, colunas: int, inicio: Casa = (0, 0)
) -> list[Casa] | None:
    """Retorna as casas na ordem de visita, ou ``None`` se não houver passeio.

    O passeio é aberto: a última casa não precisa alcançar a primeira.

    >>> passeio_do_cavalo(3, 4)
    [(0, 0), (1, 2), (2, 0), (0, 1), (1, 3), (2, 1), (0, 2), (2, 3), (1, 1), (0, 3), (2, 2), (1, 0)]
    >>> len(passeio_do_cavalo(8, 8, (3, 4)))
    64
    >>> passeio_do_cavalo(4, 4) is None
    True
    """
    if linhas < 1 or colunas < 1:
        raise ValueError("o tabuleiro precisa ter ao menos uma linha e uma coluna")
    if not (0 <= inicio[0] < linhas and 0 <= inicio[1] < colunas):
        raise ValueError("a casa inicial está fora do tabuleiro")

    total = linhas * colunas
    # O cavalo alterna de cor a cada salto. Com um número ímpar de casas, ele
    # precisa começar na cor que tem uma casa a mais, a mesma do canto (0, 0).
    if total % 2 == 1 and sum(inicio) % 2 == 1:
        return None
    # Com 4 linhas, as casas das duas linhas externas são metade do total e só
    # alcançam as internas. Começando numa interna, o passeio teria de alternar
    # interna e externa o tempo todo; como a cor também alterna, todas as
    # externas teriam a mesma cor, o que é falso. O mesmo vale para 4 colunas.
    if (linhas == 4 and inicio[0] in (1, 2)) or (colunas == 4 and inicio[1] in (1, 2)):
        return None

    visitadas = {inicio}

    def vizinhas_livres(casa: Casa) -> list[Casa]:
        linha, coluna = casa
        return [
            (linha + dl, coluna + dc)
            for dl, dc in SALTOS
            if 0 <= linha + dl < linhas
            and 0 <= coluna + dc < colunas
            and (linha + dl, coluna + dc) not in visitadas
        ]

    def distancia_do_centro(casa: Casa) -> int:
        # Coordenadas dobradas para o centro ser sempre inteiro.
        return (2 * casa[0] - linhas + 1) ** 2 + (2 * casa[1] - colunas + 1) ** 2

    def opcoes(casa: Casa) -> list[Casa]:
        """Próximas casas em ordem decrescente de preferência."""
        saidas = {vizinha: len(vizinhas_livres(vizinha)) for vizinha in vizinhas_livres(casa)}
        if total - len(visitadas) > 1:
            # Uma casa sem saídas só pode ser a última, e ainda faltam outras.
            if 0 in saidas.values():
                return []
            # Uma casa com uma única saída, se for deixada para depois, tem de
            # ser o fim do passeio. Só cabe uma assim.
            urgentes = [vizinha for vizinha, livres in saidas.items() if livres == 1]
            if len(urgentes) > 2:
                return []
            if len(urgentes) == 2:
                saidas = {vizinha: 1 for vizinha in urgentes}
        return sorted(saidas, key=lambda v: (saidas[v], -distancia_do_centro(v)))

    # Pilha explícita em vez de recursão, para suportar tabuleiros grandes.
    caminho = [inicio]
    pendentes = [iter(opcoes(inicio))]
    while len(caminho) < total:
        proxima = next(pendentes[-1], None)
        if proxima is not None:
            caminho.append(proxima)
            visitadas.add(proxima)
            pendentes.append(iter(opcoes(proxima)))
            continue
        pendentes.pop()
        visitadas.remove(caminho.pop())
        if not caminho:
            return None
    return caminho
