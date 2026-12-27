"""Transformada de Burrows-Wheeler (BWT).

Reorganiza os caracteres de um texto de modo que os iguais tendam a ficar
juntos, sem perder informação: o texto original pode ser reconstruído só a
partir do resultado. Ela não comprime nada sozinha, mas facilita o trabalho de
quem vem depois, como a compressão RLE. É a base do bzip2 e de índices usados
para procurar trechos em genomas.

Na definição, um marcador que não aparece no texto é colocado no fim, todas as
rotações do resultado são ordenadas e a última coluna dessa tabela é a
transformada. O marcador conta como menor que qualquer outro caractere, então
ordenar as rotações é o mesmo que ordenar os sufixos. Por isso aqui se usa o
vetor de sufixos, sem montar a tabela.

A inversa usa uma propriedade da tabela: a k-ésima ocorrência de um caractere
na última coluna e a k-ésima ocorrência dele na primeira são o mesmo caractere
do texto. Seguindo essa ligação de linha em linha, o texto aparece de trás para
frente.

Complexidade, para um texto de tamanho n com s caracteres distintos:
- transformada: O(n log n) de tempo, O(n) de memória;
- inversa: O(n + s log s) de tempo, O(n) de memória.
"""

from algoritmos.merge_sort import merge_sort
from algoritmos.vetor_de_sufixos import vetor_de_sufixos


def _validar_marcador(marcador: str) -> None:
    """Lança ``ValueError`` se ``marcador`` não for um único caractere."""
    if len(marcador) != 1:
        raise ValueError("o marcador deve ter exatamente um caractere")


def transformar(texto: str, marcador: str = "$") -> str:
    """Retorna a transformada de Burrows-Wheeler de ``texto``.

    O resultado tem um caractere a mais que o texto, o ``marcador``. Lança
    ``ValueError`` se o marcador não for um único caractere ou se ele já
    aparecer no texto.

    >>> transformar("banana")
    'annb$aa'
    >>> transformar("banana", marcador="#")
    'annb#aa'
    >>> transformar("")
    '$'
    """
    _validar_marcador(marcador)
    if marcador in texto:
        raise ValueError("o marcador não pode aparecer no texto")

    if not texto:
        return marcador

    # A primeira rotação começa no marcador e termina no fim do texto.
    ultima_coluna = [texto[-1]]
    for inicio in vetor_de_sufixos(texto):
        ultima_coluna.append(texto[inicio - 1] if inicio > 0 else marcador)
    return "".join(ultima_coluna)


def reverter(transformada: str, marcador: str = "$") -> str:
    """Reconstrói o texto original a partir da sua ``transformada``.

    ``marcador`` deve ser o mesmo usado em ``transformar``. Lança
    ``ValueError`` se ele não for um único caractere, se não aparecer
    exatamente uma vez ou se nenhum texto gerar essa transformada.

    >>> reverter("annb$aa")
    'banana'
    >>> reverter("$")
    ''
    """
    _validar_marcador(marcador)
    if transformada.count(marcador) != 1:
        raise ValueError("o marcador deve aparecer exatamente uma vez")

    quantidades: dict[str, int] = {}
    for caractere in transformada:
        quantidades[caractere] = quantidades.get(caractere, 0) + 1
    del quantidades[marcador]

    # Linha em que cada caractere começa na primeira coluna. A linha 0 é a do
    # marcador, que vem antes de todos.
    proxima_linha = {marcador: 0}
    linha = 1
    for caractere in merge_sort(list(quantidades)):
        proxima_linha[caractere] = linha
        linha += quantidades[caractere]

    # Liga cada caractere da última coluna à sua linha na primeira.
    ligacao = []
    for caractere in transformada:
        ligacao.append(proxima_linha[caractere])
        proxima_linha[caractere] += 1

    invertido = []
    linha = 0
    for _ in range(len(transformada) - 1):
        # O marcador só pode surgir depois de todos os outros caracteres.
        if transformada[linha] == marcador:
            raise ValueError("a transformada é inválida")
        invertido.append(transformada[linha])
        linha = ligacao[linha]
    return "".join(reversed(invertido))
