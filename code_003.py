import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

print("Shape :",data.shape)

print(data.columns)

print(data.head())

print(data.tail())

data['date'] = pd.to_datetime(data['date'])
print(data.dtypes['date'])

print("Duplicated rows",data.duplicated().sum())