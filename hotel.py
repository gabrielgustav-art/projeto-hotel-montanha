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
    tit='''
    **********Hotel Da montanha**********
    '''
    print ('='*40)
    print (f"{cores.magenta + cores.amarelo}{tit}{cores.reset}")
    print (F"{cores.azul}SISTEMA DE SIMULAÇÃO DE RESERVA!!! {cores.reset}")
    
    #Entrada de Dados 
    
    nome= input(f"{cores.verde}Entre com o nome do responsável da reserva: {cores.reset}")
    
    #Quantidade de Hospedes 
    while True:
        try:
            qtd= int(input(f"{cores.verde}Entre com a quantidade de Hospédes(1 à 5): "))
            if 1 <= qtd <= 5:
                print (f"{cores.amarelo}A quantidade Hospedes {qtd}!{cores.reset}")
                break
            else:
                print (f"{cores.vermelho}Digite um valor entre 1 e 5!!! {cores.reset}")
        except ValueError:
            print (f"{cores.vermelho}Digite um Valor Válido.{cores.reset}")
        
    while True:
        try:
            diaria= int(input(f"{cores.verde}Digite a quantidade de diárias(1 à 15): {cores.reset}"))
            if 1 <= diaria <= 15:
                print (f"{cores.amarelo}Total de Diáris {diaria}. {cores.reset}")
                break
            else: 
                print (f"{cores.vermelho}Entre com um Valor entre 1 e 15! {cores.reset}")
        except ValueError:
            print (f"{cores.vermelho}Valor incorreto digite novamente. {cores.reset}")
            
    #Tabela de Preços 
    
    tabela= {
        'diaria_grupo': [150.00, 230.00, 300.00, 360.00, 410.00]
    }
    
    Vd= tabela['diaria_grupo'][qtd -1]
    valor_total= Vd*diaria
    
    #Saída De Dados
    print ('='*40)
    print (f"{cores.ciano}{tit}{cores.reset}")
    print (f"{cores.verde}Resumo da Reserva:{cores.reset}")
    print (f"Nome do Responsável: {cores.amarelo}{nome}{cores.reset}")
    print (f"Quantidade de Hóspedes: {qtd}")
    print (f"Quantidade de Diárias: {diaria}")
    print (f"Valor da Diária (para o grupo): R$ {Vd:.2f}")
    print (f"{cores.bold}Valor Total da Reserva: R$ {valor_total:.2f}{cores.reset}")
    print ('='*40)
    
    #Encerramento 
    while True: 
        resposta= input(f"{cores.verde}Deseja Fazer nova simulação S/N: {cores.reset}").upper()
        if resposta == 'S' or resposta == 'N':
            break
        else:
            print (f"{cores.vermelho}Digite S ou N para continuar:")
    if resposta == 'N':
        break
    limpar_tela()
    
#Fim do looping
print (f"{cores.magenta + cores.amarelo}{tit}{cores.reset}")
print (f"{cores.magenta}Obrigado por utilizar nossos sistemas!{cores.reset}")            