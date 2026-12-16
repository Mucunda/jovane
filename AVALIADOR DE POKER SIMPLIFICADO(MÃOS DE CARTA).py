def avaliar_poker(c1, c2, c3):
    # c1, c2, c3 são tuplas (valor, naipe) ex: (10, "Copas")
    v1, n1 = c1
    v2, n2 = c2
    v3, n3 = c3
    match (v1 == v2 == v3, v1 == v2 or v2 == v3 or v1 == v3, n1 == n2 == n3, sorted([v1, v2, v3])):
        case (True, _, _, _):
            return "Trio - 3 valores iguais"
        case (_, _, True, [a, b, c]) if b == a + 1 and c == b + 1:
            return "Sequência de Mesmo Naipe - A melhor!"
        case (_, _, _, [a, b, c]) if b == a + 1 and c == b + 1:
            return "Sequência Simples"
        case (_, True, _, _):
            return "Par - Um Naipe"
        case (_, _, True, _):
            return "Mesmo Naipe"
        case _:
            return "Carta Alta"


# Teste
print(avaliar_poker((10, "Copas"), (10, "Ouros"), (10, "Paus")))
print(avaliar_poker((5, "Copas"), (6, "Copas"), (7, "Copas")))
print(avaliar_poker((2, "Copas"), (5, "Ouros"), (9, "Paus")))
