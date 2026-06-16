import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt


try:
    print('Obtendo os dados...')
    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    #print(df_ocorrencias.head())

    df_mes_ano = df_ocorrencias [['mes_ano','estelionato']]

    df_mes_ano = df_mes_ano.groupby('mes_ano', as_index=False)['estelionato'].sum()

except Exception as e:
    print(f'Erro ao obter {e}')

try:
    print('Calculando as medidas...')
    array_estelionato = np.array(df_mes_ano['estelionato'])

    media_estelionato = np.mean(array_estelionato)                  
    mediana_estelionato = np.median(array_estelionato)
    distancia = abs((media_estelionato - mediana_estelionato) / mediana_estelionato* 100)


    print('\nMedidas de Tendência Central')
    print(30*'=')
    print(f'Média: {media_estelionato}')
    print(f'Mediana: {mediana_estelionato}')
    print(f'Distancia: {distancia} %')
    print('Superior a 25%, significa que tem uma alto dispersão.')

except Exception as e:
    print(f'Erro ao processar as medidas {e}')


try:
     print('\nProcessando os quartis:')

     q1 = np.quantile(array_estelionato, .25)
     q3 = np.quantile(array_estelionato, .75)

     print('\nQuartis')
     print(30*'=')
     print(f'Q1: {q1}')
     print(f'Mediana: {mediana_estelionato}')
     print(f'Q3: {q3}')

     df_estelionato_menores = df_mes_ano[df_mes_ano['estelionato'] < q1]

     df_estelionato_maiores = df_mes_ano[df_mes_ano['estelionato'] > q3]

     print('\nMeses com menos estelionatos: ')
     print(80*'=')
     print(df_estelionato_menores.sort_values(by='estelionato', ascending=True))

     print('\nMeses com mais estelionatos: ')
     print(80*'=')
     print(df_estelionato_maiores)

except Exception as e:
        print(f'Erro ao obter a distribuição {e}')

try:
    maximo = np.max(array_estelionato)
    minimo = np.min(array_estelionato)
    # iqr (Intervalo Interquartil) - Amplitude dos 50% dos dados mais centrais.
    # Ele ignora os valores extremos. Max e Min estão fora do IQR
    # Não sofre interferência dos valores extremos.
    # Quanto mais próximo do zero, mais homogêneos são os dados
    # Quanto mais próximo do Q3, menos homogêneos são os dados
    iqr = q3 - q1

    # limite inferior: 
    # É uma medida que vai identificar como outliers, os valores abaixo dele.
    limite_inferior = q1 - (1.5 * iqr)

    # limite superior: 
    # É uma medida que vai identificar como outliers, os valores acima dele.
    limite_superior = q3 + (1.5 * iqr)


    print('\nMedidas ')
    print(30*"=")
    print(f'Mínimo: {minimo}')
    print(f'Limite Inferior: {limite_inferior}')
    print(f'Q1: {q1}')
    print(f'Mediana: {mediana_estelionato}')
    print(f'Q3: {q3}')
    print(f'Limite superior: {limite_superior}')
    print(f'Máximo: {maximo}')    

except Exception as e:
    print(f'Erro ao calcular os limites: {e}')

# Exibindo os outliers
try:
    # outliers superiores
    df_estelionato_outliers_superiores = df_mes_ano[df_mes_ano['estelionato'] > limite_superior]
    
    # outliers inferiores
    df_estelionato_outliers_inferiores = df_mes_ano[df_mes_ano['estelionato'] < limite_inferior]

    print('\nMeses c/ Outliers Inferiores ')
    print(30*"=")
    if len(df_estelionato_outliers_inferiores) == 0:
        print('Não existe outliers inferiores')
    else:
        print(df_estelionato_outliers_inferiores.sort_values(by='estelionato', ascending=True))

    print('\nMeses c/ Outliers Superiores ')
    print(30*"=")
    if len(df_estelionato_outliers_superiores) == 0:
        print('Não existe outliers superiores')
    else:
        print(df_estelionato_outliers_superiores.sort_values(by='estelionato', ascending=False))

except Exception as e:
    print(f'Erro ao Calular Outliers {e}')

try:
    plt.figure(figsize=(18,8))
    plt.subplots(2, 1)

    plt.subplot(2, 1, 1)
    plt.boxplot(array_estelionato, vert=False, showmeans=True)


    plt.subplot(2, 1, 2)
    plt.text(0.1, 0.9, f'Média: {media_estelionato}')
    plt.text(0.1, 0.8, f'Mediano: {mediana_estelionato}')
    plt.text(0.1, 0.7, f'Distancia: {distancia}')
    plt.text(0.1, 0.6, f'Mínimo: {minimo}')
    plt.text(0.1, 0.5, f'Máximo: {maximo}')

    plt.show()

except Exception as e:
    print(f'Erro ao obter {e}')