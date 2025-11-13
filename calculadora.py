# Abaixo está um exemplo simples de uma calculadora que realiza operações básicas
# como adição, subtração, multiplicação e divisão com base na entrada do usuário



# Solicita ao usuário a operação desejada e os números para calcular

operacao = input("Digite a operação que deseja realizar (+, -, *, /): ")

numero1= float(input("Digite o primeiro número: "))

numero2= float(input("Digite o segundo número: "))

# Realiza a operação escolhida e exibe o resultado

if operacao == "+":
    resultado = numero1 + numero2
    print(f"O resultado da adição é: {resultado}")
elif operacao == "-":
    resultado = numero1 - numero2
    print(f"O resultado da subtração é: {resultado}")
elif operacao == "*":
    resultado = numero1 * numero2
    print(f"O resultado da multiplicação é: {resultado}")
elif operacao == "/":
    if numero2 != 0:
        resultado = numero1 / numero2
        print(f"O resultado da divisão é: {resultado}")
    else:
        print("Erro: Divisão por zero não é permitida.")
else:
    print("Operação inválida. Por favor, escolha entre +, -, * ou /.")
