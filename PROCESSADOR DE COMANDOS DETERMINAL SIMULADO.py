comando = input("Digite comando (ex: mover norte 10): ").lower()
partes = comando.split()
match partes:
    case ["mover", direcao, distancia] if distancia.isdigit():
        print(f"A mover {direcao} por {distancia} passos")
    case ["mover", direcao]:
        print(f"A mover {direcao} por 1 passo (padrão)")
    case ["atacar"]:
        print("A atacar inimigo!")
    case ["usar", item]:
        print(f"A usar {item}")
    case ["sair"]:
        print("A sair do jogo...")
    case ["olhar"]:
        print("A olhar em volta...")
    case _:
        print("Comando inválido! Use: mover <direcao> <distancia> / atacar / usar <item> / sair")
