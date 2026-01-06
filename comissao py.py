def calcular_comissao(salario_base, valor_venda):
    if valor_venda >= 55000 and valor_venda <= 100000:
        comissao = valor_venda * 0.02
    elif valor_venda < 55000:
        comissao = 100
    else:
        comissao = 5000
    
    salario_final = salario_base + comissao
    return comissao, salario_final

def main():
    salario_base = float(input("Digite o salário-base do funcionário: "))
    valor_venda = float(input("Digite o valor de venda mensal do funcionário: "))
    
    comissao, salario_final = calcular_comissao(salario_base, valor_venda)
    
    if comissao:
        print("A comissão é de", comissao)
    print("O salário final do funcionário é:", salario_final)

if __name__ == "__main__":
    main()
    
