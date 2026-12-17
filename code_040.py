import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

plt.figure(figsize=(8, 5))

plt.boxplot(data['Appliances'].dropna())

plt.ylabel("Energy Consumption")
plt.title("Box Plot of Household Appliance Energy Consumption")

plt.tight_layout()
plt.show()