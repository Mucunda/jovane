# Simula respostas JSON
# Teste 1: {"status": "ok", "dados": {"perfil": "admin", "ativo": True}}
# Teste 2: {"status": "erro", "codigo": 401}
status = input("Status (ok / erro): ")
resposta = {"status": status}
if status == "ok":
    perfil = input("Perfil (admin / user): ")
    ativo = input("Ativo (True / False): ") == "True"
    resposta = {"status": "ok", "dados": {"perfil": perfil, "ativo": ativo}}
else:
    codigo = int(input("Código de erro (401 / 404 / 500): "))
    resposta = {"status": "erro", "codigo": codigo}
match resposta:
    case {"status": "ok", "dados": {"perfil": "admin", "ativo": True}}:
        print("Utilizador ADMIN ativo - Acesso total permitido")
    case {"status": "ok", "dados": {"perfil": "admin", "ativo": False}}:
        print("Utilizador ADMIN inativo - Conta bloqueada")
    case {"status": "ok", "dados": {"perfil": perfil, "ativo": True}}:
        print(f"Utilizador {perfil} ativo - Acesso limitado")
    case {"status": "erro", "codigo": 401}:
        print("Erro 401 - Não autenticado! Faça login novamente")
    case {"status": "erro", "codigo": 404}:
        print("Erro 404 - Recurso não encontrado")
    case {"status": "erro", "codigo": codigo}:
        print(f"Erro {codigo} - Erro genérico da API")
    case _:
        print("Resposta malformada! Formato inválido")
