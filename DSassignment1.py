import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Data provided in the image: Visitors by web traffic sources
data = {
    'Month': ['07/2019', '08/2019', '09/2019', '10/2019', '11/2019'],
    'Searches': [50, 53, 59, 56, 62],
    'Direct': [39, 47, 42, 51, 51],
    'Social Media': [70, 80, 90, 87, 92]
}

df = pd.DataFrame(data)

# Convert 'Month' to datetime for proper x-axis ordering if needed,
# but for bar charts, treating it as categorical is often fine.
# df['Month'] = pd.to_datetime(df['Month'], format='%m/%Y')

# Set the positions for the groups of bars
bar_width = 0.2
r1 = np.arange(len(df['Month']))
r2 = [x + bar_width for x in r1]
r3 = [x + bar_width for x in r2]

plt.figure(figsize=(12, 7))

# Create the bars
plt.bar(r1, df['Searches'], color='#1f77b4', width=bar_width, label='Searches')
plt.bar(r2, df['Direct'], color='#ff9896', width=bar_width, label='Direct') # Using a color similar to pink/orange from original
plt.bar(r3, df['Social Media'], color='#ffbb78', width=bar_width, label='Social Media') # Using a color similar to orange from original

# Add numerical values on top of the bars
for i in range(len(df['Month'])):
    plt.text(r1[i], df['Searches'][i] + 1, str(df['Searches'][i]), ha='center', va='bottom', fontsize=10)
    plt.text(r2[i], df['Direct'][i] + 1, str(df['Direct'][i]), ha='center', va='bottom', fontsize=10)
    plt.text(r3[i], df['Social Media'][i] + 1, str(df['Social Media'][i]), ha='center', va='bottom', fontsize=10)

# Add xticks and labels
plt.xlabel('months', fontsize=12, ha='right', x=1.0) # Aligns x-label to the right
plt.ylabel('visitors\nin thousands', rotation=0, fontsize=12, ha='left', y=1.0) # Aligns y-label to the top-left
plt.xticks([r + bar_width for r in range(len(df['Month']))], df['Month'], fontsize=10)
plt.yticks(np.arange(0, 101, 20), fontsize=10) # Set y-axis ticks from 0 to 100 with step 20

# Add grid lines
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Add title and legend
plt.title('Visitors by web traffic sources', fontsize=16)
plt.legend(loc='lower center', ncol=3, bbox_to_anchor=(0.5, -0.2)) # Adjust legend position
plt.ylim(0, 105) # Set y-axis limit to accommodate values and labels

plt.tight_layout(rect=[0, 0.05, 1, 0.95]) # Adjust layout to make space for title and legend
plt.show()
