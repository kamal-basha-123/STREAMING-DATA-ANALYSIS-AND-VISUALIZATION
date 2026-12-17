import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

print(data.isnull().sum())