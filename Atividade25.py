# Crie um programa que pergunte a quantidade de um produto em estoque.
#  Se for igual a 0, exiba “Produto esgotado.”
#  Se for até 5, exiba “Estoque baixo.” 
# Caso contrário, exiba “Estoque normal.”

print('Bem vindo ao estoque!')
quantidade= int(input('Quantas unidades restam do produto: '))
if quantidade == 0:
    print('Estoque esgotado')
elif quantidade <= 5:
    print('Estoque baixo')
else:
    print('Estoque normal')