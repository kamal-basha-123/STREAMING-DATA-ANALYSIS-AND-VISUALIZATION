import pandas as pd
import numpy as np

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
stream_data = data[['Appliances','date']].copy()

mean_energy = np.mean(stream_data['Appliances'])
std_energy = np.std(stream_data['Appliances'])

treshold = mean_energy + 2 * std_energy

stream_data['anamolies'] = (stream_data['Appliances'] > treshold)
print("Number of anamolies ",stream_data['anamolies'].sum())