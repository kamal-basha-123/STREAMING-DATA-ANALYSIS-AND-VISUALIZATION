import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
stream_data = data[['Appliances','date']].copy()

stream_data['date'] = pd.to_datetime(stream_data['date'])
mean_energy = np.mean(stream_data['Appliances'])
std_energy = np.std(stream_data['Appliances'])

treshold = mean_energy + 2 * std_energy

stream_data['anamolies'] = (stream_data['Appliances'] > treshold)
anomalies = stream_data[stream_data['anamolies']]

plt.figure(figsize = (14,5))

plt.plot(stream_data['date'],stream_data['Appliances'],label = 'Energy Consumption')
plt.plot(anomalies['date'],anomalies['Appliances'],label = 'Potential Anamoly')

plt.xlabel("Time")
plt.ylabel("Energy Consumption (Wh)")
plt.title("Energy Consumption with Potential Anomalies")

plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()