import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

data['date'] = pd.to_datetime(data['date'])

data['hour'] = data['date'].dt.hour
data['day'] = data['date'].dt.day
data['month'] = data['date'].dt.month
data['day_of_week'] = data['date'].dt.dayofweek
data['year'] = data['date'].dt.year