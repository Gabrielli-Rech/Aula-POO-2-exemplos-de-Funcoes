def fatorial(n):
    """Exemplo de função recursiva"""
    if n <= 1:
        return 1
    return n * fatorial(n - 1)

def fibonacci(n):
    """Sequência de Fibonacci usando recursão"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("\n7. FUNÇÕES RECURSIVAS:")
print("-" * 40)
print(f"Fatorial de 5: {fatorial(5)}")
print(f"Sequência Fibonacci até 10: {[fibonacci(i) for i in range(10)]}")

print("\n" + "="*80)
print("RESUMO: TODOS OS TIPOS DE FUNÇÕES FORAM DEMONSTRADOS!")
print("="*80)
