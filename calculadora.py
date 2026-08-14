n1=float(input('digite um numero: '))  
n2=float(input('digite outro numero: '))

print('escolha uma operação:')
print('1-soma')
print('2-subtração')
print('3-multiplicação')
print('4-divisão')
op=int(input('digite o número da operação desejada: '))

if op==1:
    print('a soma é: ', n1+n2)
elif op==2:
    print('a subtração é: ', n1-n2)
elif op==3:
    print('a multiplicação é: ', n1*n2)
elif op==4:
    if n2!=0:
        print('a divisão é: ', n1/n2)
    else:
        print('erro: divisão por zero')