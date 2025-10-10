import os
os.system("cls")


while True:
    
    matricula = input("Digite a matrícula: ")
    senha = input("Digite a senha: ")

    if matricula == "200033" and senha == "123":
        print("Login efetuado com sucesso!\n")
        break
    else:
        print("Matrícula ou senha incorreta. Tente novamente.\n")


def INSS(salario_bruto):
    if salario_bruto <= 1518:
        calcular = salario_bruto * 0.075
        return calcular
    elif salario_bruto <= 2793.88:
        calcular = salario_bruto * 0.09
        return calcular
    elif salario_bruto <= 4190.83:
        calcular = salario_bruto * 0.12
        return calcular
    else: 
        calcular = salario_bruto * 0.14
        return calcular

def IRRF(salario_bruto):
    if salario_bruto <= 2428.80:
        print("Sem desconto do IRRF")  
        return 0
    elif salario_bruto <= 2826.85:
        calcular = salario_bruto * 0.075
        return calcular
    elif salario_bruto <= 3751.05:
        calcular = salario_bruto * 0.15
        return calcular
    elif salario_bruto <= 4664.68:
        calcular = salario_bruto * 0.225
        return calcular
    else:
        calcular = salario_bruto * 0.275
        return calcular

def Vale_Transporte(salario_bruto):
    resposta = input("Você quer o vale-transporte? \nUse S ou N para responder: ").upper()
    if resposta == "S":
        calcular = salario_bruto * 0.06
        print(f"Desconto do vale-transporte: {calcular:.2f}")
        return calcular
    elif resposta == "N":
        print("Sem desconto de vale-transporte")
        return 0
    

def VR(vale_reifeicao):
    calcular = vale_refeicao * 0.20
    return calcular


salario_bruto = float(input("Digite seu salário bruto: R$ "))


desconto_INSS = INSS(salario_bruto)
print(f"Desconto do INSS: {desconto_INSS:.2f}")

desconto_IRRF = IRRF(salario_bruto)
print(f"Desconto do IRRF: {desconto_IRRF:.2f}")

desconto_VL = Vale_Transporte(salario_bruto)

vale_refeicao = float(input("Digite o valor total do vale-refeição recebido: R$ "))
desconto_VR = VR(vale_refeicao)
print(f"Desconto do vale-refeição (20%): {desconto_VR:.2f}")

dependentes = int(input("Quantos dependentes do plano de saúde você tem? "))
desconto_plano_saude = 150 * dependentes
print(f"Desconto do plano de saúde: {desconto_plano_saude:.2f}")


valor_liquido = salario_bruto - desconto_INSS - desconto_IRRF - desconto_VL - desconto_VR - desconto_plano_saude
print(f"Valor líquido: {valor_liquido:.2f}")