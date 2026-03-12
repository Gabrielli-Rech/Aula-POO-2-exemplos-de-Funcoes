# 5.1 PARÂMETROS POSICIONAIS
def somar_tres_numeros(a, b, c):
    """Parâmetros posicionais obrigatórios"""
    return a + b + c

print("\n5.1 PARÂMETROS POSICIONAIS:")
print("-" * 40)
resultado = somar_tres_numeros(10, 20, 30)
print(f"Soma: 10 + 20 + 30 = {resultado}")
exit()



============================================================================
# 5.2 PARÂMETROS COM VALORES PADRÃO (DEFAULT)
def criar_perfil(nome, idade, profissao="Estudante", ativo=True):
    """Parâmetros com valores padrão"""
    status = "Ativo" if ativo else "Inativo"
    return f"{nome}, {idade} anos, {profissao} - Status: {status}"

print("\n5.2 PARÂMETROS COM VALORES PADRÃO:")
print("-" * 40)
print(criar_perfil("Carlos", 22))  # Usando valores padrão
print(criar_perfil("Ana", 25, "Engenheira"))  # Sobrescrevendo profissão
print(criar_perfil("Bruno", 30, "Designer", False))  # Todos os parâmetros
exit()



============================================================================
# 5.3 PARÂMETROS NOMEADOS (KEYWORD ARGUMENTS)
def calcular_desconto(preco, desconto_percentual=0, desconto_fixo=0):
    """Função que pode ser chamada com parâmetros nomeados"""
    desconto_total = (preco * desconto_percentual / 100) + desconto_fixo
    preco_final = max(preco - desconto_total, 0)
    return preco_final

print("\n5.3 PARÂMETROS NOMEADOS:")
print("-" * 40)
preco_original = 100

# Diferentes formas de chamar a função
print(f"Preço original: R$ {preco_original}")
print(f"Com 10% desconto: R$ {calcular_desconto(preco_original, desconto_percentual=10)}")
print(f"Com R$ 15 desconto: R$ {calcular_desconto(preco_original, desconto_fixo=15)}")
print(f"Com ambos os descontos: R$ {calcular_desconto(preco_original, desconto_percentual=10, desconto_fixo=5)}")
exit()







# 5.4 *ARGS - ARGUMENTOS VARIÁVEIS POSICIONAIS
def calcular_media(*numeros):
    """Função que aceita qualquer quantidade de números"""
    if not numeros:
        return 0
    
    total = sum(numeros)
    media = total / len(numeros)
    return media

print("\n5.4 *ARGS - ARGUMENTOS VARIÁVEIS:")
print("-" * 40)
print(f"Média de 10, 20: {calcular_media(10, 20)}")
print(f"Média de 5, 10, 15, 20: {calcular_media(5, 10, 15, 20)}")
print(f"Média de 8, 9, 7, 10, 6, 8: {calcular_media(8, 9, 7, 10, 6, 8)}")
exit()

def listar_compras(titulo, *itens):
    """Combinando parâmetro normal com *args"""
    print(f"\n{titulo}:")
    for i, item in enumerate(itens, 1):
        print(f"  {i}. {item}")

listar_compras("Lista de Supermercado", "Arroz", "Feijão", "Açúcar", "Café", "Leite")
exit()








# 5.5 **KWARGS - ARGUMENTOS VARIÁVEIS NOMEADOS
def criar_conta(**dados):
    """Função que aceita qualquer quantidade de parâmetros nomeados"""
    print("\nConta criada com os seguintes dados:")
    for chave, valor in dados.items():
        print(f"  {chave.capitalize()}: {valor}")
    return len(dados)

print("\n5.5 **KWARGS - ARGUMENTOS NOMEADOS VARIÁVEIS:")
print("-" * 40)
campos = criar_conta(
    nome="Tio Ivo",
    email="tioivo@email.com",
    telefone="(11) 99999-9999",
    endereco="Rua das Flores, 123",
    cidade="Porto Alegre"
)
print(f"Total de campos preenchidos: {campos}")
exit()







# 5.6 COMBINANDO TODOS OS TIPOS
def funcao_completa(obrigatorio, padrao="valor_padrao", *args, **kwargs):
    """Função que combina todos os tipos de parâmetros"""
    print(f"\nParâmetro obrigatório: {obrigatorio}")
    print(f"Parâmetro com padrão: {padrao}")
    
    if args:
        print(f"Argumentos posicionais extras: {args}")
    
    if kwargs:
        print("Argumentos nomeados extras:")
        for chave, valor in kwargs.items():
            print(f"  {chave}: {valor}")

print("\n5.6 COMBINANDO TODOS OS TIPOS:")
print("-" * 40)
funcao_completa(
    "Este é obrigatório",
    "Valor customizado",
    "extra1", "extra2", "extra3", "extra4", 
    categoria="exemplo",
    versao=1.0,
    ativo=True
)
exit()