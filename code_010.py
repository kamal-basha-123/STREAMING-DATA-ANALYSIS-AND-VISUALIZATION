import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
print(data.describe())

print("Duplicated rows",data.duplicated().sum())
print("Starting time:",data['date'].min())
print("Ending time:",data['date'].max())