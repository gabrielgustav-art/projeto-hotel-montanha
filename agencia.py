#Agencia de Viagens 
#Estudos
#Dev: Gabriel Alves

import os
import time

# BLOCO DE CLASSES CORES E ESTILIZAÇÕES
class cores:
    reset = '\033[0m'
    bold = '\033[01m'
    vermelho = '\033[31m'
    verde = '\033[32m'  
    amarelo = '\033[33m'
    azul = '\033[34m'
    magenta = '\033[35m'
    ciano ='\033[36m'

def limpar_tela():
    '''Função para limpar a tela do terminal'''
    os.system('cls' if os.name == 'nt' else 'clear')
    
while True:
    tit= '''
    Agência de Viagens G'alves
    '''
    print ('*'*40)
    print (f"{cores.vermelho + cores.amarelo} {tit} {cores.reset}")
    print ('*'*40)
    time.sleep(1.2)
    #Entrada de Dados 
    Nome= input('Entre com o nome do responsavel pela reserva: ')
    #Opções de pacotes 
    while True:
        Tp= input('Entre com o tipo de Pacote Basic ou Lux: ').strip() .capitalize()
        if Tp == 'Basic' or Tp == 'Lux':
            print (F"{cores.verde} Pacote {Tp} Selecionado Com Susucesso! {cores.reset}")
            time.sleep(0.5)
            break
        else:
            print (f"{cores.vermelho} Opção inválida. Por Favor digite Basic ou Lux. {cores.reset}")
            time.sleep(0.8)
            limpar_tela
    #Quantidade de Pessoas
    while True:    
        try:
            Qp= int(input('Digite a quantidade de Pessoas de 1 à 4: '))
            if 1 <= Qp <= 4:
                print (f"{cores.verde}Voce digitou {Qp} de pessoa(s) {cores.reset}")
                time.sleep(0.5)
                break
            else: 
                print(f"{cores.vermelho} Digite um Valor entre 1 e 4 {cores.reset}")
                time.sleep(0.8)
        except ValueError:
            print (f"{cores.vermelho}Digite um numero Válido{cores.reset}")
            time.sleep(0.8)
#Quantidade de Dias 
    while True:
        try: 
            Dias= int(input('Digite a quantidade de dias entre 1 e 10: '))
            if 1 <= Dias <= 10:
                print (f"{cores.verde}A quantidade diárias é {Dias}{cores.reset}")
                time.sleep(0.5)
                break
            else:
                print (f"{cores.vermelho}Digite um Valor entre 1 e 10{cores.reset}")
                time.sleep(0.8)
        except ValueError:
            print (f"{cores.vermelho}Digite um valor válido{cores.reset}")
    limpar_tela()
    
    #Tabela de Preços 
    tabela= { 
        'Econômico': [180.00, 300.00, 420.00, 520.00],
        'Lux': [280.00, 470.00, 640.00, 790.00]
        }
    
    # Processamento de Dados 
    if Tp == 'Basic':
        if Qp == 1:
            Vd= 180.00
        elif Qp == 2:
            Vd= 300.00
        elif Qp == 3:
            Vd= 420.00
        elif Qp == 4:
            Vd= 520.00
    elif Tp == 'Lux':
        if Qp == 1:
            Vd= 280.00
        elif Qp == 2:
            Vd= 470.00
        elif Qp == 3:
            Vd=640.00
        elif Qp == 4:
            Vd= 790.00
    Valor_total= Qp*Dias*Vd
    limpar_tela
    
    #Saida de Dados
    limpar_tela()
    print ('='*40)
    print (f"{cores.vermelho + cores.amarelo}{tit} {cores.reset}")
    print (f"{cores.verde}Resumo da Reserva:{cores.reset}")
    print (f"Nome do responsável da Reserva:{cores.amarelo} {Nome}{cores.reset} ")
    print (f"Pacote Escolhido: {Tp}")
    print (f"Valor da diária: R${Vd}")
    print (f"Quantidade de Pessoas: {Qp}")
    print (f"Valor Total da Reserva: R${Valor_total}")
    print ('='*40)
    
    
    while True:
        resposta= input('Deseja Fazer outra simulação S/N? ').upper()
        if resposta == 'S' or resposta == 'N':
            break
        else:
            print (f"{cores.azul}'Digite S ou N '{cores.reset}")
        
    if resposta == 'N':    
        
        break
limpar_tela() 
#Fim Do Programa 
print (tit)
print (f"{cores.magenta}Volte Sempre{cores.reset}")
time.sleep(1.5)