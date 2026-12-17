import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

data['date'] = pd.to_datetime(data['date'])
data['hour'] = data['date'].dt.hour

hourly_energy = data.groupby('hour')['Appliances'].sum()

min_hour = hourly_energy.idxmin()
energy_during_min_hour = hourly_energy.min()

print('------------------------Hourly Energy Consumption-----------------------------------')
print("peak Hour:",peak_hour)
print("Min  Hour:",min_hour)

print("Energy During peak hour:",energy_during_peak_hour)
print("Energy During  min hour:",energy_during_peak_hour)