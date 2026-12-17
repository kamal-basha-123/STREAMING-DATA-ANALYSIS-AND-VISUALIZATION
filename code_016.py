import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

data['date'] = pd.to_datetime(data['date'])
data['hour'] = data['date'].dt.hour

hourly_energy = data.groupby('hour')['Appliances'].sum()

peak_hour = hourly_energy.idxmax()
energy_during_peak_hour = hourly_energy.max()

print("peak Hour:",peak_hour)
print("Enery during peak hour:",energy_during_peak_hour)