"""Troco com menos moedas.

Dado um conjunto de moedas, com quantidade ilimitada de cada uma, encontra a
menor quantidade de moedas que soma exatamente um valor. A estratégia gulosa
(pegar sempre a maior moeda possível) falha em alguns sistemas: com moedas
1, 3 e 4, ela monta o 6 como 4 + 1 + 1, mas o ideal é 3 + 3.

A programação dinâmica resolve todos os valores de 1 até o desejado. O melhor
troco para ``v`` usa alguma moeda ``m`` por último, então ele tem uma moeda a
mais que o melhor troco para ``v - m``. Guardar a última moeda usada em cada
valor permite reconstruir a solução.

Complexidade: O(v * m) de tempo e O(v) de memória, em que v é o valor do troco
e m é a quantidade de moedas distintas.
"""

from collections.abc import Iterable


def troco_minimo(moedas: Iterable[int], valor: int) -> list[int] | None:
    """Retorna as moedas do menor troco para ``valor``, da maior para a menor.

    Retorna None se não for possível formar o valor exato. Se houver empate,
    qualquer uma das combinações com menos moedas pode ser retornada.

    Use a menor unidade da moeda (centavos, por exemplo) para trabalhar só com
    inteiros. Lança ValueError se o valor for negativo ou se alguma moeda não
    for positiva.

    >>> troco_minimo([1, 3, 4], 6)
    [3, 3]
    >>> troco_minimo([5, 10, 25, 50, 100], 90)
    [50, 25, 10, 5]
    >>> troco_minimo([5, 10], 3) is None
    True
    """
    distintas = set(moedas)
    if valor < 0:
        raise ValueError("o valor do troco não pode ser negativo")
    if any(moeda <= 0 for moeda in distintas):
        raise ValueError("as moedas devem ser positivas")

    # Nenhum troco usa mais que ``valor`` moedas, então valor + 1 é "impossível".
    impossivel = valor + 1
    quantidades = [0] + [impossivel] * valor
    ultima_moeda = [0] * (valor + 1)
    for parcial in range(1, valor + 1):
        for moeda in distintas:
            if moeda > parcial:
                continue
            candidata = quantidades[parcial - moeda] + 1
            if candidata < quantidades[parcial]:
                quantidades[parcial] = candidata
                ultima_moeda[parcial] = moeda

    if quantidades[valor] == impossivel:
        return None

    troco = []
    restante = valor
    while restante > 0:
        troco.append(ultima_moeda[restante])
        restante -= ultima_moeda[restante]
    return sorted(troco, reverse=True)
