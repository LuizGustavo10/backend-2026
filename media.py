import webbrowser

#Entrada de dados
nota1 = float(input("Insira a primeira nota: "))
nota2 = float(input("Insira a segunda nota: "))
nota3 = float(input("Insira a terceira nota: "))
nota4 = float(input("Insira a quarta nota: "))

total = (nota1 + nota2 + nota3 + nota4) / 4

print("A nota final é ", total)
if total < 60:
    print("Você foi reprovado! vai fazer o Se Liga!")
    webbrowser.open("https://www.youtube.com/watch?v=6Sr6tN3NAsQ")
elif total < 70:
    print("Sua nota foi boa! ")
elif total < 80:
    print("Nota Excelente! ")
elif total < 90:
    print("Parabéns pela nota! ")
else:
    print("Melhor nota possível! ")

if(total < 60):
    print("Reprovado! ")
