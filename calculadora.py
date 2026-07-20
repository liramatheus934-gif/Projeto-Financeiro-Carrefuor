a = float(input('Digite um número: '))
b = float(input('Digite outro número: '))
equacao = int(input('Digite 1 se quiser somar, 2 se quiser subtrair, 3 se quiser dividir, 4 se quiser multiplicar e 5 se quiser uma potência: '))
if equacao == 1:
    print(a+b)
elif equacao == 2:
    print(a-b)
elif equacao == 3:
    print(a/b)
elif equacao == 4:
    print(a*b)
elif equacao == 5:
    print(a**b)