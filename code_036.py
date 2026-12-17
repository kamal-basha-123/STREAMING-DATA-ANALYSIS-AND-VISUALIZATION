import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

data['date'] = pd.to_datetime(data['date'])
daily_data = data.set_index('date')['Appliances'].resample('D').mean().reset_index()

subset = daily_data.head(30)

plt.figure(figsize=(14, 5))

plt.bar(subset['date'], subset['Appliances'], color='tab:blue', width=0.6, label='Daily Avg Appliances Energy')

plt.xlabel("Date", fontsize=12)
plt.ylabel("Energy Consumption (Wh)", fontsize=12)
plt.title("Daily Average Household Appliance Energy Consumption", fontsize=14, fontweight='bold')

plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()