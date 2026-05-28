import time

tentativas = 0
usuario = str(input('Digite o seu usuário:'))
senha = '12345'
password = str(input('Digite a senha:'))

while True:
    if senha != password:
        password = str(input('Tente novamente:'))
        tentativas += 1 

        if tentativas >= 3:
            for tempo in range(10,-1,-1):
                if senha == password:
                    break
                print(f'Tente novamente em {tempo} segundo(s)')
                time.sleep(1)
  
    else:
        print('Acesso liberado!')
        break