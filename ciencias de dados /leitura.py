import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Lê o ficheiro CSV
df = pd.read_csv('divulgacao redes sociais e podcast(in).csv')

# Exibe as 5 primeiras linhas
print("--- 5 PRIMEIRAS LINHAS ---")
print(df.head(5))

# Exibe as 5 últimas linhas
print("\n--- 5 ÚLTIMAS LINHAS ---")
print(df.tail(5))

# Gera e exibe o gráfico de pares (pairplot)
sns.pairplot(df)
plt.show()

