import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

data['date'] = pd.to_datetime(data['date'])
data['hour'] = data['date'].dt.hour

hourly_data = data.groupby('hour')['Appliances'].mean()

plt.figure(figsize=(10, 5))
plt.plot(hourly_data.index, hourly_data.values, marker='o')

plt.xlabel("Hour of the Day")
plt.ylabel("Average Appliance Consumption")
plt.title("Average Energy Consumption by Hour")
plt.xticks(range(24))
plt.grid(True)
plt.tight_layout()
plt.show()