def calcular_area_retangulo(largura, altura):
    """Função que recebe parâmetros e retorna um valor"""
    area = largura * altura
    return area

def calcular_imc(peso, altura):
    """Função que calcula o IMC e retorna o valor e classificação"""
    imc = peso / (altura ** 2)
    
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25:
        classificacao = "Peso normal"
    elif imc < 30:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obesidade"
    
    return imc, classificacao

print("\n4. FUNÇÃO COM PARÂMETROS E COM RETORNO:")
print("-" * 50)
area = calcular_area_retangulo(5, 3)
print(f"Área do retângulo: {area} m²")

imc_valor, imc_classe = calcular_imc(70, 1.75)
print(f"IMC: {imc_valor:.2f} - {imc_classe}")
exit()
