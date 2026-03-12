
print("\n" + "="*80)
print("EXEMPLOS PRÁTICOS AVANÇADOS")
print("="*80)

# 6.1 FUNÇÃO QUE RETORNA MÚLTIPLOS VALORES
def analisar_vendas(vendas):
    """Análise completa de uma lista de vendas"""
    total = sum(vendas)
    media = total / len(vendas) if vendas else 0
    maior = max(vendas) if vendas else 0
    menor = min(vendas) if vendas else 0
    
    return total, media, maior, menor

print("\n6.1 FUNÇÃO COM MÚLTIPLOS RETORNOS:")
print("-" * 40)
vendas_mes = [1500, 2300, 1800, 2100, 1900, 2500, 1700]
total, media, maior, menor = analisar_vendas(vendas_mes)

print(f"Vendas do mês: {vendas_mes}")
print(f"Total: R$ {total:.2f}")
print(f"Média: R$ {media:.2f}")
print(f"Maior venda: R$ {maior:.2f}")
print(f"Menor venda: R$ {menor:.2f}")
exit()





# 6.2 FUNÇÃO COM VALIDAÇÃO DE DADOS
def validar_e_processar_idade(idade_str, nome="Usuário"):
    """Função que valida entrada e processa dados"""
    try:
        idade = int(idade_str)
        
        if idade < 0:
            return f"Erro: {nome}, idade não pode ser negativa!"
        elif idade > 150:
            return f"Erro: {nome}, idade muito alta!"
        elif idade < 18:
            return f"{nome} é menor de idade ({idade} anos)"
        else:
            return f"{nome} é maior de idade ({idade} anos)"
            
    except ValueError:
        return f"Erro: '{idade_str}' não é uma idade válida!"

print("\n6.2 FUNÇÃO COM VALIDAÇÃO:")
print("-" * 40)
print(validar_e_processar_idade("25", "João"))
print(validar_e_processar_idade("16", "Maria"))
print(validar_e_processar_idade("abc", "Pedro"))
print(validar_e_processar_idade("-5"))
exit()







# 6.3 FUNÇÃO COMO PARÂMETRO (HIGHER-ORDER FUNCTION)
def aplicar_operacao(lista_numeros, operacao):
    """Função que recebe outra função como parâmetro"""
    return [operacao(num) for num in lista_numeros]

def quadrado(x):
    return x ** 2

def cubo(x):
    return x ** 3

def dobrar(x):
    return x * 2

print("\n6.3 FUNÇÃO COMO PARÂMETRO:")
print("-" * 40)
numeros = [1, 2, 3, 4, 5]
print(f"Números originais: {numeros}")
print(f"Quadrados: {aplicar_operacao(numeros, quadrado)}")
print(f"Cubos: {aplicar_operacao(numeros, cubo)}")
print(f"Dobrados: {aplicar_operacao(numeros, dobrar)}")
exit()








# 6.4 FUNÇÃO LAMBDA (FUNÇÃO ANÔNIMA)
print("\n6.4 FUNÇÕES LAMBDA:")
print("-" * 40)

# Lambdas simples
multiplicar_por_3 = lambda x: x * 3
eh_par = lambda x: x % 2 == 0

print(f"5 multiplicado por 3: {multiplicar_por_3(5)}")
print(f"8 é par? {eh_par(8)}")
print(f"7 é par? {eh_par(7)}")
exit()




# Lambda com múltiplos parâmetros
somar = lambda a, b: a + b
print(f"Soma de 10 + 15: {somar(10, 15)}")

# Lambda em aplicações práticas
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = list(filter(lambda x: x % 2 == 0, numeros))
quadrados = list(map(lambda x: x ** 2, numeros))

print(f"Números: {numeros}")
print(f"Apenas pares: {pares}")
print(f"Quadrados: {quadrados}")
exit()
