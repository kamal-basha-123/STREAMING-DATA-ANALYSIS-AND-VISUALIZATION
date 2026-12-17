import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('/content/drive/MyDrive/energydata_complete.csv')

bins = [0, 50, 100, 200, 500, float('inf')]
labels = ['Low (0-50 Wh)', 'Moderate (50-100 Wh)', 'High (100-200 Wh)', 'Very High (200-500 Wh)', 'Extreme (>500 Wh)']
data['Usage_Category'] = pd.cut(data['Appliances'], bins=bins, labels=labels)

category_counts = data['Usage_Category'].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(
    category_counts,
    labels=category_counts.index,
    autopct='%1.1f%%',
    startangle=140,
    colors=plt.cm.Paired.colors
)

plt.title("Proportion of Appliance Energy Consumption Ranges", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()