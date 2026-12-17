import pandas as pd
data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

print("Starting time:",data['date'].min())
print("Ending time:",data['date'].max())