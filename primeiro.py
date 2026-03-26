from os import system
from datetime import datetime, timedelta

system('cls')
try:
    calcular_montante = lambda capital,taxajuros,prazo:capital*(1+taxajuros/100)**prazo
    capital = float(input('Por favor insira o capital inicial: '))
    taxajuros = float(input('Por favor insira a taxa de juros: '))
    prazo = int(input('Por favor insira o numero de meses: '))
    investimento = (input('CDB ou LCI? ')) 
    montante = calcular_montante(capital,taxajuros,prazo)
    aplicacao = datetime.now()
    vencimento = aplicacao + timedelta(days=prazo*30)
except ValueError:
    print('Entrada Inválida!')
    print('Insira valores numéricos para o capital, taxa e prazo e meses')
else:
    print('\nResumo do investimento:   ')
    print(f'Tipo de investimento: {investimento}')
    capital = f'{capital:_.2f}'.replace('.',',').replace('_',',')
    montante = f'{montante:_.2f}'.replace('.',',').replace('_',',') 
    print(f'Capital Inicial: {capital}')
    print(f'Taxa de Juros Mensal (em %): {taxajuros}%')
    print(f'Prazo: {prazo} meses')
    print(f'Montante Final: R$ {montante:}')
    print('\nDatas:')
    print(f'Data de Aplicação: {aplicacao.strftime('%d/%m/%Y')}')
    print(f'Data de Vencimento: {vencimento.strftime('%d/%m/%Y')}')
    print('\nPressione Enter para sair...')