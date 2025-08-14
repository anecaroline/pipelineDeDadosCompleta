import requests
import pandas as pd
from datetime import datetime

# #print('Olá')
# # URL da API da Coinbase para o preço spot do Bitcoin
# url = "https://api.coinbase.com/v2/prices/spot"

# # Requisição GET
# response = requests.get(url)
# #print('Olá')

# data = response.json()
# #print(response.json)

# #Extrair os dados que eu quero
# preco = float(data['data']['amount'])
# ativo = data['data']['base']        # "BTC"
# moeda = data['data']['currency']    # "USD"
# horario_coleta = datetime.now()

# # Criar DataFrame no padrão em português
# df = pd.DataFrame([{
#     'ativo': ativo,
#     'preco': preco,
#     'moeda': moeda,
#     'horario_coleta': horario_coleta
# }])

# #df.to_csv('preco_bitcoin.csv',mode='a',header=False,index=False)
# df.to_parquet('preco_bitcoin.parquet')
# # return df

# # if __name__ == "__main__":
# #     df = get_bitcoin_df()
# #     print(df)
# #     print("✅ Cotação do Bitcoin obtida com sucesso!")

def get_bitcoin_df() -> pd.DataFrame:
    # URL da API da Coinbase para o preço spot do Bitcoin
    url = "https://api.coinbase.com/v2/prices/spot"

    # Requisição GET
    response = requests.get(url)
    data = response.json()

    # Extrair dados relevantes
    preco = float(data['data']['amount'])
    ativo = data['data']['base']        # "BTC"
    moeda = data['data']['currency']    # "USD"
    horario_coleta = datetime.now()

    # Criar DataFrame no padrão em português
    df = pd.DataFrame([{
        'ativo': ativo,
        'preco': preco,
        'moeda': moeda,
        'horario_coleta': horario_coleta
    }])

    return df