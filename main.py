import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/customer_shopping_data.csv')

print(df.head())
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 'customer_shopping_data.csv' file ko load karein
df = pd.read_csv('data/customer_shopping_data.csv')

# Top 10 categories ko count karein
top_categories = df['category'].value_counts().head(10)

# Visualization
plt.figure(figsize=(10, 6))
sns.barplot(x=top_categories.index, y=top_categories.values, palette='viridis')

# Chart mein labels aur title jodein
plt.title('Top 10 Selling Product Categories', fontsize=16)
plt.xlabel('Product Category', fontsize=12)
plt.ylabel('Number of Items Sold', fontsize=12)
plt.xticks(rotation=45, ha='right')

# Chart ko show karein
plt.show()