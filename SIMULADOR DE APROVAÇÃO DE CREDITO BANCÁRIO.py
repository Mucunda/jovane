salario = float(input("Salário líquido: "))
emprestimo = float(input("Valor do empréstimo: "))
prazo = int(input("Prazo em meses: "))
historico = input("Histórico de incumprimento (S/N): ").upper()
# Prestação com juro simples 1.5% ao mês
juros_total = emprestimo * 0.015 * prazo
total_pagar = emprestimo + juros_total
prestacao = total_pagar / prazo
percentual = (prestacao / salario) * 100
print(f"Prestação mensal: {prestacao:.2f} Kz ({percentual:.1f}% do salário)")
if historico == "S":
    print("RECUSADO - Histórico de incumprimento")
elif percentual > 30:
    print("RECUSADO - Prestação ultrapassa 30% do salário")
elif 20 <= percentual <= 30:
    if prazo <= 24:
        print("APROVADO - Até 24 meses")
    else:
        print("RECUSADO - Para 20-30%, prazo máximo é 24 meses")
else:  # abaixo de 20%
    print("APROVADO - Para qualquer prazo até 60 meses")
