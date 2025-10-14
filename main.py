def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: Divisão por zero"
    return a / b
def exibir_menu():
    print("Selecione uma operação:")
    print("1. Soma")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Sair")
def calculadora():
    while True:
        exibir_menu()
        escolha = input("Digite o número da operação desejada (1/2/3/4/5): ")

        if escolha == '5':
            print("Saindo...")
            break

        if escolha in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Digite o primeiro número: "))
                num2 = float(input("Digite o segundo número: "))
            except ValueError:
                print("Entrada inválida. Por favor, digite números válidos.")
                continue

            if escolha == '1':
                resultado = somar(num1, num2)
                print(f"A soma de {num1} e {num2} é: {resultado}")
            elif escolha == '2':
                resultado = subtrair(num1, num2)
                print(f"A subtração de {num1} e {num2} é: {resultado}")
            elif escolha == '3':
                resultado = multiplicar(num1, num2)
                print(f"A multiplicação de {num1} e {num2} é: {resultado}")
            elif escolha == '4':
                resultado = dividir(num1, num2)
                print(f"A divisão de {num1} e {num2} é: {resultado}")

        else:
            print("Opção inválida. Por favor, selecione uma operação válida.")
if __name__ == "__main__":
    calculadora()
