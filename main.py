#calculadora simples para treinar 

while True:
    num1 = float(input("Digite o primeiro numero da sua conta:"))
    num2 = float(input("Digite o segundo numero da sua conta:"))

    operador = input("Escolha sua operação(+ - / *):")

    if operador == "+":
        print(f"{num1} + {num2} = {num1 + num2}")

    elif operador == "-":
        print(f"{num1} - {num2} = {num1 - num2}")

    elif operador == "*":
        print(f"{num1} x {num2} = {num1 * num2}")

    elif operador == "/":
        if num2 or num1 == 0:
            print("Não é possivel dividir por zero!")
        else:
            print(f"{num1} / {num2} = {num1 / num2}")

    else :
        print("Erro, insira um operador valido!")

