print("=== calculadora ===")

continuar = "S" 

while continuar == "S":
    print("1 - adição")
    print("2 - subtração")
    print("3 - multiplicação")
    print("4 - divisão")

    operacao = input("Escolha a Operacao: ")

    numero1 = float(input("Digite o primeiro numero: "))
    numero2 = float(input("Digite o segundo numero: "))

    if operacao == "1":
       print("Resultado:", numero1 + numero2)

    elif operacao == "2":
       print("Resultado:", numero1 - numero2)

    elif operacao == "3":
       print("Resultado:", numero1 * numero2)

    elif operacao == "4":
       if numero2 == 0:
          print("Não é possível dividir por zero.")
       else: 
          print("Resultado:", numero1 / numero2) 

    else:
       print("Operação inválida.") 

    continuar = input("Deseja fazer outra operação? (S/N): ")

    if continuar == "N": 
       break

print("Calculadora encerrada.")

