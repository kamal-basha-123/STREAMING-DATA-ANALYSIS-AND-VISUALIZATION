import pandas as pd
import numpy as np

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
energy = data['Appliances'].to_numpy()

print(type(energy))
print(len(energy))