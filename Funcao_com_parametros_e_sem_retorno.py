def exibir_informacoes(nome, idade, cidade):
    """Função que recebe parâmetros mas não retorna valor"""
    print(f"Nome: {nome}")
    print(f"Idade: {idade} anos")
    print(f"Cidade: {cidade}")
    print("Informações exibidas com sucesso!")

def cumprimentar_pessoa(nome, tratamento="Sr(a)"):
    """Função com parâmetro opcional"""
    print(f"Olá {tratamento} {nome}, seja bem-vindo(a)!")

print("\n3. FUNÇÃO COM PARÂMETROS E SEM RETORNO:")
print("-" * 50)
exibir_informacoes("João Silva", 30, "São Paulo")
print()
cumprimentar_pessoa("Maria")
cumprimentar_pessoa("Ana", "Dra.")
exit()