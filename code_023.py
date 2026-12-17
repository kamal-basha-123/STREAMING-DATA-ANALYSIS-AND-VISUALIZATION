import pandas as pd
import numpy as np

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')
stream_data = data[['Appliances','date']].copy()

print(stream_data.head(10))