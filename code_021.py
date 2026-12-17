import pandas as pd
import numpy as np

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
energy = data['Appliances'].to_numpy()

print("----------------Energy Consumption by Applicanes Details------------------------------")
print("Mean:",round(np.mean(energy),2))
print("Median:",round(np.median(energy),2))
print("Max Energy consumption:",np.max(energy))
print("Min Energy consumption:",np.min(energy))