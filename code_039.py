import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

plt.figure(figsize=(10, 5))
plt.hist(data['Appliances'], bins=30, edgecolor='black')

plt.xlabel("Appliance Energy Consumption")
plt.ylabel("Frequency")
plt.title("Distribution of Appliance Energy Consumption")

plt.tight_layout()
plt.show()