#%%
import pandas as pd

FILEPATH = r'SuperstoreDataset.csv'

df = pd.read_csv(FILEPATH, encoding="ISO-8859-1")

# %%

df.info()
# %%
df.shape
# pd.to_datetime(df[['Order Date', 'Ship Date']])
# %%
df.dtypes

#%%
df.min()

#%%
df.max()
# %%
