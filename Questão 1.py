import os
os.system("cls")



def INSS(salario_bruto):
  
  if  salario_bruto <= 1518:
      calcular = salario_bruto * 0.075
      return calcular
  
  elif salario_bruto >= 1518.01 and salario_bruto <= 2793.88:
      calcular = salario_bruto * 0.09
      return calcular
  
  elif  salario_bruto >= 2793.89 and salario_bruto <= 4190.83:
      calcular = salario_bruto * 0.12
      return calcular
  
  else: 
      calcular = salario_bruto * 0.14
      return calcular 

def IRRF(salario_bruto):

  
    if salario_bruto <= 2428.80:
        print ("Sem deconto do IRRF")  
            
    elif salario_bruto >= 2428.81 and 2826.85:
        calcular = salario_bruto * 0.075
        return calcular
    
    elif salario_bruto >= 2826.66 and 3751.05:
       calcular = salario_bruto * 0.15
       return calcular
    
    elif salario_bruto >= 3751.06 and 4664.68:
       calcular = salario_bruto * 0.225
       return calcular
    else:
       calcular * 0.275


  
   

salario_bruto = float(input("Digite seu salário bruto:R$ "))


desconto_INSS = INSS(salario_bruto)
print(f"Desconto do INSS: {desconto_INSS:.2f}")

desconto_IRRF = IRRF(salario_bruto)
print(f"Desconto do IRRF: {desconto_IRRF}")

Vale_tranporte = input("Vôce quer o  vale transporte ? \nUse S ou N para responder: ").upper()
if Vale_tranporte =="S":
    desconto_VL =salario_bruto * 0.06
    print(f"Desconto do vale transporte: {desconto_VL}")
elif Vale_tranporte == "N":
    print("Sem desonto de vale tranporte") 



  
dependentes = int(input(f"Quantos dependentes do plano de saúde vôce tem:"))
desconto_plano_saude = 150 * dependentes
print(f"O desconto do plano de saúde: {desconto_plano_saude}")

