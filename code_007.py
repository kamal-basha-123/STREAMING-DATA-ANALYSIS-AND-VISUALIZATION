import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

data['date'] = pd.to_datetime(data['date'])
print(data.dtypes['date'])