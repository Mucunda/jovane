a = float(input("Lado a: "))
b = float(input("Lado b: "))
c = float(input("Lado c: "))
# Verifica se forma triângulo
if a + b <= c or a + c <= b or b + c <= a:
    print("Não forma um triângulo!")
else:
    # Pelos lados
    if a == b == c:
        tipo_lado = "Equilátero"
    elif a == b or b == c or a == c:
        tipo_lado = "Isósceles"
    else:
        tipo_lado = "Escaleno"
    # Pelos ângulos - Teorema de Pitágoras generalizado
    lados = sorted([a, b, c])
    x, y, z = lados[0], lados[1], lados[2]  # z é o maior
    if z**2 == x**2 + y**2:
        tipo_angulo = "Retângulo"
    elif z**2 > x**2 + y**2:
        tipo_angulo = "Obtusângulo"
    else:
        tipo_angulo = "Acutângulo"

    print(f"Triângulo {tipo_lado} e {tipo_angulo}")
