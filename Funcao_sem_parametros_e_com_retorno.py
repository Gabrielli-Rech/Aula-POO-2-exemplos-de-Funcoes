def obter_data_atual():
    """Função que não recebe parâmetros mas retorna um valor"""
    from datetime import datetime
    return datetime.now().strftime("%d/%m/%Y %H:%M:%S")

def obter_numero_aleatorio():
    """Outro exemplo de função sem parâmetros com retorno"""
    import random
    return random.randint(1, 100)

print("\n2. FUNÇÃO SEM PARÂMETROS E COM RETORNO:")
print("-" * 50)
data = obter_data_atual()
numero = obter_numero_aleatorio()
print(f"Data atual: {data}")
print(f"Número aleatório: {numero}")
exit()