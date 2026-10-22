import pandas as pd

german_cars = {'company': ['ford', 'mecedes', 'BMW', 'AUDI'], 'price': [23845, 135925, 717995, 714600]}
japanese_cars = {'company': ['toyota', 'HONDA', 'nissan', 'mitsubishi'], 'price': [29995, 23600, 61500, 58900]}

df_german = pd.DataFrame(german_cars)
df_japanese = pd.DataFrame(japanese_cars)

# Ex. 10: Combinar dois dataframes com identificação de origem
df_combinado = pd.concat([df_german, df_japanese], keys=['German', 'Japanese'])

print(df_combinado)