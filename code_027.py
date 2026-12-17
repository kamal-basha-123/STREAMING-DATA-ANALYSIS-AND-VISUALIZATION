import pandas as pd
import numpy as np

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
stream_data = data[['Appliances','date']].copy()

stream_data['moving_average'] = stream_data['Appliances'].rolling(window = 10).mean()

print(stream_data.head(15))