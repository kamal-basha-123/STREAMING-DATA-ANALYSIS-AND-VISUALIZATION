import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
stream_data = data[['Appliances','date']].copy()

stream_data['date'] = pd.to_datetime(stream_data['date'])
stream_data['moving_average'] = stream_data['Appliances'].rolling(window = 10).mean()

plt.figure(figsize = (14,5))

plt.plot(stream_data['date'],stream_data['Appliances'],label = 'Energy Consumption')
plt.plot(stream_data['date'],stream_data['moving_average'],label = 'Moving Average')

plt.xlabel("Time")
plt.ylabel("Energy Consumption (Wh)")
plt.title("Household Appliance Energy Consumption Over Time")

plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()