import pandas as pd 

df = pd.read_csv('./2026/1/input/part_1_input.csv', names=['col1'])

most_common = df['col1'].value_counts().tail(3)

print(most_common.index[0] * most_common.index[1] * most_common.index[2])