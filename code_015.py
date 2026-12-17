import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

data['date'] = pd.to_datetime(data['date'])
data['hour'] = data['date'].dt.hour

hourly_energy = data.groupby('hour')['Appliances'].sum()
print(hourly_energy)