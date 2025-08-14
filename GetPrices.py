import pandas as pd
from GetBitcoin import get_bitcoin_df
from GetComoditis import get_commodities_df

# valor_bitcoin = get_bitcoin_df()
# valor_comodities = get_commodities_df()

# print(valor_bitcoin)
# print(valor_comodities)

if __name__ == "__main__":
    # Coleta
    df_btc = get_bitcoin_df()
    df_comm = get_commodities_df()

    # Junta tudo
    df = pd.concat([df_btc, df_comm], ignore_index=True)

    # Imprime
    print(df)