import pandas as pd
import numpy as np

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
stream_data = data[['Appliances','date']].copy()

total_energy = 0
cnt = 0
for index, row in stream_data.head(10).iterrows():
  energy = row['Appliances']
  cnt += 1

  total_energy += energy
  running_average = total_energy/cnt
  print("Time:",row['date'],"||Energy consumption:",row['Appliances'],"||Running Average:",round(running_average,2))
