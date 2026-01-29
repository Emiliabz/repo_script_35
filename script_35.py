#Colocando do nÃºmero menor para o maior

n1 = int(input('Digite o primeiro nÃºmero: '))
n2 = int(input('Digite o segundo: '))
n3 = int(input('Digite o terceiro: '))

maior = n1
if n2 > n1 and n2 > n3:
    maior = n2
if n3 > n1 and n3 > n2:
    maior = n3

menor = n1
if n2 < n1 and n2 < n3:
    menor = n2
if n3 < n1 and n3 < n2:
    menor = n3

meio = (n1 + n2 + n3) - maior - menor

print('-' * 30)
print(f'Ordem decrescente: {maior}, {meio} e {menor}')
