import pandas as pd
import numpy as np

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
stream_data = data[['Appliances','date']].copy()

for index, row in stream_data.head(10).iterrows():
  print("Time:",row['date'],"||Energy consumption:",row['Appliances'])
