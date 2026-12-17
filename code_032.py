import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
data['date'] = pd.to_datetime(data['date'])
data['hour'] = data['date'].dt.hour

hourly_energy = data.groupby('hour')['Appliances'].mean()

plt.figure(figsize = (14,5))

plt.bar(hourly_energy.index,hourly_energy.values)

plt.xlabel("Hour")
plt.ylabel("Energy Consumption")
plt.title("Energy Consumption by Hour")

plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()